# P04 — Enterprise Identity Management

Pour l’entreprise fictive Bois du Nord, fournir des identités d’exploitation, d’audit et d’automatisation. Compter 100–140 min sur `server01`, après P00 et P01. Prévoir un snapshot propre, la console, SSH actif, et des UID/GID 45200–45213 disponibles. Objectifs D01.05 et D09.01–D09.04.

Sur `server01`, depuis le projet, lancer `sudo bash scripts/setup.sh LAB_ID UUID_DMI autonomous` sur un snapshot propre. Utiliser `challenge` pour le second scénario. Au terme du travail, lancer `sudo bash scripts/validate.sh LAB_ID UUID_DMI JEU`. Le contrôle automatique de l’état final laisse la preuve du cycle de vie à l’encadrant. En l’absence d’une erreur, ce contrôle rend NOT_TESTED et le code 4 tant que cette étape demande une observation. Voir la [fiche Identités](tests/README.md) et la [recette de persistance](../../docs/vm-validation.md).

- [Théorie](01-theory.md) · [Commandes](02-command-reference.md)
- [Guidé](03-guided-lab.md) · [Autonome](04-independent-lab.md) · [Challenge](08-challenge.md)
- [Incidents](05-troubleshooting.md) · [Questions](06-knowledge-check.md) · [Checklist](07-exam-checklist.md) · [Corrigé](solutions/solution.md)
