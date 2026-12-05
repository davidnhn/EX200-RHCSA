# Commandes et mécanismes

| Besoin | Syntaxe et lecture du résultat |
| --- | --- |
| Résoudre une commande | `type -a printf` affiche toutes les définitions de ce nom, y compris le builtin. Utiliser `command -v` pour une recherche simple et `hash -r` pour invalider le cache du shell. Aucun fichier modifié. `help type`, `man bash`. |
| Voir les arguments | `printf '<%s>\n' "$name"` utilise un format constant et un argument protégé. Tester aussi le littéral avec guillemets simples puis observer l’expansion de glob. Préférer un format constant quand l’entrée vient de l’utilisateur. `help printf`. |
| Filtrer les chemins | `find incoming -type f -name '*.txt' -print` part de l’arbre donné, exige un fichier ordinaire, compare le nom et affiche le chemin. Pour traiter de vrais noms pouvant contenir LF, choisir `-print0` et un lecteur NUL. `man find`. |
| Copier et déplacer | `cp -- SOURCE DEST` crée un autre fichier. `mv -- SOURCE DEST` renomme sur le même FS et peut copier puis retirer la source sur des FS différents. Inspecter le chemin cible et protéger un nom commençant par tiret. Utiliser `-i` en mode interactif si le risque d’écrasement existe. Vérifier avec `cmp` et `stat`. `man cp`, `man mv`. |
| Créer et lire des liens | `ln -- SOURCE DEST` crée une seconde entrée liée au même inode. `ln -s -- CIBLE LIEN` enregistre le texte CIBLE. `stat -c '%d:%i' -- NOM` affiche identifiants de périphérique et inode. `readlink -- LIEN` lit le texte brut. `man ln`, `man stat`. |
| Éditer | `vim FICHIER` ouvre un tampon. `i` insère en mode édition, Échap revient au mode normal, `:w` écrit et `:q` quitte. `:q!` abandonne les changements non écrits. Contrôler avec `cmp` ou `sed -n`. Alternative `vi`. `man vim`. |
| Régler les droits | `chmod 640 -- FICHIER` demande rw pour le propriétaire, r pour le groupe, rien pour autres. Un propriétaire ou root peut modifier le mode. `u=rw,g=r,o=` est la variante symbolique. `stat -c '%a %A' -- FICHIER` relit le mode. `man chmod`. |
| Trouver une syntaxe | `man 1 find` sélectionne section et page. `apropos 'search for files'` cherche dans l’index whatis, `man -k` est équivalent. `info coreutils` ouvre le manuel info puis son index. `rpm -qd coreutils` liste la documentation de ce paquet installé, notamment sous `/usr/share/doc`. Si l’index local manque, relever la condition et vérifier les paquets `man-db`, `info` et documentation. |

## Comparer les erreurs courantes

| Intention | Symptôme | Correction et diagnostic |
| --- | --- | --- |
| Copier un chemin | `cp $name archive/` peut envoyer plusieurs mots et développer des crochets. | `cp -- "$name" archive/` garde un argument et termine les options. L’afficher avec `printf '<%s>\n' "$name"`. |
| Chercher dans un arbre | `find incoming -name *.txt` laisse Bash développer le motif dans le dossier courant. | `find incoming -type f -name '*.txt' -print` remet le motif à find. Tester avec une entrée témoin dans un sous-dossier. |
| Faire un lien relatif | Un texte commençant par `archive/` est résolu depuis `deliver/`. | Utiliser `../archive/FICHIER`. Lire le texte avec `readlink` et l’objet cible avec `stat -L`. |
| Retrouver un manuel | Deux pages portent le même nom. | `man -f NOM` affiche les sections, `man SECTION NOM` sélectionne la page, `rpm -qd PAQUET` liste les fichiers installés. |
