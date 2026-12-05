# Archives, compression et authentification du pair

`tar` sérialise un arbre et ses métadonnées. gzip et bzip2 compressent un flux. Une archive peut contenir des chemins relatifs dont la forme exacte importe lors d’une extraction sélective. Examiner la liste, les liens et la destination avant toute extraction. Un checksum SHA-256 compare des contenus, sans attester leur provenance par lui-même. Une archive lisible et un transfert intact sont deux preuves différentes.

En SSH, la clé hôte authentifie le serveur. L’utilisateur s’authentifie ensuite avec ses propres identifiants. `known_hosts` ancre la clé attendue à un nom ou un alias. Une empreinte obtenue sur la même voie réseau que celle à vérifier ne suffit pas à établir l’identité du serveur. Utiliser la console du pair comme canal de référence. Sur les versions modernes d’OpenSSH, scp utilise normalement SFTP, avec une interface de copie par chemins. SFTP fournit aussi une session interactive pour parcourir, déposer ou récupérer.

Les permissions côté résultat dépendent de la demande du client, du serveur, de l’umask et du mode de transfert. Contrôler explicitement le mode et le propriétaire sur la destination. Le lien SSH protège le transit, tandis que le mode local protège le fichier au repos.

## Deux couches pour une sauvegarde vérifiable

Un flux tar est une suite d’en-têtes décrivant noms, types, tailles et métadonnées suivis des données et de blocs de remplissage. Le catalogue peut conserver une entrée de lien et une taille sans contenu propre. Avec `tar -C source .`, l’argument `.` devient la racine logique de l’archive, donc le membre se nomme `./conf/…`. Une compression gzip ajoute un flux DEFLATE avec contrôle d’intégrité, tandis que bzip2 utilise un format différent par blocs. Le choix du compresseur change le flux et son coût CPU. Les signatures de format et la lecture des membres valent davantage que le suffixe choisi. La vérification tar compare la représentation, la restauration compare la donnée rendue et la somme distante détecte un changement d’octets.

## Deux identités dans SSH

```mermaid
flowchart LR
    A["Console du pair : empreinte approuvée"] --> C["Client : known_hosts épinglé"]
    C --> H["Vérification de la clé hôte signée"]
    H --> U["Preuve avec la clé utilisateur"]
    U --> S["Session SSH, SCP ou SFTP"]
```

Le serveur prouve la possession de la clé hôte lors de l’échange de clés. Plus tard, le client prouve la possession de sa clé utilisateur. Le serveur compare sa partie publique aux clés autorisées du compte. Cette chaîne distingue l’hôte, le compte puis les permissions Unix du dépôt. La marque de lab DMI publique complète le nom du serveur dans cette session authentifiée. Elle est établie par root lors de la qualification de l’invité.
