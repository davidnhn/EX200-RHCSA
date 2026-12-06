"""Vérifie les contrats des huit examens et leurs deux versions."""
import json
from pathlib import Path
import re
import sys


def require(condition, label):
    if not condition:
        raise ValueError(label)


REQUIRED = (
    "README.md", "exam.md", "exam-en.md", "objectives.yaml", "topology.md",
    "starting-state.md", "scoring.yaml", "fixtures/README.md", "configs/README.md", "solutions/hints.md",
    "solutions/solution.md", "tests/README.md", "scripts/setup.sh", "scripts/preflight.sh", "scripts/baseline.sh",
    "scripts/grade.sh", "scripts/grade-after-reboot.sh", "scripts/reset.sh", "scripts/peer-ready.sh",
)
DURATIONS = (60, 75, 90, 105, 180, 180, 180, 180)
ROLES = {"exam01", "infra01", "server02"}
FULL_COUNTS = (32, 30, 30, 33)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_subject(path, criteria, language, exam):
    doc = path.read_text(encoding="utf-8")
    headings = re.findall(r"(?m)^### (EX\d+-C\d+) — (.+) \((\d+) pts\)$", doc)
    expected = [(c["id"], c["description" + language], str(c["points"])) for c in criteria]
    require(headings == expected, f"{path} — identifiants, titres ou points différents")
    task_ids = list(dict.fromkeys(exam + "-T" + c["objective"][1:3] for c in criteria))
    require(re.findall(r"(?m)^## (EX\d+-T\d+) —", doc) == task_ids, f"{path} — tâches différentes")
    for item in criteria:
        require(item["desired" + language] in doc, f"{path} — texte différent pour {item['id']}")
    return task_ids


def check(root, objectives, exams):
    if all(row["status"] == "planned" for row in exams.values()):
        return
    directory = root / "mock-exams"
    require({path.name for path in directory.glob("exam-*") if path.is_dir()} ==
            {row["directory"] for row in exams.values()}, "Huit dossiers d’examen requis")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mock-exams/lib"))
    try:
        from engine import PROBES
    finally:
        sys.path.pop(0)
    full_union = set()
    stories = set()
    for pos, (exam, listing) in enumerate(exams.items()):
        base = directory / listing["directory"]
        require(all((base / name).is_file() for name in REQUIRED), f"{exam} — structure incomplète")
        spec, rubric = read(base / "objectives.yaml"), read(base / "scoring.yaml")
        assigned = [objective for objective, row in objectives.items() if exam in row["exams"].split()]
        require(spec["schema"] == rubric["schema"] == 1 and spec["exam"] == rubric["exam"] == exam
                and spec["objective_ids"] == assigned and spec["format"] == listing["format"]
                and spec["duration_minutes"] == int(listing["duration_minutes"]) == DURATIONS[pos],
                f"{exam} — format, durée ou couverture")
        require(spec["profile"] == "rhcsa-exam" and spec["target"] == "exam01" and
                set(spec["peers"]) == ROLES - {"exam01"}, f"{exam} — contexte interprofil")
        if pos >= 4:
            require(len(assigned) == FULL_COUNTS[pos - 4] and len({key[:3] for key in assigned}) == 10,
                    f"{exam} — répartition de la simulation complète")
            full_union.update(assigned)
            stories.add(spec["fixture"])
        criteria = rubric["criteria"]
        require(set(assigned) == {c["objective"] for c in criteria} and
                sum(c["points"] for c in criteria) == rubric["total"] == 300, f"{exam} — barème")
        used = set()
        for number, item in enumerate(criteria, 1):
            key, method, roles = item["id"], item["method"], set(item["roles"])
            require(key == f"{exam}-C{number:02}" and type(item["points"]) is int and item["points"] > 0
                    and type(item["persistent"]) is bool and set(item["depends"]) <= used
                    and all(item[field] for field in ("description", "description_en", "desired", "desired_en")),
                    f"{exam} — critère incohérent {key}")
            require((method == "local" and item["probe"] in PROBES and not roles)
                    or (method == "manual" and roles == {"exam01"} and item["probe"] is None)
                    or (method == "peer" and bool(roles) and roles < ROLES and "exam01" not in roles
                        and item["probe"] is None), f"{key} — observation ou rôles")
            require(item["probe"] != "storage" or spec["storage"], f"{key} — stockage non qualifié dans le plan")
            used.add(key)
            if item["probe"] in {"selinux_port", "selinux_relay", "firewall"}:
                require(item["parameters"]["port"] == 18201 + pos, f"{key} — port de scénario")
        check_subject(base / "exam.md", criteria, "", exam)
        check_subject(base / "exam-en.md", criteria, "_en", exam)
        resources = [(resource["role"], resource["protocol"], resource["port"]) for resource in spec["resources"]]
        require(len(resources) == len(set(resources)) and all(role in ROLES and protocol in {"tcp", "udp"}
                and type(port) is int and 0 < port < 65536 for role, protocol, port in resources),
                f"{exam} — conflit de port ou détermination de rôle")
        for family in ("positive", "negative"):
            require(spec["tests"][family], f"{exam} — tests {family} manquants")
            for ref in spec["tests"][family]:
                name, test = ref.split("#")
                path = (root / name).resolve()
                require(path.is_relative_to((root / "tests").resolve()) and
                        re.search(r'(?m)^@test "' + re.escape(test) + r' ', path.read_text(encoding="utf-8")),
                        f"{exam} — test {ref} absent")
    require(full_union == set(objectives) and len(stories) == 4, "Couverture des quatre simulations incomplète")
