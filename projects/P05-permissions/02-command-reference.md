# Diagnostiquer et régler les droits

| Commande | Syntaxe, effets et contrôle |
| --- | --- |
| `stat -c '%a %A %U %G' -- CHEMIN` | Affiche mode octal, représentation symbolique, utilisateur et groupe. Vérifier l’objet et l’éventuel lien. `man stat`. |
| `namei -l -- CHEMIN` | Déroule les composants et affiche leurs propriétaires et modes. Relever le premier parent non traversable pour l’identité. `man namei`. |
| `chmod 2770 -- DOSSIER`, `chmod g+s -- DOSSIER` | Dans le premier exemple, 2 fixe SGID et 770 fixe rwx pour propriétaire/groupe. La forme symbolique ajoute uniquement le bit. Pour le sticky bit, `+t` sur le dossier. Opération persistante du propriétaire ou de root. Vérifier `stat`. `man chmod`. |
| `chown root:rhcsa-ops -- DOSSIER`, `chgrp rhcsa-ops -- OBJET` | Modifient propriétaire/groupe ou uniquement groupe. Root peut changer le propriétaire. L’utilisateur ordinaire est limité à ses groupes pour les changements permis. Appliquer le mode final après un changement de propriété si des bits spéciaux sont nécessaires. `man chown`, `man chgrp`. |
| `umask 0007`, `umask -S` | Le premier établit le masque courant, le second rend sa forme symbolique. Évaluer dans un sous-shell pour garder la session intacte. Configurer un fichier de profil pour les nouvelles sessions si l’exercice l’exige. `help umask`, `man bash`. |
| `runuser -u IDENTITÉ -- test -w CHEMIN` | Exécute le test sous l’utilisateur avec root comme opérateur. `-w` examine l’accès en écriture. Pour une lecture, essayer aussi d’ouvrir le fichier avec `head`. `runuser -l IDENTITÉ -c 'umask'` observe un shell de connexion. `man runuser`, `man test`. |

## Comparer refus et remédiations

- Un `stat` à 0660 sur le fichier ne montre pas le dossier qui bloque. Employer `namei -l -- CHEMIN` et refaire une lecture sous le compte cible avec `runuser -u NOM -- head -c 1 -- CHEMIN`. `-c 1` borne l’ouverture à un octet utile.
- `chmod g+w` donne l’écriture au groupe sur un objet existant. Modifier l’umask ne transforme pas les objets présents. Comparer un fichier créé par redirection, un dossier issu d’un `mkdir` simple et le résultat d’un `mktemp`. Voir `man umask`, `man open` et `man mkdir`.
- Le mode `3770` d’un dossier combine 2 (SGID), 1 (sticky) et les permissions 770. Pour une observation, comparer le retrait d’une entrée propre au retrait demandé par un autre membre. Contrôler aussi les groupes et la traversée. Voir `man chmod` et `man 7 inode`.
