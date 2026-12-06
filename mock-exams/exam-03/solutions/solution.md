# Corrigé raisonné · EX03

Espace de production Mercure. Réserver 9 minutes au plan, 58 à l’exécution et le reste aux preuves et vérifications.
Repérer dès la lecture les gestes manuels et les dépendances. Confirmer les états courants à la remise, puis vérifier les résultats persistants au reboot de contrôle.

[Méthodes, options, vérifications et diagnostics](../../solution-reference.md)

## EX03-C01 · Partitionner GPT

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Sur les deux VDI qualifiés seulement, livrer les partitions GPT numérotées du plan de stockage. Vérifier type et alignement au Mio. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX03-C02 · Retirer la partition temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retirer une entrée temporaire vide de la séance et garder la preuve de son absence. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX03-C03 · Gérer les PV

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Les partitions B1 et B2 désignées sont deux PV avec identités distinctes. [Projet P18](../../../projects/P18-lvm/README.md)

## EX03-C04 · Créer et retirer un PV temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Lors d’un essai séparé du snapshot, créer et retirer le PV temporaire B3 vide hors VG, puis démontrer l’absence de signature du PV retiré. [Projet P18](../../../projects/P18-lvm/README.md)

## EX03-C05 · Composer le groupe

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Le groupe ex200-ex03 contient exactement B1 et B2, tous deux inventoriés. Vérifier le groupe après reboot. [Projet P18](../../../projects/P18-lvm/README.md)

## EX03-C06 · Tracer l’ajout de B2

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Relever l’identité de B1 et B2 avant et après l’ajout de B2, ainsi que l’identité stable du groupe. [Projet P18](../../../projects/P18-lvm/README.md)

## EX03-C07 · Gérer les LV

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Dans ex200-ex03, livrer le LV linéaire work de 1408 Mio. [Projet P18](../../../projects/P18-lvm/README.md)

## EX03-C08 · Créer et retirer un LV temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Démontrer la création et la suppression d’un LV temporaire vide du même groupe sans toucher aux volumes utilisés. [Projet P18](../../../projects/P18-lvm/README.md)

## EX03-C09 · Montage durable

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Monter le FS ext4 d’A1 par son UUID de FS sur /mnt/ex200-ex03-keep avec nodev,nosuid. Préserver les autres entrées fstab et établir ce montage sans intervention après reboot. [Projet P19](../../../projects/P19-mounts-swap/README.md)

## EX03-C10 · Ajout non destructif et swap

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Ajouter la swap sur A4 et la retrouver active après redémarrage. Vérifier le témoin de A1 sous /mnt/ex200-ex03-keep. L’état de référence du témoin doit rester inchangé au fil des ajouts. [Projet P19](../../../projects/P19-mounts-swap/README.md)

## EX03-C11 · Monter trois formats

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Livrer A2 VFAT, A1 ext4 et A3 XFS. Utiliser les points /mnt/ex200-ex03-exchange, /mnt/ex200-ex03-keep et /mnt/ex200-ex03-data avec rw,nodev,nosuid. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX03-C12 · Tester le cycle de montage

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Observer une lecture, une écriture et un démontage contrôlé, puis remettre les montages de recette. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX03-C13 · Accéder à un export NFS

Comparer la source réelle et la version de protocole. Pour une carte indirecte, vérifier master, racine et clé, puis déclencher depuis l’identité autorisée. Un montage hard peut rester bloqué au noyau, utiliser la console et rétablir la source.

Contrôle · Monter 10.200.20.10:/srv/ex200-nfs/ex03 sur /mnt/ex200-ex03-nfs en NFSv4.2, hard,nodev,nosuid. Lire le témoin « EX03 export ». Observer le démontage, puis restaurer la vue pour la correction. [Projet P20](../../../projects/P20-nfs-autofs/README.md)

## EX03-C14 · Automonter l’export

Comparer la source réelle et la version de protocole. Pour une carte indirecte, vérifier master, racine et clé, puis déclencher depuis l’identité autorisée. Un montage hard peut rester bloqué au noyau, utiliser la console et rétablir la source.

Contrôle · Rendre l’export 10.200.20.10:/srv/ex200-nfs/ex03 disponible par une carte indirecte sous /mnt/ex200-ex03-auto/share, en NFSv4.2, hard,nodev,nosuid. Observer le déclenchement et l’expiration, puis un nouvel accès au témoin. Rejouer après reboot. Configurer le délai d’expiration de la carte à 30 secondes. [Projet P20](../../../projects/P20-nfs-autofs/README.md)

## EX03-C15 · Agrandir le LV et ext4

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Agrandir le LV work de ex200-ex03 à 1408 Mio et le FS ext4 jusqu’à sa capacité disponible. Conserver le témoin initial à /mnt/ex200-ex03-lv/witness.txt, monter avec nodev,nosuid et vérifier intégrité, taille et disponibilité après reboot. Faire relever les identités, la taille et l’empreinte du témoin avant extension. [Projet P18](../../../projects/P18-lvm/README.md)

## EX03-C16 · Rétablir l’accès d’équipe

Appliquer le mode sur le chemin précis avec chmod. Le bit 2 des milliers sur un répertoire conserve le groupe des nouvelles entrées. Contrôler aussi le groupe numérique par stat et tester sous les deux identités.

Contrôle · Sous /var/lib/ex200-work/EX03, obtenir shared comme répertoire de groupe atelier03 (GID 46103) avec mode 2770. Un membre doit pouvoir écrire, un compte étranger doit être refusé. [Projet P05](../../../projects/P05-permissions/README.md)

## EX03-C17 · Confirmer l’accès effectif

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Un membre doit pouvoir écrire dans shared et un compte étranger doit être refusé. [Projet P05](../../../projects/P05-permissions/README.md)

## Grille de révision

| Critère | Objectif | Projet |
| --- | --- | --- |
| EX03-C01 | D05.01 | P17 |
| EX03-C02 | D05.01 | P17 |
| EX03-C03 | D05.02 | P18 |
| EX03-C04 | D05.02 | P18 |
| EX03-C05 | D05.03 | P18 |
| EX03-C06 | D05.03 | P18 |
| EX03-C07 | D05.04 | P18 |
| EX03-C08 | D05.04 | P18 |
| EX03-C09 | D05.05 | P19 |
| EX03-C10 | D05.06 | P19 |
| EX03-C11 | D06.01 | P17 |
| EX03-C12 | D06.01 | P17 |
| EX03-C13 | D06.02 | P20 |
| EX03-C14 | D06.03 | P20 |
| EX03-C15 | D06.04 | P18 |
| EX03-C16 | D06.05 | P05 |
| EX03-C17 | D06.05 | P05 |

## Mise en œuvre et contrôles

Les exemples partent de la VM et du snapshot du sujet. Exécuter les tâches utilisateur sous le compte ordinaire. Le prévol de stockage précède toute mutation. Renseigner les variables du sujet depuis les données et consoles approuvées.

[Programmes Bash, unités et opérations de stockage détaillés](../../solution-reference.md)

### Recette EX03-C01 · Partitionner GPT

Pour gpt, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX03-C02 · Retirer la partition temporaire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX03-C03 · Gérer les PV

Pour pv, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX03-C04 · Créer et retirer un PV temporaire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX03-C05 · Composer le groupe

Pour vg, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
sudo lvs -o lv_name,lv_uuid,lv_size,devices ex200-ex03
~~~

### Recette EX03-C06 · Tracer l’ajout de B2

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX03-C07 · Gérer les LV

Pour lv, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
sudo lvs -o lv_name,lv_uuid,lv_size,devices ex200-ex03
~~~

### Recette EX03-C08 · Créer et retirer un LV temporaire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX03-C09 · Montage durable

Pour persist, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX03-C10 · Ajout non destructif et swap

Pour swap, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX03-C11 · Monter trois formats

Pour filesystems, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX03-C12 · Tester le cycle de montage

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX03-C13 · Accéder à un export NFS

Ajouter la ligne à fstab. _netdev ordonne le montage après le réseau. Confirmer le point précis avant et après reboot.

~~~bash
# 10.200.20.10:/srv/ex200-nfs/ex03 /mnt/ex200-ex03-nfs nfs vers=4.2,hard,nodev,nosuid,_netdev 0 0
sudo findmnt --verify
sudo systemctl daemon-reload
sudo mount -- /mnt/ex200-ex03-nfs
cat -- /mnt/ex200-ex03-nfs/witness.txt
~~~

### Recette EX03-C14 · Automonter l’export

Installer les deux cartes en root:root, 0644. Observer sans parcourir le répertoire, puis lire, attendre l’expiration et relire.

~~~bash
# /etc/auto.master.d/ex03.autofs
# /mnt/ex200-ex03-auto /etc/auto.ex03 --timeout=30
# /etc/auto.ex03
# share -fstype=nfs,vers=4.2,hard,nodev,nosuid 10.200.20.10:/srv/ex200-nfs/ex03
sudo systemctl enable --now autofs.service
sudo systemctl reload autofs.service
findmnt -t nfs,nfs4
cat -- /mnt/ex200-ex03-auto/share/witness.txt
# Fermer les accès, attendre la disparition dans findmnt et répéter la lecture.
~~~

### Recette EX03-C15 · Agrandir le LV et ext4

Pour grow, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
sudo lvs -o lv_name,lv_uuid,lv_size,devices ex200-ex03
~~~

### Recette EX03-C16 · Rétablir l’accès d’équipe

Le mode est octal. Le SGID d’un répertoire transmet le groupe. Vérifier la traversée des parents sous les deux identités.

~~~bash
install -d -m 2770 -- /var/lib/ex200-work/EX03/shared
sudo chgrp -- 46103 /var/lib/ex200-work/EX03/shared
chmod 2770 -- /var/lib/ex200-work/EX03/shared
stat -c '%a %U:%G %F' -- /var/lib/ex200-work/EX03/shared
~~~

### Recette EX03-C17 · Confirmer l’accès effectif

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.
