# P04 — Enterprise Identity Management

Pour l’entreprise fictive Bois du Nord, fournir des identités d’exploitation, d’audit et d’automatisation. Compter 100–140 min sur `server01`, après P00 et P01. Prévoir un snapshot propre, la console, SSH actif, et des UID/GID 45200–45213 disponibles. Objectifs D01.05 et D09.01–D09.04.

Utiliser l’[annuaire fictif](fixtures/roles.tsv). Les comptes se construisent pendant les exercices. Lancer `sudo bash scripts/setup.sh LAB_ID UUID_DMI` pour vérifier la disponibilité des noms et numéros ainsi que celle de SSH. Depuis P04, `sudo bash scripts/validate.sh LAB_ID UUID_DMI` vérifie le résultat sur `server01`. Pour le [contrôle post-reboot](scripts/validate-after-reboot.sh), placer l’ancien boot ID avant ces deux arguments.

- [Théorie](01-theory.md) · [Commandes](02-command-reference.md) · [Guidé](03-guided-lab.md)
- [Autonomes](04-independent-lab.md) · [Incidents](05-troubleshooting.md) · [Questions](06-knowledge-check.md) · [Checklist](07-exam-checklist.md) · [Corrigé](solutions/solution.md)
