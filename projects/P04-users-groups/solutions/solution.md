# Correction P04

Sur `server01` et après snapshot. L’annuaire s’écrit progressivement.

```bash
# -g fixe les identifiants de groupe du contrat.
groupadd -g 45200 rhcsa-ops
groupadd -g 45201 rhcsa-audit
# -u fixe l'UID, -g le groupe principal, -m crée le home et -s fixe le shell.
useradd -u 45210 -g rhcsa-audit -m -s /bin/bash rhcsa-analyst
# -c écrit le commentaire ; -aG ajoute le secondaire sans remplacer les autres.
usermod -c 'Analyste exploitation' -aG rhcsa-ops rhcsa-analyst
# -M omet le home du compte dédié et nologin empêche l'usage interactif.
useradd -u 45211 -g rhcsa-ops -M -s /sbin/nologin rhcsa-batch
useradd -u 45212 -g rhcsa-audit -m -s /bin/bash rhcsa-outsider
useradd -u 45213 -g rhcsa-audit -G rhcsa-ops -m -s /bin/bash rhcsa-review
# passwd lit le secret au terminal. chage fixe les limites de l'annuaire.
passwd rhcsa-analyst
chage -m 1 -M 45 -W 7 -I -1 -E 2099-12-31 rhcsa-analyst
# -c vérifie la syntaxe ; -f nomme le fragment. Install fixe propriétaire et mode.
visudo -cf configs/rhcsa-ops.sudoers.example
install -m 0440 -o root -g root configs/rhcsa-ops.sudoers.example /etc/sudoers.d/rhcsa-ops
visudo -c
su - rhcsa-analyst
```

Depuis la session analytique, contrôler `id`, `pwd`, `sudo -n /usr/bin/systemctl is-active sshd.service` et le refus de `sudo -n /usr/bin/systemctl is-active crond.service`. Sortir et lancer le validateur. Pour balayer le cycle de vie, conserver l’observation création/renommage/retrait de l’objet et vérifier qu’un compte de service garde `/sbin/nologin`.

Incident 1. Une session existante garde ses groupes. Comparer `id` et `id rhcsa-analyst`, puis ouvrir une nouvelle session. Vérifier aussi les groupes secondaires précédents pour détecter un remplacement accidentel. Incident 2. L’analyse par `visudo -c` porte sur le fichier installé et ses inclusions. Vérifier mode 0440 et propriétaire root, et comparer exactement la liste d’arguments avec `sudo -l -U`. Préserver l’accès root de la console avant toute modification du fragment.


Pour le challenge, refaire depuis le snapshot avec `roles-challenge.tsv`. Pour le responsable, utiliser `chage -m 2 -M 30 -W 5 -I 14 -E 2098-06-30 rhcsa-lead` puis `chage -l rhcsa-lead`. `-m` fixe le minimum, `-M` le maximum, `-W` l’avertissement, `-I` l’inactivité post-expiration et `-E` l’échéance du compte. Dans `rhcsa-duty`, limiter la règle au responsable et au chemin avec ses arguments `is-active multi-user.target`. Relire la liste effective et le mode root:root 0440. L’absence du temporaire ne clôt pas la preuve du cycle de vie. Utiliser P04-M01.
