# Modes et chemin de résolution

Sous Unix, les bits rwx sont choisis dans la classe propriétaire, groupe ou autres selon les identités effectives. Pour un répertoire, r énumère, x traverse et w associé à x permet de modifier les entrées. Le droit d’effacer ou de renommer un nom dépend du répertoire parent, où le sticky bit protège les noms contre certains tiers même si le dossier reste modifiable par le groupe.

L’umask retire des bits du mode demandé par le processus. Un fichier demandé en 0666 et un dossier en 0777 deviennent typiquement 0660 et 0770 avec 0007. Des ACL par défaut, le mode explicitement demandé ou un comportement de création différent peuvent changer ce calcul. Le SGID d’un répertoire transmet le groupe parent aux nouveaux objets. SGID et umask répondent à deux questions différentes, le groupe attribué et ses permissions.

Sur un binaire exécutable, SUID et SGID peuvent modifier l’UID ou le GID effectif lors de `execve`, avec des exceptions comme `nosuid`. On se limite à l’observation des fichiers existants. Un bit spécial ne contourne pas à lui seul un refus de la politique SELinux. Une session fraîche permet d’observer le masque et les groupes utilisés pour les créations suivantes.
