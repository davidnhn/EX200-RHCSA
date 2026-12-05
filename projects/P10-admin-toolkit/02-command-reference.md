# Choisir un format exploitable

| Observation | Commande, options et décision attendue |
| --- | --- |
| Annuaire et identités | `getent passwd NOM` interroge NSS. `-s files` restreint aux comptes locaux pour un inventaire de fichiers. `id -u -- NOM` retourne l’UID numérique et `--` protège l’argument. Séparer les champs passwd avec `IFS=: read -r`. |
| Modes et noms | `stat -c '%a:%u:%g' -- FICHIER` rend mode, UID et GID. `find RACINE -type f -print0` émet des noms terminés par NUL. Utiliser `read -r -d ''` côté Bash pour les lire. |
| Disques et volume | `df --output=pcent -- /srv` demande une seule colonne d’occupation du montage contenant le chemin. `du -sk -- RACINE` résume en blocs de 1 Kio. `lsblk --json --output NAME,SIZE,TYPE,MOUNTPOINTS` livre une structure, à lire avec un parseur JSON. Préférer une colonne explicitement choisie au tableau par défaut. |
| Service | `systemctl is-active sshd.service` affiche l’état. Avec `--quiet` seul le statut reste utile. Attendre 0 si actif et traiter 3 et 4 selon le contrat et le résultat constaté sur l’invité. |
| RPM | `rpm -q --queryformat '%{VERSION}-%{RELEASE}.%{ARCH}\n' NOM` lit l’EVR attendue sans analyser une vue d’affichage. La chaîne de format est traitée par RPM. |
| Configurations et journaux | `grep -qxF -- 'enabled=yes' FICHIER` exige une ligne entière et littérale. `awk -F '[|]' ...` traite des champs délimités et `sed -nE 's/^KEY=(.*)$/\1/p'` extrait une valeur. Une erreur de lecture reste distincte d’un avertissement absent. |
| Réponse distante | `curl --noproxy '*' --fail --silent --show-error --connect-timeout 2 --max-time 3 URL` ne passe pas par un proxy et borne l’essai sur l’URL interne approuvée. Observer un refus test sans envoyer de requête à un autre hôte. |

Voir les pages `man getent`, `man id`, `man stat`, `man find`, `man df`, `man du`, `man lsblk`, `man rpm`, `man systemctl`, `man grep`, `man awk`, `man sed` et `man curl`. Une valeur de substitution et le code de la commande sont deux preuves distinctes.
