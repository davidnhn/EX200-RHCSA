# Production des sauvegardes

## A · Archivage et restauration ciblée

Livrer `deliver/case.tar.gz` et `deliver/case.tar.bz2`. Chaque archive contient l’arbre de `source` et commence au membre `./`. Restaurer seulement le fichier de configuration dans `restore/conf/app.ini`. Présenter le catalogue et les empreintes des fichiers restauré et original.

## B · Dépôt inter-VM et récupération

Avec une clé hôte confirmée en console, déposer la copie gzip dans `inbox/case.tar.gz` sur `server02` en SCP. Le seul propriétaire peut lire et écrire le fichier à distance. Consigner une comparaison d’empreintes des deux côtés. Avec une session SFTP, récupérer le témoin distant `peer.txt` sous `received/peer.txt`. Conserver le fichier de clés hôtes du projet et démontrer la connexion depuis `server01`.
