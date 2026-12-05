# Rapport du lot 1

5 décembre 2026.

## Fichiers

| Zone | Fichiers créés |
| --- | --- |
| Racine | `README.md`, `AGENTS.md`, `ROADMAP.md`, `CHANGELOG.md`, `.gitattributes`, `.gitignore` |
| Documentation | `docs/official-objectives.md`, `docs/objectives-matrix.md`, `docs/specification-audit.md`, `docs/architecture.md`, `docs/priorities.md`, `docs/rhel9-vs-rhel10.md`, `docs/command-reference.md`, `docs/troubleshooting-guide.md`, `docs/exam-strategy.md`, `docs/glossary.md`, `docs/vm-validation.md` |
| Registres et catalogues | `progress/objectives.csv`, `progress/projects.csv`, `progress/exams.csv`, `projects/README.md`, `mock-exams/README.md` |
| Infrastructure | `infrastructure/README.md`, `infrastructure/inventories/lab.example.yaml` |
| Contrôles | `scripts/check-curriculum.py`, `tests/README.md`, `.github/workflows/curriculum.yml` |
| Suivi | `reports/lot-01.md` |

Aucun fichier préexistant dans le dossier de travail à l’inspection initiale.

## Couverture

Les dix domaines et les 62 objectifs publics sont cartographiés. Chaque objectif a un projet responsable, des écarts à diagnostiquer et des preuves attendues. Les quatre simulations complètes ont chacune dix domaines attribués. Elles associent respectivement 32, 30, 30 et 33 objectifs à des tâches pouvant être communes. Les 62 objectifs restent à implémenter et à vérifier en VM. Les huit examens sont planifiés.

## Anomalies et décisions

La revue a précisé les composantes d’objectifs résumées dans le cahier des charges, la compatibilité des contenus Flatpak et RPM hors ligne, l’isolation de l’examen et l’écart entre les 180 minutes d’entraînement et la durée officielle à confirmer. Les décisions et travaux associés figurent dans [l’audit initial](../docs/specification-audit.md).

## Vérification

| Contrôle exécuté | Résultat observé |
| --- | --- |
| Comparaison manuelle des objectifs publics en anglais et en français et revue de l’archive EX200V93K | 62 puces sur dix domaines. Clarification de D05.06 et D07.05 d’après la formulation anglaise. |
| `python -X utf8 scripts/check-curriculum.py --write`, puis contrôle sans écriture | Les vues correspondent aux registres. Les identifiants, prérequis, correspondances examens et liens Markdown locaux conduisant à un fichier ou dossier sont cohérents. |
| Six variantes incomplètes ou erronées des données en mémoire | Objectif supprimé, projet inconnu, absence de simulation, domaine manquant, prérequis invalide et durée erronée ont été détectés. |
| Analyse PyYAML des deux fichiers YAML et assertions d’inventaire | Workflow lisible, quatre rôles, trois machines par profil, adresses privées distinctes par famille, absence de passerelle configurée et 152 Gio provisionnés. |

## Limites et opérations restantes

- Les contrôles locaux ont été réalisés sur le poste Windows. Le workflow est préparé pour GitHub Actions et attend sa première exécution. Les contrôles ShellCheck, shfmt et Bats s’appliqueront aux scripts Bash des prochains lots.
- Les performances, l’isolement réel, les snapshots, les services, Flatpak, les disques et la persistance restent à vérifier sur RHEL 10. Les temps des sujets sont des cibles de conception à éprouver lors de la recette.
- En P00, relever la minor version RHEL et les identifiants de VM et de disques, effectuer le prévol du matériel, installer le socle depuis l’ISO retenue et vérifier la restauration. Le lot 3 éprouvera les trois origines de paquets et le remote Flatpak hors ligne. Le lot 7 exécutera les sujets depuis des clones propres.
- Avant publication, choisir la licence du dépôt et contrôler les droits de diffusion des contenus de lab. La durée du créneau officiel reste à confirmer lors de la réservation.
