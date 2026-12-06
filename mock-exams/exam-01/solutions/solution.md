# Corrigé raisonné · EX01

Dossier des habilitations d’un site d’archives. Réserver 6 minutes au plan, 39 à l’exécution et le reste aux preuves et vérifications.
Repérer dès la lecture les gestes manuels et les dépendances. Confirmer les états courants à la remise, puis vérifier les résultats persistants au reboot de contrôle.

[Méthodes, options, vérifications et diagnostics](../../solution-reference.md)

## EX01-C01 · Trace de session

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Dans /var/lib/ex200-work/EX01, créer shell.txt contenant une seule ligne « EX01 session ». Le fichier se termine par un saut de ligne. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX01-C02 · Capturer un flux

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Enregistrer la sortie standard correspondant au contenu intégral de /srv/ex200-exam-input/EX01/source.txt dans /var/lib/ex200-work/EX01/redirected.txt. Préserver les octets et laisser la source en place. [Projet P02](../../../projects/P02-log-analysis/README.md)

## EX01-C03 · Extraire les incidents

Avec grep, la chaîne citée « ERROR » doit désigner le champ voulu, pas une sous-chaîne d’un message. Préserver ordre et octets, puis comparer le résultat à une lecture indépendante de la source.

Contrôle · Écrire dans /var/lib/ex200-work/EX01/errors.txt les lignes de /srv/ex200-exam-input/EX01/events.log dont le niveau est ERROR, dans l’ordre et sans modification. Les champs sont séparés par un espace. [Projet P02](../../../projects/P02-log-analysis/README.md)

## EX01-C04 · Session distante

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Ouvrir une vraie session depuis server02 vers exam01 avec le compte exam-candidate. Confirmer l’empreinte hôte sur la console avant l’accès. Présenter le nom et l’UID obtenus. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX01-C05 · Changer de compte

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Depuis la console multi-utilisateur, passer au compte operator01 dans une session de ce compte et montrer l’UID, le groupe principal et le dossier personnel utilisés. L’observateur consigne le passage. Effectuer ce passage après la création du compte demandée par la tâche Identités. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX01-C06 · Transmettre une archive

Avec tar, -c crée, -f nomme l’archive, -z sélectionne gzip et -j bzip2. -C rend les noms relatifs au dossier source. Relire le catalogue par -t et vérifier les octets sans extraire sur un emplacement existant.

Contrôle · Créer /var/lib/ex200-work/EX01/backup.tar.gz en compression gzip. L’archive contient exactement source.txt et events.log de /srv/ex200-exam-input/EX01, par leur nom simple et avec leurs octets intacts. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX01-C07 · Éditer un fichier

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Créer /var/lib/ex200-work/EX01/notice.txt avec la ligne « EX01 admissible » et un saut de ligne final. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX01-C08 · Réorganiser la livraison

Examiner les chemins avec ls et stat. Employer mv -- SOURCE DESTINATION après contrôle que la destination est libre, puis comparer son contenu au témoin. -- met fin à l’interprétation des options.

Contrôle · Déplacer /var/lib/ex200-work/EX01/incoming.txt vers /var/lib/ex200-work/EX01/outgoing.txt, sans écraser d’autres données ni changer son contenu. Le chemin de départ doit disparaître. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX01-C09 · Créer les liens

ln crée un autre nom du même inode. ln -s crée une référence textuelle, ici relative au dossier. Comparer stat et readlink séparément.

Contrôle · Dans /var/lib/ex200-work/EX01, conserver links-source.txt. Créer links-hard comme lien physique vers ce fichier et links-symbolic comme lien symbolique relatif ciblant exactement links-source.txt. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX01-C10 · Appliquer des permissions

Appliquer le mode sur le chemin précis avec chmod. Le bit 2 des milliers sur un répertoire conserve le groupe des nouvelles entrées. Contrôler aussi le groupe numérique par stat et tester sous les deux identités.

Contrôle · Rendre /var/lib/ex200-work/EX01/access.txt lisible et inscriptible par son propriétaire, lisible par son groupe et inaccessible aux autres. Le mode final du fichier est 0640. [Projet P05](../../../projects/P05-permissions/README.md)

## EX01-C11 · Consulter la documentation locale

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retrouver hors ligne une référence pertinente dans man, info et /usr/share/doc. Expliquer une option de vérification de fichier et démontrer son effet dans la séance. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX01-C12 · Transférer sur le pair

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis exam01, transférer /srv/ex200-exam-input/EX01/source.txt vers le compte apprenant sur server02 sous le nom EX01-received.txt. Confirmer l’empreinte SSH indépendamment et obtenir sur le pair le même SHA-256 que l’original. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX01-C13 · Rétablir l’accès d’équipe

Appliquer le mode sur le chemin précis avec chmod. Le bit 2 des milliers sur un répertoire conserve le groupe des nouvelles entrées. Contrôler aussi le groupe numérique par stat et tester sous les deux identités.

Contrôle · Sous /var/lib/ex200-work/EX01, obtenir shared comme répertoire de groupe atelier01 (GID 46101) avec mode 2770. Un membre doit pouvoir écrire, un compte étranger doit être refusé. [Projet P05](../../../projects/P05-permissions/README.md)

## EX01-C14 · Confirmer l’accès effectif

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Un membre doit pouvoir écrire dans shared et un compte étranger doit être refusé. [Projet P05](../../../projects/P05-permissions/README.md)

## EX01-C15 · Cycle d’un compte local

Contrôler la disponibilité du nom et de l’UID via getent. useradd -u -s -m crée l’identité affectée. Retirer seulement l’ancien compte expressément préparé, après examen des fichiers et processus qu’il détient.

Contrôle · Livrer operator01 UID 46011, shell /bin/bash et home /home/operator01. Retirer obsolete-01 et préserver les autres comptes. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX01-C16 · Vieillissement de mot de passe

Configurer le mot de passe par saisie interactive. chage -m 1 -M 60 -W 7 fixe minimum, maximum et avertissement. Vérifier par chage -l sans afficher /etc/shadow ni hash.

Contrôle · Sous le compte operator01, configurer un mot de passe de séance actif, minimum 1 jour, maximum 60 et avertissement 7. Le secret reste privé. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX01-C17 · Groupe d’équipe

Créer le groupe avec groupadd -g, puis ajouter un membre avec usermod -aG. -a préserve les autres groupes. Vérifier getent group avant et après.

Contrôle · Livrer atelier01 de GID 46101, avec operator01 comme seul membre supplémentaire déclaré de ce groupe local. Préserver les autres groupes. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX01-C18 · Délégation ciblée

Éditer une règle dédiée via visudo -f. Désigner commande absolue et arguments exacts. Vérifier visudo -c et sudo -l -U COMPTE sur commande positive et négative.

Contrôle · Permettre à operator01 de consulter avec sudo « /usr/bin/systemctl --no-pager status sshd.service ». L’exécution de /usr/bin/id sous sudo doit être refusée. Préserver les délégations existantes. Limiter cette identité aux groupes operator01, atelier01 et à cette seule règle sudo. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX01-C19 · Masque de création

Configurer umask 027 pour l’identité prévue lors d’une vraie session de connexion. Comparer un fichier et un répertoire nouvellement créés. Les objets préexistants gardent leur mode.

Contrôle · Dans une nouvelle session de connexion exam-candidate, le masque par défaut est 0027. Vérifier l’effet sur un nouveau fichier et un nouveau répertoire sans toucher aux modes existants. [Projet P05](../../../projects/P05-permissions/README.md)

## Grille de révision

| Critère | Objectif | Projet |
| --- | --- | --- |
| EX01-C01 | D01.01 | P01 |
| EX01-C02 | D01.02 | P02 |
| EX01-C03 | D01.03 | P02 |
| EX01-C04 | D01.04 | P03 |
| EX01-C05 | D01.05 | P04 |
| EX01-C06 | D01.06 | P03 |
| EX01-C07 | D01.07 | P01 |
| EX01-C08 | D01.08 | P01 |
| EX01-C09 | D01.09 | P01 |
| EX01-C10 | D01.10 | P05 |
| EX01-C11 | D01.11 | P01 |
| EX01-C12 | D04.10 | P03 |
| EX01-C13 | D06.05 | P05 |
| EX01-C14 | D06.05 | P05 |
| EX01-C15 | D09.01 | P04 |
| EX01-C16 | D09.02 | P04 |
| EX01-C17 | D09.03 | P04 |
| EX01-C18 | D09.04 | P04 |
| EX01-C19 | D10.02 | P05 |

## Mise en œuvre et contrôles

Les exemples partent de la VM et du snapshot du sujet. Exécuter les tâches utilisateur sous le compte ordinaire. Le prévol de stockage précède toute mutation. Renseigner les variables du sujet depuis les données et consoles approuvées.

[Programmes Bash, unités et opérations de stockage détaillés](../../solution-reference.md)

### Recette EX01-C01 · Trace de session

La redirection du shell écrit le fichier. Relire les octets et le saut final.

~~~bash
printf '%s\n' 'EX01 session' > /var/lib/ex200-work/EX01/shell.txt
cat -- /var/lib/ex200-work/EX01/shell.txt
~~~

### Recette EX01-C02 · Capturer un flux

La redirection du shell écrit le fichier. Relire les octets et le saut final.

~~~bash
cat -- /srv/ex200-exam-input/EX01/source.txt > /var/lib/ex200-work/EX01/redirected.txt
cmp -- /srv/ex200-exam-input/EX01/source.txt /var/lib/ex200-work/EX01/redirected.txt
~~~

### Recette EX01-C03 · Extraire les incidents

Comparer le champ du niveau. Le message peut lui-même contenir ERROR.

~~~bash
awk '$2 == "ERROR"' /srv/ex200-exam-input/EX01/events.log > /var/lib/ex200-work/EX01/errors.txt
nl -ba /var/lib/ex200-work/EX01/errors.txt
~~~

### Recette EX01-C04 · Session distante

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX01-C05 · Changer de compte

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX01-C06 · Transmettre une archive

Changer de répertoire avec -C, conserver les noms simples. -c crée, -z ou -j compressent et -f désigne le fichier.

~~~bash
tar -czf /var/lib/ex200-work/EX01/backup.tar.gz -C /srv/ex200-exam-input/EX01 source.txt events.log
tar -tf /var/lib/ex200-work/EX01/backup.tar.gz
tar -xOf /var/lib/ex200-work/EX01/backup.tar.gz source.txt | cmp - /srv/ex200-exam-input/EX01/source.txt
~~~

### Recette EX01-C07 · Éditer un fichier

La redirection du shell écrit le fichier. Relire les octets et le saut final.

~~~bash
printf '%s\n' 'EX01 admissible' > /var/lib/ex200-work/EX01/notice.txt
cat -- /var/lib/ex200-work/EX01/notice.txt
~~~

### Recette EX01-C08 · Réorganiser la livraison

Confirmer l’entrée avant déplacement et vérifier le contenu après.

~~~bash
cmp -- /var/lib/ex200-work/EX01/incoming.txt /srv/ex200-exam-input/EX01/source.txt
mv -- /var/lib/ex200-work/EX01/incoming.txt /var/lib/ex200-work/EX01/outgoing.txt
cmp -- /var/lib/ex200-work/EX01/outgoing.txt /srv/ex200-exam-input/EX01/source.txt
~~~

### Recette EX01-C09 · Créer les liens

L’inode est partagé par le lien dur. La cible du lien symbolique est relative à son propre répertoire.

~~~bash
cd -- /var/lib/ex200-work/EX01
ln -- links-source.txt links-hard
ln -s -- links-source.txt links-symbolic
stat -c '%d:%i %h' -- links-source.txt links-hard
readlink -- links-symbolic
~~~

### Recette EX01-C10 · Appliquer des permissions

Le mode est octal. Le SGID d’un répertoire transmet le groupe. Vérifier la traversée des parents sous les deux identités.

~~~bash
touch -- /var/lib/ex200-work/EX01/access.txt
chmod 0640 -- /var/lib/ex200-work/EX01/access.txt
stat -c '%a %U:%G %F' -- /var/lib/ex200-work/EX01/access.txt
~~~

### Recette EX01-C11 · Consulter la documentation locale

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX01-C12 · Transférer sur le pair

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX01-C13 · Rétablir l’accès d’équipe

Le mode est octal. Le SGID d’un répertoire transmet le groupe. Vérifier la traversée des parents sous les deux identités.

~~~bash
install -d -m 2770 -- /var/lib/ex200-work/EX01/shared
sudo chgrp -- 46101 /var/lib/ex200-work/EX01/shared
chmod 2770 -- /var/lib/ex200-work/EX01/shared
stat -c '%a %U:%G %F' -- /var/lib/ex200-work/EX01/shared
~~~

### Recette EX01-C14 · Confirmer l’accès effectif

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX01-C15 · Cycle d’un compte local

Confirmer l’identité obsolète et ses dépendances. -m crée le home et -s choisit le shell.

~~~bash
getent passwd obsolete-01
sudo useradd -u 46011 -m -s /bin/bash operator01
sudo userdel obsolete-01
getent -s files passwd operator01
~~~

### Recette EX01-C16 · Vieillissement de mot de passe

Saisir le mot de passe de lab interactivement. Observer uniquement l’âge et la politique.

~~~bash
sudo passwd operator01
sudo chage -m 1 -M 60 -W 7 operator01
sudo chage -l operator01
~~~

### Recette EX01-C17 · Groupe d’équipe

Créer le GID annoncé et ajouter à la liste existante via -aG. Ouvrir une nouvelle session avant la mesure.

~~~bash
sudo groupadd -g 46101 atelier01
sudo usermod -aG atelier01 operator01
id -Gn operator01
~~~

### Recette EX01-C18 · Délégation ciblée

Éditer seulement le fragment de séance. Vérifier toute la politique et les groupes. L’option --no-pager écarte les fonctions interactives du pager.

~~~bash
sudo visudo -f /etc/sudoers.d/ex01-operator
# operator01 ALL=(root) /usr/bin/systemctl --no-pager status sshd.service
sudo visudo -c
sudo -l -U operator01
id -Gn -- operator01
~~~

### Recette EX01-C19 · Masque de création

Placer umask 027 dans la configuration de connexion qui s’applique au compte. Vérifier uniquement dans une nouvelle session.

~~~bash
umask
probe=$(mktemp -d)
: >"$probe/file"
mkdir "$probe/dir"
stat -c "%a %F" "$probe/file" "$probe/dir"
rmdir "$probe/dir"
rm -- "$probe/file"
rmdir "$probe"
~~~
