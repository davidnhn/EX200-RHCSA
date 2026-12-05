# P03 — Backup, Archives and Remote Transfers

Sauvegarder un lot de configuration et transmettre une copie vérifiée au site distant. Compter 95–125 min sur `server01` et `server02` après P01 et P00. Objectifs D01.04, D01.06 et D04.10.

À la racine du projet, en compte apprenant ordinaire, exécuter `bash scripts/setup.sh p03-guide guided`, puis entrer dans le chemin affiché. Pour l’autonome, créer un autre nom avec `autonomous`. Pour le challenge, créer un troisième nom avec `challenge`. Le périmètre privé par défaut est `$HOME/.local/share/ex200/workspaces`. Appeler `bash scripts/validate.sh NOM` depuis le dossier du projet après le travail. La [recette post-reboot](../../docs/vm-validation.md) ajoute les deux preuves.

Sous `server02`, l’encadrant prépare le compte `rhcsa-peer`, le dossier `inbox` privé et le témoin correspondant au jeu. Depuis `server01`, exécuter `bash scripts/validate.sh NOM --remote LAB_ID UUID_DMI_PAIR EMPREINTE_ED25519_SHA256` pour la recette complète de l’état. Avec le contrôle local seul, les résultats réseau sont `NOT_TESTED` et le validateur renvoie 4 si les archives sont correctes. `FAIL` renvoie 1. Les observations des commandes SCP/SFTP sont relevées à part. [Fiche de recette](tests/README.md)

- [Théorie](01-theory.md) · [Commandes](02-command-reference.md)
- [Guidé](03-guided-lab.md) · [Autonome](04-independent-lab.md) · [Challenge](08-challenge.md)
- [Incidents](05-troubleshooting.md) · [Questions](06-knowledge-check.md) · [Checklist](07-exam-checklist.md) · [Corrigé](solutions/solution.md)
