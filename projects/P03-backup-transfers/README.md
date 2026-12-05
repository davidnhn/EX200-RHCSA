# P03 — Backup, Archives and Remote Transfers

Sauvegarder un lot de configuration et transmettre une copie vérifiée au site distant. Compter 95–125 min sur `server01` et `server02` après P01 et P00. Objectifs D01.04, D01.06 et D04.10.

Exécuter `bash scripts/setup.sh "$HOME/p03-lab"` sur `server01`. Le pair prépare `rhcsa-peer`, son dossier privé `inbox` et une copie de [peer.txt](fixtures/peer.txt) à la racine de son répertoire personnel. Démarrer SSH seulement sur le réseau interne. À la fin lancer `bash scripts/validate.sh "$HOME/p03-lab" --remote` depuis `server01`. Sans `--remote`, le test reste local. [Validation après redémarrage](scripts/validate-after-reboot.sh)

- [Théorie](01-theory.md) · [Commandes](02-command-reference.md) · [Guidé](03-guided-lab.md)
- [Autonomes](04-independent-lab.md) · [Incidents](05-troubleshooting.md) · [Questions](06-knowledge-check.md) · [Checklist](07-exam-checklist.md) · [Corrigé](solutions/solution.md)
