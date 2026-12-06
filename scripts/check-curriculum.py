#!/usr/bin/env python3
"""Vérifie les registres du parcours et reproduit leurs vues Markdown."""

import argparse
import csv
import os
import re
import runpy
import sys
import uuid
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
DOMAINS = (
    ("Outils essentiels", 11),
    ("Gestion des logiciels", 4),
    ("Scripts shell simples", 4),
    ("Systèmes en fonctionnement", 10),
    ("Stockage local", 6),
    ("Systèmes de fichiers", 5),
    ("Déploiement et maintenance", 6),
    ("Réseau", 4),
    ("Utilisateurs et groupes", 4),
    ("Sécurité", 8),
)
OBJECTIVE_FIELDS = (
    "id objective theory commands configurations primary_project supporting_projects "
    "guided independent incident validation persistence exams status"
).split()
PROJECT_FIELDS = "id directory title lot prerequisites scope status".split()
EXAM_FIELDS = "id directory title format duration_minutes max_score status".split()
STATUS_LABELS = {
    "planned": "Prévu",
    "partial": "Partiel",
    "implemented": "Implémenté",
    "rhel10_verified": "Vérifié sur RHEL 10",
}
LOCAL_LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)")
CODE_SPAN = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)")
LOCAL_DIRECTORIES = {"local", "cache", "artifacts", "node_modules", "__pycache__", "secrets"}
PROJECT_DOCS = (
    "README.md", "01-theory.md", "02-command-reference.md", "03-guided-lab.md",
    "04-independent-lab.md", "05-troubleshooting.md", "06-knowledge-check.md",
    "07-exam-checklist.md",
)
SCENARIO_DOCUMENTS = {
    "G": "03-guided-lab.md",
    "E": "04-independent-lab.md",
    "C": "08-challenge.md",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_register(root, name, columns, optional=()):
    with (root / "progress" / f"{name}.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        require(reader.fieldnames == columns, f"{name}.csv — en-tête inattendu")
        records = {}
        for row in reader:
            require(
                None not in row and all(
                    row[key] is not None and (row[key].strip() or key in optional)
                    for key in columns
                ),
                f"{name}.csv:{reader.line_num} — valeurs manquantes ou surnuméraires",
            )
            identifier = row["id"]
            require(identifier not in records, f"{name}.csv — doublon {identifier}")
            require(row["status"] in STATUS_LABELS, f"{identifier} — statut inconnu")
            records[identifier] = row
    return records


def validate_plan(objectives, projects, exams):
    required_ids = [
        f"D{domain:02}.{number:02}"
        for domain, (_, count) in enumerate(DOMAINS, start=1)
        for number in range(1, count + 1)
    ]
    require(list(objectives) == required_ids, "Objectifs manquants, surnuméraires ou désordonnés")
    require(list(projects) == [f"P{i:02}" for i in range(26)], "Catalogue P00–P25 incomplet")
    require(list(exams) == [f"EX{i:02}" for i in range(1, 9)], "Catalogue EX01–EX08 incomplet")

    project_paths = set()
    for identifier, project in projects.items():
        number = int(identifier[1:])
        slug = project["directory"]
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug), f"{identifier} — nom de dossier invalide")
        require(slug not in project_paths, f"{identifier} — dossier partagé entre projets")
        project_paths.add(slug)
        expected_lot = next(lot for last, lot in ((5, 2), (10, 3), (16, 4), (20, 5), (25, 6)) if number <= last)
        require(project["lot"] == str(expected_lot), f"{identifier} — lot inattendu")
        prerequisites = project["prerequisites"].split()
        require(len(prerequisites) == len(set(prerequisites)), f"{identifier} — prérequis dupliqué")
        require(bool(prerequisites) == (identifier != "P00"), f"{identifier} — prérequis manquants ou inattendus")
        for dependency in prerequisites:
            require(dependency in projects and dependency < identifier, f"{identifier} — prérequis invalide {dependency}")

    for identifier, exam in exams.items():
        complete = int(identifier[2:]) >= 5
        expected_format = "Complet" if complete else "Thématique"
        minutes = int(exam["duration_minutes"])
        require(exam["directory"] == f"exam-{identifier[2:]}", f"{identifier} — dossier inattendu")
        require(exam["max_score"] == "300" and exam["format"] == expected_format, f"{identifier} — format ou barème invalide")
        require(minutes == 180 if complete else 0 < minutes < 180, f"{identifier} — durée invalide")

    exam_domains = {identifier: set() for identifier in exams}
    for identifier, objective in objectives.items():
        assigned_projects = [objective["primary_project"], *objective["supporting_projects"].split()]
        require(len(assigned_projects) == len(set(assigned_projects)), f"{identifier} — projet dupliqué")
        for project in assigned_projects:
            require(project in projects and project != "P00", f"{identifier} — projet invalide {project}")
        planned_exams = objective["exams"].split()
        require(len(planned_exams) == len(set(planned_exams)), f"{identifier} — examen dupliqué")
        require(any(exam in ("EX05", "EX06", "EX07", "EX08") for exam in planned_exams), f"{identifier} — simulation complète manquante")
        for exam in planned_exams:
            require(exam in exams, f"{identifier} — examen inconnu {exam}")
            exam_domains[exam].add(identifier.split(".")[0])
    all_domains = {identifier.split(".")[0] for identifier in objectives}
    for identifier, domains in exam_domains.items():
        require(bool(domains), f"{identifier} — aucun objectif attribué")
        if exams[identifier]["format"] == "Complet":
            require(domains == all_domains, f"{identifier} — domaines absents {sorted(all_domains - domains)}")


def artifact(base, reference, prefixes, label):
    require(isinstance(reference, str) and reference, f"{label} — référence manquante")
    relative = Path(reference.split("#", 1)[0])
    require(not relative.is_absolute() and relative.parts and relative.parts[0] in prefixes,
            f"{label} — référence hors du dossier autorisé")
    path = (base / relative).resolve()
    require(path.is_relative_to(base.resolve()) and path.is_relative_to((base / relative.parts[0]).resolve())
            and path.is_file() and path.stat().st_size,
            f"{label} — fichier absent ou vide : {reference}")
    return path


def boot_identity(record, identifier):
    require(isinstance(record, dict) and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{11,63}", str(record.get("lab_id", "")))
            and record.get("role") in {"infra01", "server01", "server02", "exam01"},
            f"{identifier} — identité de lab absente ou invalide")
    try:
        return record["lab_id"], record["role"], uuid.UUID(record["dmi_uuid"]), uuid.UUID(record["boot_id"])
    except (KeyError, TypeError, ValueError, AttributeError) as error:
        raise ValueError(f"{identifier} — UUID DMI ou boot ID invalide") from error


def verify_evidence(root, entries, identifier, persistent, assertions=()):
    require(isinstance(entries, list) and entries, f"{identifier} — preuves RHEL 10 absentes")
    for entry in entries:
        require(isinstance(entry, dict) and all(entry.get(key) for key in ("vm", "tested_at", "release", "report")),
                f"{identifier} — preuve sans VM, date, version ou rapport")
        require(re.fullmatch(r"10(?:\.\d+)*", str(entry["release"])) and
                entry.get("platform") == "RHEL" and entry.get("result") == "passed",
                f"{identifier} — preuve hors RHEL 10 ou sans résultat réussi")
        date.fromisoformat(str(entry["tested_at"]))
        path = artifact(root, entry["report"], ("reports",), identifier)
        body = path.read_text(encoding="utf-8")
        require(path.suffix == ".md" and re.search(rf"(?<![\w.]){re.escape(identifier)}(?![\w.])", body),
                f"{identifier} — preuve absente du rapport référencé")
        require(all(re.search(rf"(?m)^\s*PASS {re.escape(assertion)}(?:\s|$)", body) for assertion in assertions),
                f"{identifier} — résultats d’assertions RHEL 10 absents du rapport")
        before = boot_identity(entry.get("before"), identifier)
        require(before[1] == entry["vm"], f"{identifier} — rôle de VM discordant")
        if persistent:
            require(entry.get("after_reboot") == "passed", f"{identifier} — résultat post-reboot absent")
            after = boot_identity(entry.get("after"), identifier)
            require(before[:3] == after[:3], f"{identifier} — autre lab, rôle ou VM après reboot")
            require(before[3] != after[3], f"{identifier} — identifiants de boot identiques")


def documented_ids(base, mapping, project, prefixes, directory):
    require(isinstance(mapping, dict) and mapping, f"{project} — index {directory} absent")
    for identifier, reference in mapping.items():
        match = re.fullmatch(rf"{project}-([{prefixes}])\d{{2}}", str(identifier))
        require(match, f"{project} — identifiant {identifier} invalide")
        allowed = (SCENARIO_DOCUMENTS[match[1]],) if match[1] in SCENARIO_DOCUMENTS else (directory,)
        path = artifact(base, reference, allowed, identifier)
        require(re.search(rf"(?m)^#+ {identifier}(?:\s|$)", path.read_text(encoding="utf-8")),
                f"{identifier} — titre absent du document")
    return mapping


def id_list(value, available, label, *, allow_empty=False):
    require(isinstance(value, list) and (value or allow_empty) and all(isinstance(item, str) for item in value)
            and len(set(value)) == len(value) and set(value) <= set(available),
            f"{label} — références absentes, dupliquées ou inconnues")


def executable_tests(root, entry, identifier, complete):
    tests = entry.get("tests")
    require(isinstance(tests, dict), f"{identifier} — tests positifs et négatifs manquants")
    for kind in ("positive", "negative"):
        references = tests.get(kind)
        require(isinstance(references, list) and (references or not complete)
                and all(isinstance(ref, str) for ref in references), f"{identifier} — tests {kind} manquants")
        for reference in references:
            path = artifact(root, reference, ("tests",), f"{identifier}/{kind}")
            _, _, case_id = reference.partition("#")
            require(path.suffix == ".bats" and re.fullmatch(r"T-[A-Z0-9-]+", case_id)
                    and re.search(rf'(?m)^@test "{case_id}(?:\s|")', path.read_text(encoding="utf-8")),
                    f"{identifier} — cas de test automatisé absent : {reference}")


def scenario_coverage(root, base, project, manifest, owned):
    require(manifest.get("schema") == 2, f"{project} — manifeste structuré version 2 requis")
    exercises = documented_ids(base, manifest.get("exercises"), project, "GEC", "exercices")
    incidents = documented_ids(base, manifest.get("incidents"), project, "I", "05-troubleshooting.md")
    observations = documented_ids(base, manifest.get("observations"), project, "M", "tests")
    validator = artifact(base, manifest.get("validator"), ("scripts",), project)
    require(validator.suffix == ".sh", f"{project} — validateur exécutable requis")
    executable = set(re.findall(rf"\blab_expect(?:_child)?\s+({project}-A\d{{2}})\b",
                                validator.read_text(encoding="utf-8")))
    result = {}
    for identifier, objective in owned.items():
        if objective["status"] == "planned":
            continue
        entry = manifest["objectives"].get(identifier)
        require(isinstance(entry, dict) and isinstance(entry.get("persistent"), bool),
                f"{identifier} — entrée ou exigence de persistance manquante")
        for prop, letter, ref in (("guided", "G", [entry.get("guided")]),
                                  ("independent", "E", entry.get("independent")),
                                  ("challenge", "C", [entry.get("challenge")])):
            id_list(ref, (key for key in exercises if key.startswith(f"{project}-{letter}")), f"{identifier}/{prop}")
        id_list(entry.get("incidents"), incidents, f"{identifier}/incidents")
        id_list(entry.get("assertions"), executable, f"{identifier}/assertions")
        id_list(entry.get("manual"), observations, f"{identifier}/observations", allow_empty=True)
        complete = objective["status"] in {"implemented", "rhel10_verified"}
        executable_tests(root, entry, identifier, complete)
        artifact(base, entry.get("solution"), ("solutions",), f"{identifier}/solution")
        require(entry["persistent"] or objective["persistence"].lower().startswith("sans objet"),
                f"{identifier} — exigence de persistance du registre non reprise")
        if entry["persistent"]:
            artifact(base, entry.get("post_reboot"), ("scripts",), f"{identifier}/post_reboot")
        if not complete:
            require(entry.get("verification_pending"), f"{identifier} — reste à vérifier absent")
        if objective["status"] == "rhel10_verified":
            verify_evidence(root, entry.get("evidence"), identifier, entry["persistent"], entry["assertions"])
        result[identifier] = (base.relative_to(root).as_posix(), exercises | incidents | observations, entry)
    return result


def validate_artifacts(root, objectives, projects):
    implemented = {"implemented", "rhel10_verified"}
    coverage = {}
    for project_id, project in projects.items():
        owned = {key: obj for key, obj in objectives.items() if obj["primary_project"] == project_id}
        claimed = {key: obj for key, obj in owned.items() if obj["status"] in implemented}
        if project["status"] in implemented:
            require(claimed.keys() == owned.keys(), f"{project_id} — objectifs partiellement implémentés")
        if project["status"] == "rhel10_verified":
            require(all(obj["status"] == "rhel10_verified" for obj in owned.values()),
                    f"{project_id} — objectifs sans validation RHEL 10")
        if not any(obj["status"] != "planned" for obj in owned.values()) and project["status"] == "planned":
            continue
        base = root / "projects" / f"{project_id}-{project['directory']}"
        manifest_path = base / "objectives.yaml"
        require(manifest_path.is_file(), f"{project_id} — manifeste manquant")
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        require(isinstance(manifest, dict) and manifest.get("project") == project_id
                and manifest.get("platform") == "RHEL 10",
                f"{project_id} — identité de manifeste incorrecte")
        entries = manifest.get("objectives")
        require(isinstance(entries, dict) and set(entries) <= objectives.keys(),
                f"{project_id} — liste d’objectifs du manifeste invalide")
        if owned or project_id == "P25":
            for name in PROJECT_DOCS:
                artifact(base, name, (name,), project_id)
            for name in ("configs", "fixtures", "scripts", "solutions", "tests"):
                require((base / name).is_dir(), f"{project_id} — dossier {name} absent")
            coverage.update(scenario_coverage(root, base, project_id, manifest, owned))
        if project_id == "P25":
            require(not owned and not entries, "P25 — aucun objectif officiel en responsabilité principale")
            id_list(manifest.get("reinforces"), objectives, "P25/compétences réutilisées")
            executable_tests(root, manifest, "P25", complete=True)
            artifact(base, manifest.get("post_reboot"), ("scripts",), "P25")
            artifact(base, manifest.get("solution"), ("solutions",), "P25")
        if project["status"] == "rhel10_verified" and not owned:
            verify_evidence(root, manifest.get("evidence"), project_id, True)
    if "P25" in projects and projects["P25"]["status"] != "planned":
        require(coverage.keys() == objectives.keys(), "Lot 6 — artefact pédagogique manquant dans la matrice")
    return coverage


def row(*cells):
    return "| " + " | ".join(cell.replace("|", r"\|") for cell in cells) + " |"


def table(headers):
    return [row(*headers), row(*("---" for _ in headers))]


def render_matrix(objectives, coverage):
    counts = {status: sum(record["status"] == status for record in objectives.values()) for status in STATUS_LABELS}
    lines = [
        "# Matrice de couverture EX200 RHEL 10",
        "",
        "Cette vue est générée depuis [le registre des objectifs](../progress/objectives.csv). "
        "Les identifiants suivent l’ordre des puces publiques dans chaque domaine. "
        "Les deux tableaux de chaque domaine partagent le même identifiant.",
        "",
        f"**{len(objectives)} objectifs cartographiés, {counts['planned']} prévus, {counts['partial']} partiels, "
        f"{counts['implemented']} implémentés, {counts['rhel10_verified']} vérifiés sur RHEL 10.** Les scénarios et preuves ci-dessous décrivent "
        "les cibles de travail. Lire les statuts et leurs critères dans le [protocole de validation](vm-validation.md).",
        "",
        "Le premier projet de chaque ligne porte les exercices indiqués. Les autres projets "
        "approfondissent ou réemploient la compétence. P00 prépare le socle. P25 mobilise "
        "des objectifs de plusieurs domaines selon les incidents. "
        "Voir le [catalogue](../projects/README.md) et les [examens blancs](../mock-exams/README.md).",
        "",
    ]
    for number, (domain, count) in enumerate(DOMAINS, start=1):
        prefix = f"D{number:02}"
        records = [r for key, r in objectives.items() if key.startswith(f"{prefix}.")]
        lines += [
            f"## {prefix} — {domain}",
            "",
            f"Les {count} lignes reformulent les objectifs publics du domaine. "
            "[Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)",
            "",
        ]
        lines += table(("ID", "Objectif", "Concepts", "Commandes repères", "Configuration ou état"))
        for record in records:
            commands = ", ".join(f"`{command.strip()}`" for command in record["commands"].split(","))
            lines.append(row(record["id"], record["objective"], record["theory"], commands, record["configurations"]))
        lines += [""] + table(("ID", "Projets · examens", "Guidé", "Autonome", "Incident", "Validation", "Après reboot", "Statut"))
        for record in records:
            projects = " ".join(filter(None, (record["primary_project"], record["supporting_projects"])))
            lines.append(row(
                record["id"], f"{projects} · {record['exams']}",
                *(record[key] for key in ("guided", "independent", "incident", "validation", "persistence")),
                STATUS_LABELS[record["status"]],
            ))
        lines.append("")
    if coverage:
        lines += ["## Scénarios, assertions et preuves déclarées", "",
                  "Les tests cités portent sur les sorties ou les décisions en fixture. "
                  "Les observations relèvent de la recette et les preuves RHEL 10 d’une exécution consignée.", ""]
        lines += table(("Objectif", "Scénarios et incidents", "Assertions", "Tests + / −", "Post-reboot et observations", "Reste ou niveau de preuve"))
        for identifier, (folder, documents, entry) in coverage.items():
            anchors = [entry["guided"], *entry["independent"], entry["challenge"], *entry["incidents"]]
            scenario_links = ", ".join(f"[{key}](../{folder}/{documents[key]}#{key.lower()})" for key in anchors)
            groups = []
            for kind in ("positive", "negative"):
                tests = (reference.split("#", 1) for reference in entry["tests"][kind])
                groups.append(", ".join(f"[{test}](../{path})" for path, test in tests) or "—")
            manual = [f"[{key}](../{folder}/{documents[key]}#{key.lower()})" for key in entry["manual"]]
            reboot = f"[Script](../{folder}/{entry['post_reboot']})" if entry["persistent"] else "Sans objet"
            proof = entry.get("verification_pending") or ("Rapport RHEL 10 référencé" if entry.get("evidence") else "Vérification RHEL 10 à faire")
            lines.append(row(identifier, scenario_links, ", ".join(entry["assertions"]),
                             " / ".join(groups), ", ".join([reboot, *manual]), proof))
        lines.append("")
    return "\n".join(lines)


def render_projects(projects, objectives):
    lines = [
        "# Catalogue des projets",
        "",
        "P00 installe le socle commun. Les 25 projets pratiques réutilisent ses VM et"
        " snapshots. Les prérequis indiquent l’ordre d’acquisition des compétences."
        " L’état système attendu est fourni par le snapshot ou le setup propre à chaque projet.",
        "",
        "Chaque dossier est associé à un lot dans la [feuille de route](../ROADMAP.md). "
        "Le [registre](../progress/projects.csv) alimente cette vue. "
        "La [matrice](../docs/objectives-matrix.md) donne les scénarios associés.",
        "",
    ] + table(("Projet", "Lot", "Prérequis directs", "Objectifs en responsabilité principale", "Périmètre", "Statut"))
    for identifier, project in projects.items():
        owned = [key for key, record in objectives.items() if record["primary_project"] == identifier]
        title = f"{identifier} — {project['title']}"
        if project["status"] != "planned":
            title = f"[{title}]({identifier}-{project['directory']}/README.md)"
        lines.append(row(
            title, project["lot"], project["prerequisites"] or "—",
            ", ".join(owned) or "—", project["scope"], STATUS_LABELS[project["status"]],
        ))
    lines += ["", "Les dossiers suivent le modèle `projects/<id>-<directory>/` du registre.", ""]
    return "\n".join(lines)


def check_links(root):
    for dirname, directories, filenames in os.walk(root):
        directories[:] = [name for name in directories if
                          not name.startswith(".") and name not in LOCAL_DIRECTORIES
                          and not (Path(dirname).name == "reports" and name == "private")]
        for filename in filenames:
            path = Path(dirname) / filename
            if path.suffix != ".md":
                continue
            fenced = False
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if line.lstrip().startswith("```"):
                    fenced = not fenced
                    continue
                if fenced:
                    continue
                for destination in LOCAL_LINK.findall(CODE_SPAN.sub("", line)):
                    url = urlsplit(destination)
                    if url.scheme or url.netloc or not url.path:
                        continue
                    target = (path.parent / unquote(url.path)).resolve()
                    require(target.is_relative_to(root) and target.exists(),
                            f"{path.relative_to(root)}:{number} — lien local invalide {destination}")


def check_learner_template(root, objectives):
    template = root / "progress/learner/objectives.example.csv"
    with template.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, strict=True))
    require([row.get("id") for row in rows] == list(objectives),
            "Le suivi individuel doit reprendre tous les identifiants du registre, dans le même ordre")
    require(all(not value for row in rows for key, value in row.items() if key != "id"),
            "Le modèle de suivi individuel doit rester vierge")


def check(root, write=False):
    objectives = read_register(root, "objectives", OBJECTIVE_FIELDS, ("supporting_projects",))
    projects = read_register(root, "projects", PROJECT_FIELDS, ("prerequisites",))
    exams = read_register(root, "exams", EXAM_FIELDS)
    validate_plan(objectives, projects, exams)
    if any(row["status"] != "planned" for row in exams.values()):
        check_exams = runpy.run_path(str(Path(__file__).with_name("check-exams.py")))["check"]
        check_exams(root, objectives, exams)
    coverage = validate_artifacts(root, objectives, projects)
    check_learner_template(root, objectives)
    views = {
        "docs/objectives-matrix.md": render_matrix(objectives, coverage),
        "projects/README.md": render_projects(projects, objectives),
    }
    for name, contents in views.items():
        path = root / name
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8", newline="\n")
        else:
            require(path.is_file() and path.read_text(encoding="utf-8") == contents, f"{name} — régénérer avec --write")
    check_links(root)
    return len(objectives), len(projects), len(exams)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Régénère la matrice et le catalogue Markdown.")
    args = parser.parse_args()
    try:
        objectives, projects, exams = check(ROOT, args.write)
    except (OSError, ValueError, csv.Error, yaml.YAMLError) as error:
        print(f"ÉCHEC — {error}", file=sys.stderr)
        return 1
    print(f"OK — {objectives} objectifs, {projects} projets, {exams} examens et liens Markdown locaux")
    return 0


if __name__ == "__main__":
    sys.exit(main())
