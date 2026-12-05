# Livrer la reprise

## A · Inventaire et copies

Créer `deliver/inventory.txt` avec les chemins relatifs des trois fichiers ordinaires `.txt` de `incoming`, dans l’ordre C, avant tout déplacement. Conserver les crochets et les espaces dans tous les noms. Copier `sprint final.txt` et `rules [draft].conf` dans `archive` sans en changer le contenu. Déplacer `-legacy.txt` vers `archive`. Livrer `deliver/notes.txt`, copie du fichier de notes, avec la valeur du champ STATUS passée de `draft` à `reviewed` et un mode 0640.

## B · Alias et références

Créer dans `deliver` un alias physique `copy.txt` du fichier archivé `sprint final.txt` et un alias symbolique `latest` dont le texte est `../archive/sprint final.txt`. Créer `deliver/documentation.txt` avec quatre lignes commençant par `man: `, `info: `, `apropos: ` et `doc: `. Les trois premières expliquent où la syntaxe de recherche ou de copie a été trouvée. La dernière contient le chemin d’un document effectivement lu sous `/usr/share/doc`.
