# Challenge P03 · Remise au site de secours

## P03-C01

Temps conseillé **25 minutes**, jeu `challenge`. Le membre demandé est `./conf/relay [final].ini`. Le témoin à installer par l’encadrant est [peer-challenge.txt](fixtures/peer-challenge.txt). Le nom contenant des crochets doit être préservé. Partir d’un répertoire privé distant sans ancien livrable.

Livrer `deliver/case.tar.gz` et `deliver/case.tar.bz2` avec les membres de `source` à partir de `./`. Dans `restore`, restaurer uniquement le membre de configuration indiqué. Comparer son empreinte avec la source.

Déposer l’archive gzip via SCP sous `inbox/case.tar.gz` sur `server02`. Le compte `rhcsa-peer` garde le fichier en mode 0600. Relever l’empreinte et le propriétaire sur le pair. Depuis une session SFTP, récupérer le témoin `peer.txt` dans `received/peer.txt`. L’encadrant prépare le témoin du jeu sur le compte autorisé et observe les deux manipulations.

[Indices facultatifs](hints.md)
