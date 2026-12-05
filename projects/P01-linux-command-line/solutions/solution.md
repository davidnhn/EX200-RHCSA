# Correction P01

Dans le dossier de travail, avant de déplacer l’ancien fichier.

```bash
mkdir -- archive deliver
find incoming -type f -name '*.txt' -print | LC_ALL=C sort > deliver/inventory.txt
cp -- 'incoming/sprint final.txt' 'incoming/rules [draft].conf' archive/
mv -- incoming/-legacy.txt archive/
cp -- incoming/ops/notes.txt deliver/
vim deliver/notes.txt
chmod 640 -- deliver/notes.txt
ln -- 'archive/sprint final.txt' deliver/copy.txt
ln -s -- '../archive/sprint final.txt' deliver/latest
```

Dans Vim, remplacer la valeur de STATUS et enregistrer. Écrire ensuite les quatre références à partir des résultats réels de `man 1 find`, `info coreutils`, `apropos 'search for files'` et `rpm -qd coreutils`. Examiner un chemin sous `/usr/share/doc` avant de le citer. Exécuter le validateur et comparer les identifiants de périphérique et inode avec `stat`.

Incident 1. Une expansion non citée scinde le nom et peut développer un glob. L’observer avec des délimiteurs `printf`, corriger les guillemets et confirmer le nombre d’arguments. Pour des noms contenant LF, préférer des flux NUL ou des tableaux. Incident 2. `readlink` montre le texte original. Après déplacement, corriger la cible relative selon le nouvel emplacement, puis vérifier par lecture et par déplacement d’une copie entière de l’arbre.
