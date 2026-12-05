# Un diagnostic doit conserver la qualité de sa source

Une observation peut indiquer présence, absence, état négatif ou erreur d’accès. `systemctl is-active` permet de distinguer une unité inactive d’une interrogation inexploitable. `grep` rend 1 lorsqu’une recherche aboutit sans correspondance, et 2 en cas d’erreur. `rpm --queryformat`, `stat -c` et des champs explicites de `df` évitent de dépendre d’en-têtes localisés. Chaque appel doit conserver son code avant toute analyse.

La substitution `$(...)` capture stdout. En Bash, le statut d’une affectation contenant une substitution provient de la dernière substitution exécutée. `local name=$(...)` combine deux opérations et peut masquer le code attendu. Une variable peut contenir plusieurs lignes. Citer l’expansion, valider la grammaire puis séparer les champs. Un chemin avec espaces rend le découpage fondé sur la disposition d’une table fragile.

Les nombres de `df` décrivent le système de fichiers, les valeurs de `du` décrivent les blocs d’une arborescence et `lsblk` décrit les périphériques. Ces métriques se complètent. Un fichier supprimé encore ouvert peut maintenir des blocs comptés par `df`. Les utilisateurs sont résolus via NSS. L’UID stocké dans un enregistrement doit être rapproché de `id`. Une vérification de mode lisible par `stat` est distincte d’une preuve d’accès sous une autre identité comme en P05.

Le rapport du lab est en lecture seule. Pour les tests automatisés, des doubles ciblés font renvoyer succès, dérive et erreurs avant tout appel à un hôte. Sur les VM RHEL 10, préparer séparément l’observation HTTP vers le seul service prévu et comparer le résultat. Une mention de fixture n’atteste aucun accès réseau réel.
