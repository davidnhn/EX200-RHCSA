# Correction P04

Sur `server01` et après snapshot. L’annuaire s’écrit progressivement.

```bash
groupadd -g 45200 rhcsa-ops
groupadd -g 45201 rhcsa-audit
useradd -u 45210 -g rhcsa-audit -m -s /bin/bash rhcsa-analyst
usermod -c 'Analyste exploitation' -aG rhcsa-ops rhcsa-analyst
useradd -u 45211 -g rhcsa-ops -M -s /sbin/nologin rhcsa-batch
useradd -u 45212 -g rhcsa-audit -m -s /bin/bash rhcsa-outsider
useradd -u 45213 -g rhcsa-audit -G rhcsa-ops -m -s /bin/bash rhcsa-review
passwd rhcsa-analyst
chage -m 1 -M 45 -W 7 -E 2099-12-31 rhcsa-analyst
visudo -cf configs/rhcsa-ops.sudoers.example
install -m 0440 -o root -g root configs/rhcsa-ops.sudoers.example /etc/sudoers.d/rhcsa-ops
visudo -c
su - rhcsa-analyst
```

Depuis la session analytique, contrôler `id`, `pwd`, `sudo -n /usr/bin/systemctl is-active sshd.service` et le refus de `sudo -n /usr/bin/systemctl is-active crond.service`. Sortir et lancer le validateur. Pour balayer le cycle de vie, conserver l’observation création/renommage/retrait de l’objet et vérifier qu’un compte de service garde `/sbin/nologin`.

Incident 1. Une session existante garde ses groupes. Comparer `id` et `id rhcsa-analyst`, puis ouvrir une nouvelle session. Vérifier aussi les groupes secondaires précédents pour détecter un remplacement accidentel. Incident 2. L’analyse par `visudo -c` porte sur le fichier installé et ses inclusions. Vérifier mode 0440 et propriétaire root, et comparer exactement la liste d’arguments avec `sudo -l -U`. Préserver l’accès root de la console avant toute modification du fragment.
