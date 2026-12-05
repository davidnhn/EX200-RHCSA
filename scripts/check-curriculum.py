#!/usr/bin/env python3
"""Vérifie les registres du parcours et reproduit leurs vues Markdown."""

import argparse
import csv
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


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


def row(*cells):
    return "| " + " | ".join(cell.replace("|", r"\|") for cell in cells) + " |"


def table(headers):
    return [row(*headers), row(*("---" for _ in headers))]


def render_matrix(objectives):
    planned = sum(record["status"] == "planned" for record in objectives.values())
    verified = sum(record["status"] == "rhel10_verified" for record in objectives.values())
    lines = [
        "# Matrice de couverture EX200 RHEL 10",
        "",
        "Cette vue est générée depuis [le registre des objectifs](../progress/objectives.csv). "
        "Les identifiants suivent l’ordre des puces publiques dans chaque domaine. "
        "Les deux tableaux de chaque domaine partagent le même identifiant.",
        "",
        f"**{len(objectives)} objectifs cartographiés, {planned} prévus, "
        f"{verified} vérifiés sur RHEL 10.** Les scénarios et preuves ci-dessous décrivent "
        "les cibles de travail. Lire les statuts et leurs critères dans le [protocole de validation](vm-validation.md).",
        "",
        "Le premier projet de chaque ligne porte les exercices indiqués. Les autres projets "
        "approfondissent ou réemploient la compétence. P00 fournit le socle. P25 combine "
        "des objectifs des dix domaines et publiera ses correspondances par incident. "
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
    return "\n".join(lines)


def render_projects(projects, objectives):
    lines = [
        "# Catalogue des projets",
        "",
        "P00 installe le socle commun. Les 25 projets pratiques réutilisent ses VM et"
        " snapshots. Les prérequis indiquent l’ordre d’acquisition des compétences."
        " L’état système attendu est fourni par le snapshot ou le setup propre à chaque projet.",
        "",
        "Chaque dossier sera livré avec le lot indiqué dans la [feuille de route](../ROADMAP.md). "
        "Le [registre](../progress/projects.csv) alimente cette vue. "
        "La [matrice](../docs/objectives-matrix.md) donne les scénarios associés.",
        "",
    ] + table(("Projet", "Lot", "Prérequis directs", "Objectifs en responsabilité principale", "Périmètre", "Statut"))
    for identifier, project in projects.items():
        owned = [key for key, record in objectives.items() if record["primary_project"] == identifier]
        lines.append(row(
            f"{identifier} — {project['title']}", project["lot"], project["prerequisites"] or "—",
            ", ".join(owned) or "—", project["scope"], STATUS_LABELS[project["status"]],
        ))
    lines += ["", "Les dossiers suivent le modèle `projects/<id>-<directory>/` du registre.", ""]
    return "\n".join(lines)


def check_links(root):
    for path in root.rglob("*.md"):
        if any(part.startswith(".") for part in path.relative_to(root).parts):
            continue
        fenced = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                fenced = not fenced
            if fenced:
                continue
            for destination in LOCAL_LINK.findall(line):
                url = urlsplit(destination)
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (path.parent / unquote(url.path)).resolve()
                require(target.is_relative_to(root) and target.exists(), f"{path.relative_to(root)}:{number} — lien local invalide {destination}")


def check(root, write=False):
    objectives = read_register(root, "objectives", OBJECTIVE_FIELDS, ("supporting_projects",))
    projects = read_register(root, "projects", PROJECT_FIELDS, ("prerequisites",))
    exams = read_register(root, "exams", EXAM_FIELDS)
    validate_plan(objectives, projects, exams)
    views = {
        "docs/objectives-matrix.md": render_matrix(objectives),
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
    except (OSError, ValueError, csv.Error) as error:
        print(f"ÉCHEC — {error}", file=sys.stderr)
        return 1
    print(f"OK — {objectives} objectifs, {projects} projets, {exams} examens et liens Markdown locaux")
    return 0


if __name__ == "__main__":
    sys.exit(main())
