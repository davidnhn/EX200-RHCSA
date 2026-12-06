# Modes et chemin de résolution

Sous Unix, les bits rwx sont choisis dans la classe propriétaire, groupe ou autres selon les identités effectives. Pour un répertoire, r énumère, x traverse et w associé à x permet de modifier les entrées. Le droit d’effacer ou de renommer un nom dépend du répertoire parent, où le sticky bit protège les noms contre certains tiers même si le dossier reste modifiable par le groupe.

L’umask retire des bits du mode demandé par le processus. Un fichier demandé en 0666 et un dossier en 0777 deviennent typiquement 0660 et 0770 avec 0007. Des ACL par défaut, le mode explicitement demandé ou un comportement de création différent peuvent changer ce calcul. Le SGID d’un répertoire transmet le groupe parent aux nouveaux objets. SGID et umask répondent à deux questions différentes, le groupe attribué et ses permissions.

Sur un binaire exécutable, SUID et SGID peuvent modifier l’UID ou le GID effectif lors de `execve`, avec des exceptions comme `nosuid`. On se limite à l’observation des fichiers existants. Un bit spécial ne contourne pas à lui seul un refus de la politique SELinux. Une session fraîche permet d’observer le masque et les groupes utilisés pour les créations suivantes.

## De la demande de création à la décision d’accès

L’administrateur qui écrit un mode influence les bits stockés dans l’inode. Pour la création d’un fichier ordinaire, un redirigeant comme Bash demande habituellement 0666 et le noyau applique `mode & ~umask`. Pour `mkdir` sans mode explicite, la demande est 0777. Le SGID du parent peut aussi propager le groupe et le bit SGID aux sous-répertoires. Par exemple, avec 0027 dans un parent SGID, on observe typiquement un fichier 0640 et un sous-répertoire 2750. Un appel comme `mktemp` choisit volontairement un mode plus restrictif, ce qui en fait un mauvais témoin de l’umask habituel. Une ACL par défaut change également le résultat de la création.

```mermaid
flowchart LR
    A["Processus : identités et umask"] --> B["Parents : traversée, SGID, ACL"]
    B --> C["Inode : propriétaire, groupe, mode"]
    C --> D["Opération : lecture, écriture ou retrait d'un nom"]
    D --> E["Décision DAC et politique SELinux"]
```

Le droit `x` requis sur chaque parent intervient avant la lecture de l’inode final. Les classes propriétaire, groupe et autres forment un choix. Le propriétaire n’obtient pas les droits de la classe groupe en additionnant les trois. Le sticky bit conditionne la suppression et le renommage dans le parent par le propriétaire du nom, le propriétaire du parent ou un acteur privilégié. Il n’empêche pas l’écriture du contenu si le fichier reste modifiable par un tiers.

Le SUID d’un binaire peut régler l’identité effective au lancement par `execve(2)`. Un montage `nosuid` ou les protections de processus peuvent écarter ce comportement. Observer les modes de binaires installés sans modifier leur configuration. Le SGID d’un répertoire contrôle l’héritage du groupe. Ces effets sont indépendants de la décision SELinux appliquée à l’opération.
## Lecture des accès effectifs

Le parcours d’un chemin exige le droit de traversée sur chaque répertoire parent. Un fichier à 0660 peut rester inaccessible si un parent est à 0700 sous un autre propriétaire. Avec le bit SGID, le nouveau fichier hérite du GID du répertoire. Avec le sticky bit, l’effacement d’une entrée d’un répertoire partagé est limité à son propriétaire, au propriétaire du répertoire ou à l’administrateur. Une ACL peut compléter les permissions du mode et son masque limite les entrées nommées.

Lire séparément `namei -l CHEMIN` pour les parents, `stat -c '%a %U:%G' CHEMIN` pour l’objet et `id -Gn` dans une nouvelle session. Tester la lecture, l’écriture et le retrait dans un répertoire témoin. Une connexion ouverte avant un changement de groupes conserve ses groupes jusqu’au renouvellement de session. Consulter `man path_resolution`, `man chmod` et `man acl`.
