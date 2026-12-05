# Explorer la livraison

Lancer la préparation puis travailler dans le dossier créé. Observer un nom contenant des espaces, un motif littéral et le lien fourni. L’opération n’est pas privilégiée.

```bash
name='incoming/sprint final.txt'
printf 'argument=<%s>\n' "$name"
type -a printf
find incoming -type f -name '*.txt' -print | LC_ALL=C sort
readlink -- incoming/current
stat -c '%A %h %d:%i %n' -- "$name" incoming/current
readlink -f -- /bin
```

Comparer le lien avec sa cible. Pour une copie, travailler sur un dossier de brouillon. Copier `rules [draft].conf` en protégeant les crochets. Dans Vim, modifier une copie de `incoming/ops/notes.txt` et vérifier la ligne enregistrée. Ouvrir `man 1 find` puis rechercher `-name` via la fonction de recherche du pager. Ouvrir ensuite `info coreutils`, comparer avec `apropos 'search for files'`, et trouver une notice existante sous `/usr/share/doc`. Décrire le rôle de `/etc`, `/usr`, `/var` et `/srv` à partir de chemins observés. Reprendre depuis les entrées intactes pour les travaux autonomes.
