# Suivi personnel RHCSA

Copier [objectives.example.csv](objectives.example.csv) en `objectives.local.csv`. Les fichiers `*.local.csv` sont ignorés par Git. Une ligne correspond à chaque objectif du registre public. Ce suivi décrit votre pratique individuelle, distincte de l’état du dépôt.

| Champ | Valeurs suggérées |
| --- | --- |
| `theory_understood`, `guided_passed`, `independent_passed`, `troubleshooting_passed`, `after_reboot_passed`, `unassisted` | `oui`, `non`, `sans_objet` ou vide pour un contrôle en attente. |
| `duration_minutes` | Durée du dernier passage autonome, en minutes. |
| `last_reviewed` | Date locale au format AAAA-MM-JJ. |
| `mastery` | `à découvrir`, `en cours`, `autonome` ou `à réviser`. |

Utiliser l’identifiant du registre pour retrouver les exercices et planifier une révision. [Matrice des objectifs](../../docs/objectives-matrix.md)
