# Archives, compression et authentification du pair

`tar` sérialise un arbre et ses métadonnées. gzip et bzip2 compressent un flux. Une archive peut contenir des chemins relatifs dont la forme exacte importe lors d’une extraction sélective. Examiner la liste, les liens et la destination avant toute extraction. Un checksum SHA-256 compare des contenus, sans attester leur provenance par lui-même. Une archive lisible et un transfert intact sont deux preuves différentes.

En SSH, la clé hôte authentifie le serveur. L’utilisateur s’authentifie ensuite avec ses propres identifiants. `known_hosts` ancre la clé attendue à un nom ou un alias. Une empreinte obtenue sur la même voie réseau que celle à vérifier ne suffit pas à établir l’identité du serveur. Utiliser la console du pair comme canal de référence. Sur les versions modernes d’OpenSSH, scp utilise normalement SFTP, avec une interface de copie par chemins. SFTP fournit aussi une session interactive pour parcourir, déposer ou récupérer.

Les permissions côté résultat dépendent de la demande du client, du serveur, de l’umask et du mode de transfert. Contrôler explicitement le mode et le propriétaire sur la destination. Le lien SSH protège le transit, tandis que le mode local protège le fichier au repos.
