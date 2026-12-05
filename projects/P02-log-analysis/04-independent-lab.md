# Compte rendu d’astreinte

## A · Extraire sans masquer une erreur

Dans `deliver/alerts.tsv`, livrer tous les enregistrements contenant exactement WARNING ou ERROR dans le quatrième champ. Garder l’ordre du journal et les quatre premiers champs, séparés par des tabulations, sans en-tête. Le rapport `deliver/errors.txt` doit contenir exactement `missing.log` sur une ligne. Le produire après avoir effectivement isolé stderr lors de la lecture simultanée du journal présent et de `logs/missing.log`, et être capable d’expliquer le code retour obtenu.

## B · Regrouper et isoler les connexions refusées

Dans `deliver/summary.tsv`, écrire service puis nombre d’alertes, séparés par une tabulation, en ordre C des services. Dans `deliver/ssh-denied.txt`, livrer une liste triée et dédupliquée des comptes dont l’événement exact est `deny` pour le service `sshd`, sans entrée d’un autre service. Les valeurs sont dans le champ détails, après `acct=`.
