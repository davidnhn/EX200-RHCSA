# Comptes, sessions et accès

| Commande | Syntaxe, effets et preuve |
| --- | --- |
| `getent -s files passwd NOM`, `getent group NOM`, `id NOM` | `-s files` force le fournisseur de fichiers pour la consultation contractuelle. `id` sans argument montre l’identité courante et ses groupes effectifs. Les commandes de lecture ne modifient rien. `man getent`, `man id`, `man nsswitch.conf`. |
| `groupadd -g GID GROUPE`, `groupmod -n NOUVEAU ANCIEN` | `-g` choisit l’identifiant, `-n` renomme un groupe existant. Root, écrit dans l’annuaire de groupes. Vérifier collisions et adhésions. `groupdel GROUPE` retire l’entrée et refuse normalement un groupe principal utilisé. Vérifier propriétaires numériques avant suppression. `man groupadd`, `man groupmod`, `man groupdel`. |
| `useradd -u UID -g GROUPE -m -s SHELL NOM` | `-u` fixe l’UID, `-g` le groupe principal, `-m` crée le home et copie le squelette, `-s` fixe le shell. `-M` omet le home pour le service. Root, écrit dans l’annuaire et éventuellement le FS. `man useradd`. |
| `usermod -aG GROUPE NOM` | Ajoute à la liste secondaire. `-G` sans `-a` remplace la liste. `usermod -c TEXTE NOM` adapte le commentaire. Recréer la session avant de tester. `userdel NOM` retire l’entrée de compte. `-r` ajoute une suppression du home, à omettre ici. `man usermod`, `man userdel`. |
| `passwd NOM`, `passwd -S NOM`, `chage -m 1 -M 45 -W 7 -E 2099-12-31 NOM` | `passwd` saisit le secret hors ligne de commande. `-S` affiche son état. `chage` fixe jours min, max, avertissement et expiration du compte. Relire avec `chage -l`. Les valeurs sont persistantes dans shadow. `man passwd`, `man chage`, `man shadow`. |
| `su - NOM`, `runuser -l NOM -c COMMANDE` | `-` ou `-l` simule une nouvelle connexion. `-c` exécute une commande et la session sort. `runuser` est une alternative réservée à root. Vérifier `id` et `pwd` dans le contexte cible. `man su`, `man runuser`. |
| `visudo -c -f FICHIER`, `sudo -l -U NOM`, `sudo -n COMMANDE` | `-c` vérifie la syntaxe, `-f` choisit le fichier. `sudo -l` liste les droits, `-U` sélectionne l’identité à inspecter si autorisé, `-n` échoue au lieu de demander un secret. Vérifier chemin absolu, arguments et mode du drop-in. `man visudo`, `man sudoers`. |

## Comparer les erreurs courantes

- `usermod -G RHCSA NOM` remplace la liste secondaire. Pour ajouter, fournir `-aG` puis comparer `id NOM` et `id` dans une session nouvelle. Voir `man usermod`, `man id` et `man initgroups`.
- `passwd -l NOM` verrouille l’usage du mot de passe. L’échéance du compte se règle avec `chage -E AAAA-MM-JJ NOM`. `chage -I N` fixe l’inactivité après expiration du mot de passe. `chage -l` rend les dates lisibles. Ces outils modifient shadow comme root. Voir `man passwd` et `man chage`.
- Une règle sudo contenant seulement `/usr/bin/systemctl` peut autoriser des arguments non demandés. Déclarer le chemin et les arguments exigés, vérifier `visudo -c` puis `sudo -n -l -U NOM` en locale C. `sudo -l -U NOM COMMANDE` vérifie le droit de lancer cette commande précise. Lire `man sudo` et `man sudoers`. [Documentation sudo](https://man7.org/linux/man-pages/man8/sudo.8.html)
