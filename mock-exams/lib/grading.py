"""Notation déterministe, sans dépendance système."""
import csv
import hashlib
import io
import json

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


def verify_prior(before, binding, rubric_hash, boot, criteria):
    if before["binding"] != binding or before["rubric_sha256"] != rubric_hash or before["phase"] != "before":
        raise ValueError("Preuve d’un autre contexte, sujet ou barème")
    if before["boot"] == boot:
        raise ValueError("Aucun changement de boot")
    expected = [r["id"] for r in criteria]
    actual = [r["id"] for r in before["criteria"]]
    if actual != expected:
        raise ValueError("Preuve initiale incomplète ou dans un ordre inattendu")
    return {r["id"]: r for r in before["criteria"]}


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
        elif prior is not None and not stable:
            observed = prior[key]["initial"]
        else:
            observed = observe(item)
        complete[key] = observed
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
                     "score_possible_max", "complet"])
    score = report["score"]
    stats = [score[k] for k in ("gained", "lost", "pending", "evaluable")]
    for row in report["criteria"]:
        writer.writerow([*[json.dumps(row[k], ensure_ascii=False) if isinstance(row[k], list) else row[k] for k in keys],
                         report["phase"], *stats, *score["possible"], score["complete"]])
    return output.getvalue()
