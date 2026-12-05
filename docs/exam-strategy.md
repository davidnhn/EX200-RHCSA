# Stratégie d’examen blanc

## Préparer la séance

Le correcteur part d’un snapshot propre associé au sujet et lance sa préparation avant le chronomètre. Il vérifie les services locaux, l’absence de NAT, les disques désignés et le retour console. La VM de l’apprenant reçoit l’énoncé et les ressources autorisées. Les solutions, validateurs de notation et historiques de préparation restent du côté correcteur. Le candidat travaille avec les pages de manuel, les pages info et la documentation installée, sans Internet ni IA.

## Gérer les 180 minutes

| Fenêtre indicative | Travail |
| --- | --- |
| 0–10 min | Lire le sujet, relever cibles, contraintes, dépendances et tâches qui affectent le prochain démarrage. |
| 10–125 min | Traiter les tâches par dépendances. Vérifier chaque résultat courant et sa configuration persistante. |
| 125–150 min | Reprendre les tâches bloquées et vérifier les comportements depuis le pair. Contrôler les entrées de boot et de montage avant redémarrage. |
| 150–180 min | Redémarrer si prévu, confirmer le nouveau boot et rejouer les contrôles de persistance et d’accès. |

Un service qui répond localement peut rester inaccessible au pair. Une entrée présente sur disque peut échouer au prochain boot. Garder du temps pour les requêtes distantes et le redémarrage, surtout lorsqu’une correction touche au réseau, à fstab ou à GRUB.

## Corriger sur 300 points

Le sujet fixe ses propres points par tâche et distingue les assertions indépendantes. Par exemple, le barème de lab proposé pour une simulation complète peut répartir 25/20/25/35/40/35/30/25/25/40 points entre D01 et D10. Le correcteur peut répartir autrement selon le scénario, avec un total de 300. Chaque assertion de persistance précise les points concernés et le comportement requis après reboot. Un même résultat ne doit pas compter deux fois.

Le rapport donne par critère l’objectif, les points possibles et obtenus, la preuve et l’écart constaté. Le suivi personnel peut viser plusieurs sujets complets à 270/300 ou plus. La [liste des examens](../mock-exams/README.md) fixe le format prévu et la [recette VM](vm-validation.md) précise les preuves.
