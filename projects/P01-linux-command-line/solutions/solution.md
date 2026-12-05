# Correction P01

Dans le jeu autonome. Pour le challenge, reprendre les noms de son énoncé et les valeurs `released` et `0644`. La préparation des liens se fait après les copies.

```bash
document='recette 07.txt'
configuration='routing [green].conf'
legacy='-retired.txt'
mkdir -- archive deliver
# Trier avant déplacement afin que l'ancien fichier figure dans le rapport.
find incoming -type f -name '*.txt' -print | LC_ALL=C sort > deliver/inventory.txt
# -- termine les options, et chaque expansion entre guillemets donne un argument.
cp -- "incoming/$document" "incoming/$configuration" archive/
mv -- "incoming/$legacy" archive/
cp -- incoming/ops/notes.txt deliver/
# Echap puis :wq après la modification de STATUS.
vim deliver/notes.txt
# 600 réserve lecture et écriture au propriétaire.
chmod 600 -- deliver/notes.txt
ln -- "archive/$document" deliver/copy.txt
# -s crée un lien symbolique. Sa résolution commence dans deliver.
ln -s -- "../archive/$document" deliver/latest
stat -c '%d:%i' -- "archive/$document" deliver/copy.txt
```

Les paires périphérique et inode doivent être identiques. Trouver les quatre références depuis `man 1 find`, `info coreutils`, `apropos 'search for files'` et `rpm -qd coreutils`. Le validateur peut vérifier le fichier cité. L’encadrant observe l’édition et la recherche.

P01-I01. Le quoting restaure la frontière de l’argument. Pour des noms contenant LF, préférer des flux NUL. P01-I02. Lire le texte du lien et recalculer la cible depuis son parent. Retester après déplacement d’une copie entière de l’arbre.
