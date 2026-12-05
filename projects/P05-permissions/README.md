# P05 — Secure Collaborative File Server

Mettre en place deux espaces locaux pour l’équipe Bois du Nord, puis dépanner les accès. Compter 80–115 min sur `server01` après la validation de P04 et un snapshot. Objectifs D01.10, D06.05 et D10.02. SGID, SUID et sticky bit servent de compléments sur les modes Unix. P05 travaille le contrôle des droits sur un serveur, sans exporter les répertoires sur le réseau.

Depuis P05, lancer `sudo bash scripts/setup.sh LAB_ID UUID_DMI` pour vérifier le point de départ. Après réalisation, lancer `sudo bash scripts/validate.sh LAB_ID UUID_DMI`. Le script teste des accès sous les comptes de P04, crée des sondes jetables et en retire uniquement les objets de sonde. Le [contrôle de persistance](scripts/validate-after-reboot.sh) vérifie que le boot ID a changé puis relance les contrôles.

- [Théorie](01-theory.md) · [Commandes](02-command-reference.md) · [Guidé](03-guided-lab.md)
- [Autonomes](04-independent-lab.md) · [Incidents](05-troubleshooting.md) · [Questions](06-knowledge-check.md) · [Checklist](07-exam-checklist.md) · [Corrigé](solutions/solution.md)
