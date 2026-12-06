"""Contrats des relevés externes, propres à une tentative et à une phase."""
import re

from lab_context import require, uuid

SCHEMA = 2
PEERS = {"infra01", "server02"}
STATUSES = {"PASS", "FAIL", "NOT_TESTED", "INFRA_ERROR"}
SHA = re.compile(r"[a-f0-9]{64}")


def shape(value, fields, label):
    require(type(value) is dict and set(value) == set(fields), f"{label} : champs invalides")


def timestamp(value):
    return type(value) is int and 0 < value < 2**40


def window(value, maximum):
    shape(value, ("start", "end"), "Fenêtre")
    start, end = value["start"], value["end"]
    require(timestamp(start) and timestamp(end) and 0 < end - start <= maximum, "Fenêtre temporelle invalide")
    return start, end


def inside(moment, limits):
    return timestamp(moment) and limits["start"] <= moment <= limits["end"]


def canonical_boot(value):
    require(type(value) is str and uuid(value) == value, "Boot ID invalide")
    return value


def phase_session(value, binding, phase):
    shape(value, ("schema", "binding", "phase", "window", "target_boot", "peer_boots"), "Phase")
    require(value["schema"] == SCHEMA and value["binding"] == binding and value["phase"] == phase,
            "Phase, sujet ou tentative non concordants")
    start, end = window(value["window"], 6 * 3600 if phase == "before" else 3600)
    require(inside(start, binding["window"]) and inside(end, binding["window"]), "Phase hors tentative")
    canonical_boot(value["target_boot"])
    shape(value["peer_boots"], PEERS, "Boots des deux pairs")
    boots = {canonical_boot(boot) for boot in value["peer_boots"].values()} | {value["target_boot"]}
    require(len(boots) == 3, "Boots des rôles confondus")
    return value


def boot_for(session, role):
    return session["target_boot"] if role == "exam01" else session["peer_boots"][role]


def receipts(value, session, criteria, now):
    if value is None:
        return {}
    shape(value, ("schema", "session", "items"), "Relevé")
    require(value["schema"] == SCHEMA and value["session"] == session, "Relevé d’une autre phase")
    by_id = {row["id"]: row for row in criteria}
    require(type(value["items"]) is list and len(value["items"]) <= 3 * len(by_id), "Liste de relevés invalide")
    parsed = {}
    seen = set()
    for row in value["items"]:
        shape(row, ("criterion", "role", "observed_dmi", "observed_boot", "observed_at",
                    "status", "observation", "details"), "Observation")
        key, role, time = row["criterion"], row["role"], row["observed_at"]
        require(type(key) is str and key in by_id and type(role) is str, "Critère ou rôle inconnu")
        item = by_id[key]
        allowed = set(item["roles"])
        if item["probe"] in {"installed", "storage"}:
            allowed.add("exam01")
        require(role in allowed and (key, role) not in seen and item.get("scope") != "cdn",
                "Observation dupliquée ou hors rôle prévu")
        require(session["phase"] == "before" or item["persistent"], "Observation transitoire hors phase initiale")
        seen.add((key, role))
        binding = session["binding"]
        dmi = binding["dmi"] if role == "exam01" else binding["peers"][role]["dmi"]
        require(canonical_boot(row["observed_dmi"]) == dmi and canonical_boot(row["observed_boot"]) == boot_for(session, role),
                "Identité ou boot de l’observateur divergent")
        require(inside(time, session["window"]) and time <= now + 5, "Observation ancienne, future ou hors phase")
        require(type(row["status"]) is str and row["status"] in STATUSES and type(row["observation"]) is str
                and 0 < len(row["observation"].strip()) <= 1024 and type(row["details"]) is dict,
                "Statut, justification ou détails de relevé invalides")
        parsed.setdefault(key, {})[role] = row
    return parsed


def connected_receipt(value, binding, criterion, now):
    shape(value, ("schema", "binding", "criterion", "status", "observed_at", "connected_boot", "observation",
                  "package", "version", "repository"), "Atelier CDN")
    require(value["schema"] == SCHEMA and value["binding"] == binding and value["criterion"] == criterion,
            "Atelier CDN d’une autre tentative")
    require(inside(value["observed_at"], binding["window"]) and value["observed_at"] <= now + 5,
            "Atelier CDN hors fenêtre")
    canonical_boot(value["connected_boot"])
    require(type(value["status"]) is str and value["status"] in STATUSES and
            all(type(value[key]) is str and 0 < len(value[key].strip()) <= 1024
                for key in ("observation", "package", "version", "repository")), "Atelier CDN incomplet")
    return value


def valid_baseline(value, binding, rubric_hash, phase_start, accepted_ids):
    shape(value, ("schema", "binding", "rubric_sha256", "boot", "captured_at", "initially_satisfied",
                  "fixtures", "storage", "blockers", "ready", "rpm_history"), "Baseline")
    require(value["schema"] == SCHEMA and value["binding"] == binding and value["rubric_sha256"] == rubric_hash,
            "Baseline d’une autre tentative ou d’un autre barème")
    canonical_boot(value["boot"])
    require(inside(value["captured_at"], binding["window"]) and value["captured_at"] <= phase_start,
            "Baseline hors tentative ou après ouverture de la phase")
    require(value["ready"] is True and value["blockers"] == [] and type(value["initially_satisfied"]) is list and
            all(type(key) is str and key in accepted_ids for key in value["initially_satisfied"]), "Baseline non acceptée")
    require(type(value["fixtures"]) is dict and all(type(h) is str and SHA.fullmatch(h) for h in value["fixtures"].values()),
            "Empreintes initiales invalides")
    require(value["storage"] is None or type(value["storage"]) is dict, "État initial de stockage invalide")
    require(type(value["rpm_history"]) is int and value["rpm_history"] >= 0, "Historique initial DNF invalide")
    return value
