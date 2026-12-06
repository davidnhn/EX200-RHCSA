# Suivi personnel RHCSA

Pour chaque examen, copier [attempts.example.csv](attempts.example.csv) en `attempts.local.csv` et [summary.example.md](summary.example.md) en `summary.local.md`. Relever la version du sujet, la graine, le temps réel, l’aide, les erreurs, le résultat après reboot et les projets à reprendre. Laisser le score sur 300 vide lorsque des points restent non évalués. Ces relevés locaux sont ignorés par Git. [Examens](../../mock-exams/README.md)

Copier [objectives.example.csv](objectives.example.csv) en `objectives.local.csv`. Les fichiers `*.local.csv` sont ignorés par Git. Une ligne correspond à chaque objectif du registre public. Ce suivi décrit votre pratique individuelle, distincte de l’état du dépôt.

| Champ | Valeurs suggérées |
| --- | --- |
| `theory_understood`, `guided_passed`, `independent_passed`, `troubleshooting_passed`, `after_reboot_passed`, `unassisted` | `oui`, `non`, `sans_objet` ou vide pour un contrôle en attente. |
| `duration_minutes` | Durée du dernier passage autonome, en minutes. |
| `last_reviewed` | Date locale au format AAAA-MM-JJ. |
| `mastery` | `à découvrir`, `en cours`, `autonome` ou `à réviser`. |

Utiliser l’identifiant du registre pour retrouver les exercices et planifier une révision. [Matrice des objectifs](../../docs/objectives-matrix.md)

Pour le lot 3, suivre P06, puis P07 et P08 pour les transactions. Pratiquer P09 avant le rapport d’audit de P10. Chronométrer le challenge après l’autonome et noter si un indice a été nécessaire. Rejouer les cas négatifs avec leurs données propres. [Catalogue des projets](../../projects/README.md)

Pour D02.01 à D02.04 et D07.05, garder `after_reboot_passed` vide jusqu’à un vrai redémarrage RHEL 10. Pour D07.05, conserver aussi le relevé CDN avec la version et la provenance, après expurgation des identifiants. Pour D03.01 à D03.04, mettre `sans_objet` pour la persistance du traitement Bash. Un résultat sur fixture permet de suivre le travail de scripting. Consigner séparément les résultats des commandes réelles de P10. [Recette sur VM](../../docs/vm-validation.md)

Pour le lot 4, pratiquer P11 et P12, puis P13 et P14 dans la console VirtualBox. Garder les tâches P15 et la référence NTP de P16 dans leurs propres snapshots. Consigner l’observation des processus, la réponse depuis le pair, le journal d’un boot passé, l’accès rétabli au compte fictif, les déclenchements et la source effectivement sélectionnée. D04.04 et D04.05 n’exigent pas de persistance du processus ponctuel. Pour les autres objectifs du lot, attendre la preuve des deux boots avant de remplir `after_reboot_passed`. [Protocole de validation](../../docs/vm-validation.md)

Pour le lot 5, qualifier les deux médias puis garder des points de départ distincts pour P17, P18 et P19. Consigner les témoins avant les agrandissements et l’absence des objets temporaires retirés. Relever les montages et swap du nouveau boot avant toute commande d’activation. Dans P20, relever les droits des comptes de lab, le résultat de l’écriture, les deux refus et le cycle d’expiration/réactivation. Laisser `after_reboot_passed` vide tant que le contrôle réel de l’invité reste en attente. [Recette de stockage](../../docs/storage-qualification.md)

Pour le lot 6, distinguer la recette de la cible et celle des pairs, par rôle et par famille. Conserver les observations de source, de clé de lab, de contexte et de retour du service après reboot. P25 sert à rejouer les techniques déjà suivies sans ajouter de ligne au registre des 62 objectifs. [Catalogue](../../projects/README.md)
