# Référence d’archive et transport

| Commande | Effet et contrôle |
| --- | --- |
| `tar -czf ARCHIVE -C source .` | `-c` crée, `-z` choisit gzip, `-f` indique l’archive, `-C` change le dossier source, `.` archive des noms relatifs. Remplacer `-z` par `-j` pour bzip2. Un fichier archive existant est écrasé. `tar -tzf ARCHIVE` liste. Voir `man tar`. |
| `tar -xzf ARCHIVE -C restore -- ./conf/app.ini` | `-x` extrait dans le dossier préparé avec le chemin exact lu dans le catalogue. Peut écraser une cible. Inspecter et garder un répertoire de restauration séparé. `-O` lit un membre sur stdout sans écrire sur disque. |
| `gzip -c FICHIER`, `gunzip -c FICHIER.gz` | `-c` écrit sur stdout et garde l’original. Rediriger vers un objet différent. `bzip2 -c` et `bunzip2 -c` suivent le même principe. Sans `-c`, vérifier les règles de remplacement avant un essai. `-t` contrôle la lisibilité du flux comprimé. `man gzip`, `man bzip2`. |
| `sha256sum FICHIER` | Lit les octets. `sha256sum -c LISTE` compare le checksum attendu aux chemins indiqués dans la liste. Une empreinte obtenue de manière indépendante évite d’accepter un mauvais fichier. `man sha256sum`. |
| `ssh-keygen -lf CLÉ_PUBLIQUE` | `-l` affiche l’empreinte, `-f` choisit le fichier. Comparer à l’empreinte de console. `ssh-keyscan -T 5 -t ed25519 HÔTE` récupère une clé candidate seulement. `-T` fixe le délai, `-t` le type. `man ssh-keygen`, `man ssh-keyscan`. |
| `ssh -F CONFIG ALIAS COMMANDE` | `-F` choisit un fichier client, l’alias sélectionne l’hôte et le bloc de connexion. Comparer identité et empreinte à la première session. `ssh -G -F CONFIG ALIAS` montre les options résolues sans connexion. `man ssh`, `man ssh_config`. |
| `scp -F CONFIG SOURCE ALIAS:CHEMIN` | Copie dans le chemin distant. Distinguer une cible relative au home et un chemin absolu. Vérifier via `stat` et `sha256sum` sur le pair. `man scp`. |
| `sftp -F CONFIG ALIAS` | Démarre la session de transfert. `pwd` et `lpwd` distinguent les deux répertoires. `get` reçoit, `put` envoie, `chmod` modifie un mode à distance. `help` affiche les commandes. `man sftp`. |

## Erreurs et vérifications comparées

- `tar -xzf case.tar.gz conf/backend.ini` échoue si le catalogue affiche `./conf/backend.ini`. Lire la liste avec `-t` puis donner le membre exact, en protégeant les crochets.
- Comparer `gzip -t ARCHIVE` et `tar -tzf ARCHIVE`. Le premier vérifie le flux compressé, le second interprète aussi la structure tar. Lire `man tar` et `man gzip`.
- `ssh-keyscan` récupère une clé candidate. Valider son empreinte avec `ssh-keygen -lf CLÉ -E sha256` et une preuve de console. `StrictHostKeyChecking yes` refuse une modification de la clé. Avec `BatchMode yes`, une authentification qui nécessite un prompt échoue. Examiner `ssh -G` puis `man ssh_config` en cas d’écart.
- Les options de la session cliente et les expansions distantes sont différentes. Les quotes autour de `'stat -c "%U %a" "$HOME/inbox/case.tar.gz"'` font lire `$HOME` par le shell distant. Voir `man ssh` et `man stat`.
