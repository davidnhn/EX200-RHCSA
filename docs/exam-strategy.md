# Stratégie d’examen blanc

## Préparer la séance

Le correcteur part d’un snapshot propre associé au sujet et lance sa préparation avant le chronomètre. Il vérifie les services locaux, l’absence de NAT, les disques désignés et le retour console. La VM de l’apprenant reçoit l’énoncé et les ressources autorisées. Les solutions, validateurs de notation et historiques de préparation restent du côté correcteur. Le candidat travaille avec les pages de manuel, les pages info et la documentation installée, sans Internet ni IA.

## Gérer les 180 minutes

| Fenêtre indicative | Travail |
| --- | --- |
| 0–10 min | Lire le sujet, relever cibles, contraintes, dépendances et tâches qui affectent le prochain démarrage. |
| 10–125 min | Traiter les tâches par dépendances. Vérifier chaque résultat courant et sa configuration persistante. |
| 125–150 min | Reprendre les tâches bloquées et vérifier les comportements depuis le pair. Contrôler les entrées de boot et de montage avant redémarrage. |
| 150–180 min | Vérifier les derniers critères et remettre la tentative. Le correcteur collecte l’état avant reboot. |

Un service qui répond localement peut rester inaccessible au pair. Une entrée présente sur disque peut échouer au prochain boot. Garder du temps pour les requêtes distantes et le redémarrage, surtout lorsqu’une correction touche au réseau, à fstab ou à GRUB.

## Corriger sur 300 points

Chaque sujet fixe les points de critères indépendants pour un total pédagogique de 300. Le correcteur collecte l’état courant à la remise puis contrôle les critères persistants après un vrai reboot, avant toute intervention. Les exercices de démarrage explicitement demandés pendant la séance restent au chronomètre.

Le rapport donne par critère l’objectif, les points, le statut et les observations. La synthèse montre les points acquis, perdus et non évalués, le score sur le total évalué et l’intervalle possible. L’objectif personnel de 270/300 s’applique après évaluation complète. Les durées restent indicatives en attente des essais RHEL 10. [Catalogue](../mock-exams/README.md) · [Protocole des deux modes](../mock-exams/protocol.md)

## Checklist de séance

- [ ] Version de l’énoncé, graine et contexte cohérents avec la copie approuvée.
- [ ] Console, deux rôles de pair et snapshot disponibles. Stockage qualifié si le sujet le demande.
- [ ] Baseline acceptée et copie externe du témoin avant mutation.
- [ ] Preuves intermédiaires, chronomètre et observations manuelles prêts avant de commencer.
- [ ] Remettre, figer le rapport initial puis relever le nouveau boot sans action corrective.
- [ ] Reporter séparément le score hors ligne et l’atelier CDN. Planifier les projets à reprendre.
