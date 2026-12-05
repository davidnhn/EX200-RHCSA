# P01 — Linux Command Line Mastery

Un déploiement livre des fichiers dont les noms et droits empêchent une reprise automatisée. Reconstituer une arborescence exploitable et documenter ses choix en 75 à 100 min sur `server01`, avec un compte apprenant et le socle P00. Objectifs principaux D01.01 et D01.07–D01.11 (D01.10 avec P05).

Dans la racine du projet, lancer `bash scripts/setup.sh "$HOME/p01-lab"` pour créer un dossier absent. Travailler dans ce dossier. Contrôler à la fin avec `bash scripts/validate.sh "$HOME/p01-lab"`. Le [test de persistance](scripts/validate-after-reboot.sh) reprend ancien boot ID puis chemin du dossier.

- [Théorie](01-theory.md) · [Commandes](02-command-reference.md) · [Guidé](03-guided-lab.md)
- [Autonomes](04-independent-lab.md) · [Incidents](05-troubleshooting.md) · [Questions](06-knowledge-check.md) · [Checklist](07-exam-checklist.md) · [Corrigé](solutions/solution.md)
