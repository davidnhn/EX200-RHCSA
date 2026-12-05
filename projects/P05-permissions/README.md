# P05 — Secure Collaborative File Server

Mettre en place deux espaces locaux pour l’équipe Bois du Nord, puis dépanner les accès. Compter 80–115 min sur `server01` après la validation de P04 et un snapshot. Objectifs D01.10, D06.05 et D10.02. SGID, SUID et sticky bit servent de compléments sur les modes Unix. P05 travaille le contrôle des droits sur un serveur, sans exporter les répertoires sur le réseau.

Sur `server01`, depuis le projet, lancer `sudo bash scripts/setup.sh LAB_ID UUID_DMI autonomous` sur un snapshot propre. Utiliser `challenge` pour le second scénario. Au terme du travail, lancer `sudo bash scripts/validate.sh LAB_ID UUID_DMI JEU`. Le validateur vérifie les créations sous les deux identités, effectue les accès et efface les sondes via un nettoyage limité aux noms créés. Voir la [fiche Droits de collaboration](tests/README.md) et la [recette de persistance](../../docs/vm-validation.md).

- [Théorie](01-theory.md) · [Commandes](02-command-reference.md)
- [Guidé](03-guided-lab.md) · [Autonome](04-independent-lab.md) · [Challenge](08-challenge.md)
- [Incidents](05-troubleshooting.md) · [Questions](06-knowledge-check.md) · [Checklist](07-exam-checklist.md) · [Corrigé](solutions/solution.md)
