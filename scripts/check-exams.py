"""Vérifie les contrats des huit examens et leurs deux versions."""
import json
from collections import Counter
import csv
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
TECHNICAL = re.compile(
    r"(?:[a-z][a-z0-9+.-]*://|(?<!\w)/)[a-zA-Z0-9_.:/-]+"
    r"|\b[0-9]+(?:\.[0-9]+)*(?:-[0-9]+)?(?![\w])"
    r"|(?<!\w)(?:[a-zA-Z0-9._-]+(?:\.service|\.timer|\.target|_t)|(?:ex200|operator|atelier|obsolete|org\.example)[a-zA-Z0-9._-]+)"
)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_subject(path, criteria, language, exam):
    doc = path.read_text(encoding="utf-8")
    headings = re.findall(r"(?m)^### (EX\d+-C\d+) — (.+) \((\d+) pts\)$", doc)
    expected = [(c["id"], c["description" + language], str(c["points"])) for c in criteria]
    require(headings == expected, f"{path} — identifiants, titres ou points différents")
    task_ids = list(dict.fromkeys(exam + "-T" + c["objective"][1:3] for c in criteria))
    require(re.findall(r"(?m)^## (EX\d+-T\d+) —", doc) == task_ids, f"{path} — tâches différentes")
    sections = re.split(r"(?m)^(?:### EX\d+-C\d+ — .+|\#\# EX\d+-T\d+ — .+)\n", doc)[1:]
    paragraphs = [body.strip() for body in sections if body.strip()]
    require(paragraphs == [item["desired" + language].strip() for item in criteria],
            f"{path} — texte différent de son critère ou exigence ajoutée")
    return task_ids


def check_semantics(base, spec, criteria):
    part_plans = []
    for row in criteria:
        key = row["id"]
        fr, en = row["desired"], row["desired_en"]
        require(Counter(value.rstrip(".") for value in TECHNICAL.findall(fr)) ==
                Counter(value.rstrip(".") for value in TECHNICAL.findall(en)), f"{key} — référence ou valeur bilingue différente")
        for french, english in ((r"\bdémontage|\bdémonter", r"\bunmount"), (r"\b403\b", r"\b403\b")):
            require(bool(re.search(french, fr, re.I)) == bool(re.search(english, en, re.I)),
                    f"{key} — contrainte bilingue différente")
        if row.get("scope") == "cdn":
            require(row["objective"] == "D07.05" and row["method"] == "manual" and not row["persistent"],
                    f"{key} — atelier CDN hors contrat")
        if row["probe"] == "storage":
            part_plans.append(row["parameters"]["parts"])
    baseline = spec["baseline"]
    require(set(baseline["allowed_initial"]) <= {row["id"] for row in criteria if row["method"] == "local"},
            f"{spec['exam']} — exception de baseline inconnue")
    require(bool("D07.05" in spec["objective_ids"]) == (sum(row.get("scope") == "cdn" for row in criteria) == 1),
            f"{spec['exam']} — ventilation CDN")
    if not part_plans:
        require(not spec["storage"] and baseline["storage"] is None, f"{spec['exam']} — inventaire de stockage superflu")
        return
    plan = part_plans[0]
    require(all(item == plan for item in part_plans), f"{spec['exam']} — plans de stockage incompatibles")
    slots = {(disk, index) for disk, index, _ in plan.values()}
    require(len(slots) == len(plan) and all(0 < size < 8190 and 1 <= index < 8 for _, index, size in plan.values())
            and all(sum(size for role, _, size in plan.values() if role == disk) + 2 <= 8192
                    for disk in ("storage_a", "storage_b")), f"{spec['exam']} — tailles ou slots GPT incompatibles")
    for language in ("exam.md", "exam-en.md"):
        source = (base / language).read_text(encoding="utf-8")
        table = {label: [f"storage_{disk.lower()}", int(index), int(size)]
                 for disk, index, size, label in re.findall(r"(?m)^\| ([AB])(\d+) \| (\d+) \| (\w+) \|$", source)}
        require(table == plan, f"{spec['exam']} — table de stockage du sujet {language}")


def audit_inventories(root, objectives, reviewed):
    reports = root / "reports"
    if not (reports / "lot-08.md").is_file():
        return
    with (reports / "lot-08-criteres.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, strict=True))
    require(len(rows) == len(reviewed) == 221 and {row["critere"] for row in rows} == reviewed.keys(),
            "Traçabilité des 221 critères incomplète")
    for row in rows:
        item = reviewed[row["critere"]]
        require(row["objectif"] == item["objective"] and int(row["points"]) == item["points"]
                and row["sonde"] == (item["probe"] or "") and row["perimetre"] == item.get("scope", "offline")
                and row["methode"] == item["method"] and row["reussite"] == item["desired"],
                f"{item['id']} — registre des preuves divergent")
        for field in ("sujet_fr", "sujet_en"):
            pathname, position = row[field].rsplit(":", 1)
            path = (root / pathname).resolve()
            require(path.is_relative_to((root / "mock-exams").resolve()), f"{item['id']} — référence de sujet hors dossier")
            lines = path.read_text(encoding="utf-8").splitlines()
            number = int(position)
            require(1 <= number <= len(lines) and lines[number - 1].startswith(f"### {item['id']} "),
                    f"{item['id']} — ancre de sujet divergente")
    with (root / "progress/rhel10-recettes.csv").open(encoding="utf-8", newline="") as stream:
        recipes = list(csv.DictReader(stream, strict=True))
    require([row["objectif"] for row in recipes] == list(objectives) and
            all(all(row.values()) for row in recipes), "Registre des recettes RHEL 10 incomplet")
    audit = (reports / "lot-08-objectifs.md").read_text(encoding="utf-8")
    require(re.findall(r"(?m)^## (D\d{2}\.\d{2}) ·", audit) == list(objectives), "Relecture des objectifs incomplète")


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
    reviewed = {}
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
            reviewed[key] = item
            if item["probe"] in {"selinux_port", "selinux_relay", "firewall"}:
                require(item["parameters"]["port"] == 18201 + pos, f"{key} — port de scénario")
        check_subject(base / "exam.md", criteria, "", exam)
        check_subject(base / "exam-en.md", criteria, "_en", exam)
        check_semantics(base, spec, criteria)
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
    audit_inventories(root, objectives, reviewed)
