# Explorer la livraison

## P01-G01

Dans le workspace du jeu `guided`, observer la différence entre le texte saisi et les arguments réellement transmis.

```bash
# L'affectation conserve le nom ; les doubles guillemets gardent un seul argument.
name='incoming/sprint final.txt'
printf 'argument=<%s>\n' "$name"
# -a énumère les définitions du nom, builtin compris.
type -a printf
# -type f exclut les liens, -name reçoit un glob littéral.
# LC_ALL fixe l'ordre de sort pour cette seule commande.
find incoming -type f -name '*.txt' -print | LC_ALL=C sort
# readlink lit le texte brut ; stat relit le mode, le compteur de liens et l'inode.
readlink -- incoming/current
stat -c '%A %h %d:%i %n' -- "$name" incoming/current
# -f résout chaque composant du chemin.
readlink -f -- /bin
```

Créer un brouillon et y copier le fichier à crochets. Dans Vim, `i` permet l’insertion, Échap revient au mode normal et `:wq` écrit puis quitte. Modifier une copie de `incoming/ops/notes.txt`. Avec `diff -u`, observer le contexte autour de la ligne modifiée. Ouvrir `man 1 find` (section des exécutables), `info coreutils` (index hiérarchique) et `apropos 'search for files'` (résumés). Lire un fichier sous `/usr/share/doc` trouvé par `rpm -qd coreutils`. Expliquer le rôle de chemins observés dans `/etc`, `/usr` et `/var`.

Comparer `printf '<%s>\n' $name` et `printf '<%s>\n' "$name"`. Le nombre de lignes rend le découpage visible. [Référence](02-command-reference.md)
