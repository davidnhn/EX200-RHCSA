"""Notation déterministe, sans dépendance système."""
import csv
import hashlib
import io
import json
import re

from evidence import SCHEMA, canonical_boot, inside, phase_session, shape
from lab_context import require

CODES = {0: "PASS", 1: "FAIL", 2: "INVALID_INPUT", 3: "GUARD_REFUSED",
         4: "NOT_TESTED", 5: "INFRA_ERROR", 6: "MANUAL_REQUIRED"}
NONFINAL = set(CODES.values()) - {"PASS", "FAIL"}


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def child_result(code, output):
    return {"status": CODES.get(code, "INFRA_ERROR"), "reason": f"Sous-contrôle, code {code}",
            "observations": output.splitlines()}


def result(status, reason, observations=None):
    if status not in CODES.values():
        raise ValueError("Statut inconnu")
    return {"status": status, "reason": reason, "observations": observations or []}


def summary(rows):
    gained = sum(r["points"] for r in rows if r["status"] == "PASS")
    lost = sum(r["points"] for r in rows if r["status"] == "FAIL")
    pending = sum(r["points"] for r in rows if r["status"] in NONFINAL)
    total = sum(r["points"] for r in rows)
    return {"gained": gained, "lost": lost, "pending": pending, "evaluable": gained + lost,
            "possible": [gained, gained + pending], "complete": pending == 0,
            "target_reached": gained >= 270 if pending == 0 and total == 300 else None}


def scorecard(rows):
    offline = [row for row in rows if row.get("scope") != "cdn"]
    cdn = [row for row in rows if row.get("scope") == "cdn"]
    return {"score": summary(rows), "offline": {"total": sum(r["points"] for r in offline), **summary(offline)},
            "cdn": {"total": sum(r["points"] for r in cdn), **summary(cdn)} if cdn else None}


def valid_result(row):
    shape(row, ("status", "reason", "observations"), "Verdict")
    require(type(row["status"]) is str and row["status"] in CODES.values()
            and type(row["reason"]) is str and bool(row["reason"].strip()) and len(row["reason"]) <= 4096
            and type(row["observations"]) is list and len(row["observations"]) <= 32
            and all(type(value) is str and len(value) <= 4096 for value in row["observations"]), "Verdict invalide")


def verify_prior(before, binding, rubric_hash, session, criteria, baseline_hash, task):
    shape(before, ("schema", "binding", "phase", "session", "boot", "previous_boot", "rubric_sha256",
                   "baseline_sha256", "storage_state", "growth_witnesses", "criteria", "created_at", "task", "score", "offline", "cdn"),
          "Rapport initial")
    require(before["schema"] == SCHEMA and before["binding"] == binding and before["rubric_sha256"] == rubric_hash
            and before["baseline_sha256"] == baseline_hash and before["task"] == task and before["phase"] == "before"
            and before["previous_boot"] is None, "Rapport d’un autre contexte, sujet, barème ou mode")
    old = phase_session(before["session"], binding, "before")
    require(canonical_boot(before["boot"]) == old["target_boot"] and before["boot"] != session["target_boot"],
            "Aucun changement réel de boot cible")
    require(inside(before["created_at"], old["window"]) and old["window"]["end"] < session["window"]["start"],
            "Rapport initial hors fenêtre ou phases superposées")
    require(type(before["criteria"]) is list and len(before["criteria"]) == len(criteria),
            "Rapport initial incomplet")
    initials = {}
    for spec, row in zip(criteria, before["criteria"]):
        require(type(row) is dict and set(row) == set(spec) | {"initial", "status", "reason", "observations"}
                and {key: row.get(key) for key in spec} == spec, "Barème, ordre ou métadonnées modifiées")
        valid_result(row["initial"])
        valid_result({key: row[key] for key in ("status", "reason", "observations")})
        initials[spec["id"]] = row["initial"]
    computed = grade(criteria, lambda item: initials[item["id"]])
    totals = scorecard(computed)
    require(computed == before["criteria"] and totals == {key: before[key] for key in totals},
            "Verdicts ou totaux du rapport initial incohérents")
    storage = before["storage_state"]
    storage_ids = {row["id"] for row in criteria if row["probe"] == "storage"}
    require(storage is None or (type(storage) is dict and storage.keys() == storage_ids and all(
        type(key) is str and type(value) is str and re.fullmatch(r"[a-f0-9]{64}", value)
        for key, value in storage.items())), "Relevé de stockage invalide")
    from storage_checks import valid_growth
    growth = before["growth_witnesses"]
    growers = {item["id"] for item in criteria if item["probe"] == "storage" and item["parameters"]["kind"] == "grow"}
    require(type(growth) is dict and growth.keys() <= growers and all(valid_growth(value) for value in growth.values()),
            "Témoin initial d’agrandissement invalide")
    return {row["id"]: row for row in computed}


def grade(criteria, observe, prior=None):
    rows = []
    complete = {}
    for item in criteria:
        key = item["id"]
        stable = item["persistent"]
        unresolved = [dependency for dependency in item["depends"]
                      if complete[dependency]["status"] != "PASS"]
        if unresolved:
            observed = result("NOT_TESTED", "Prérequis de mesure indisponible : " + ", ".join(unresolved))
        elif prior is not None and not stable and item.get("scope") != "cdn":
            observed = prior[key]["initial"]
        else:
            observed = observe(item)
            if prior is not None and item.get("scope") == "cdn" and observed["status"] == "NOT_TESTED":
                observed = prior[key]["initial"]
        row = {**item, **observed}
        if prior is None:
            row["initial"] = observed
            if stable and observed["status"] == "PASS":
                row.update(result("NOT_TESTED", "Observation initiale réussie, contrôle après reboot requis",
                                  observed["observations"]))
        else:
            initial = prior[key]["initial"]
            row["initial"] = initial
            if stable:
                row["after"] = observed
                if initial["status"] == "FAIL":
                    row.update(result("FAIL", "État demandé absent à la remise avant reboot",
                                      initial["observations"] + observed["observations"]))
                elif initial["status"] != "PASS":
                    row.update(result(initial["status"], "Preuve initiale manquante ou non qualifiée",
                                      initial["observations"] + observed["observations"]))
        complete[key] = observed if prior is None else row
        rows.append(row)
    return rows


def cell(value):
    return str(value).replace("|", r"\|").replace("\r", " ").replace("\n", " ")


def markdown(report):
    scores = report["score"]
    target = ""
    if scores["target_reached"] is not None:
        target = f"\nObjectif personnel 270/300 · {'atteint' if scores['target_reached'] else 'à retravailler'}."
    lower, upper = scores["possible"]
    phase = "terminée" if scores["complete"] else "incomplète"
    lines = [f"# Tentative {report['binding']['exam']}", "",
             f"Correction {phase}. Points acquis {scores['gained']}. Points perdus {scores['lost']}.",
             f"Points non évalués {scores['pending']}. Score évaluable {scores['gained']}/{scores['evaluable']}.",
             f"Intervalle possible [{lower}, {upper}] sur 300.{target}", "",
             "| Critère | Objectif | Points | Statut | Justification |", "| --- | --- | ---: | --- | --- |"]
    if report.get("cdn"):
        off, cdn = report["offline"], report["cdn"]
        lines[2:2] = [f"Simulation hors ligne · {off['gained']}/{off['evaluable']} évaluables sur {off['total']}.",
                      f"Atelier CDN distinct · {cdn['gained']}/{cdn['evaluable']} évaluables sur {cdn['total']}.", ""]
    for row in report["criteria"]:
        lines.append("| " + " | ".join(cell(row[k]) for k in ("id", "objective", "points", "status", "reason")) + " |")
    for row in report["criteria"]:
        if row["observations"]:
            lines.extend(("", f"## {row['id']}", "", *[f"    {cell(line)}" for line in row["observations"]]))
    return "\n".join(lines) + "\n"


def as_csv(report):
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    keys = ("id", "objective", "points", "status", "reason", "observations")
    writer.writerow([*keys, "phase", "acquis", "perdus", "non_evalues", "evaluables", "score_possible_min",
                     "score_possible_max", "complet", "perimetre", "budget_hors_ligne", "budget_cdn"])
    score = report["score"]
    stats = [score[k] for k in ("gained", "lost", "pending", "evaluable")]
    for row in report["criteria"]:
        writer.writerow([*[json.dumps(row[k], ensure_ascii=False) if isinstance(row[k], list) else row[k] for k in keys],
                         report["phase"], *stats, *score["possible"], score["complete"], row.get("scope", "offline"),
                         report.get("offline", {}).get("total", ""), (report.get("cdn") or {}).get("total", 0)])
    return output.getvalue()
