# Qualification des deux disques de stockage EX200

Cette recette concerne EX200-server01 qualifiée sous RHEL 10 x86_64 et VirtualBox. Elle précède toute opération de P17 à P19. Le système est sur le port SATA 0. Seuls les VDI dédiés aux ports 1 et 2, chacun de 8 Gio (8 589 934 592 octets), appartiennent au lot. Le port 3 est réservé au DVD. Un nom /dev/sdX et une taille similaire ne suffisent jamais à autoriser une opération.

~~~mermaid
flowchart LR
    V[Console et inventaire VirtualBox] --> M[UUID VDI et port SATA]
    G[Console RHEL et marque de lab] --> D[UUID DMI et rôle server01]
    M --> C[Corrélation opérateur]
    D --> C
    P[udev, sysfs, LSBLK et by-id] --> C
    C --> S[Snapshot et inventaire privé]
    S --> T[Prévol en lecture seule]
    T --> U[Confirmation humaine juste avant le geste]
~~~

## Qualification et snapshot

1. Relever les ressources et installer depuis l’ISO authentifiée suivant la [qualification RHEL 10](qualification-rhel10.md). Observer depuis la console l’identifiant du lab, le rôle et l’UUID DMI. Ne pas réutiliser les données d’un clone.
2. Sur Windows, lire VBoxManage showvminfo EX200-server01 --machinereadable et, pour chacun des deux médias inventoriés, VBoxManage showmediuminfo disk UUID. Noter le contrôleur, le port, l’UUID du média, sa chaîne de parenté, le type normal et sa capacité. Un UUID VDI est une donnée attestée côté hyperviseur. L’invité ne l’infère pas d’un nom de périphérique ou d’un numéro de série.
3. Depuis la console de l’invité, comparer la marque root /etc/rhcsa-lab-id et la version RHEL. Relier media/port au lien stable by-id, ID_SERIAL_SHORT, ID_PATH, taille et major:minor. Utiliser des lectures telles que lsblk -b -o NAME,TYPE,SIZE,MAJ:MIN,PKNAME,SERIAL,PTTYPE,PARTUUID, udevadm info --query=property --name=LIEN, findmnt -no SOURCE / et lsblk -s sur le chemin bloc constaté. Identifier aussi /boot et /boot/efi. Exclure chacun de leurs disques et toutes leurs dépendances et descendants.
4. Confirmer l’absence de montage, swap, holder étranger, processus utilisant le bloc ou signature non prévue. Pour une base vierge, garder la sortie de wipefs --no-act, la vue complète sysfs et les rapports LVM. Garder les contextes et les opérations sur les deux disques séparés de l’environnement RHCE.
5. Arrêter normalement. Faire un snapshot à froid qui capture les deux médias en plus de la VM, et vérifier la chaîne de restauration. Rejouer la restauration sur le clone de qualification autorisé avec un témoin non sensible lorsque les conditions le permettent. Corréler les deux UUID des **médias d’exercice** couverts. Consigner le snapshot et le résultat. Cette vérification n’est pas demandée sur le poste hôte ou sur un disque système.

## Inventaire privé par état

Copier [le gabarit d’inventaire](../infrastructure/inventories/storage.example.json), le compléter dans la VM sous un chemin privé réservé à root, par exemple /root/ex200-storage.local.json, en root:root et 0600. Les UUID, séries, chemins, preuves et sorties brutes restent locaux. Pour chaque changement d’état, établir **avant le geste** le plan attendu et relever **après le geste** les UUID que la commande vient de générer. Un encadrant valide le rapprochement. L’inventaire autorise un état à contrôler, il ne constitue pas sa preuve.

- disks lie storage_a à SATA 1 et storage_b à SATA 2. La propriété media_uuid identifie le VDI vérifié. serial, id_path, by_id, bytes et devno lient le média à ce que l’invité a constaté. Un changement de major:minor après reboot exige une nouvelle corrélation à paramètres stables inchangés avant de mettre à jour le relevé privé.
- stage.objects doit contenir les deux entrées disk avec bytes, table (chaîne vide ou gpt), signatures, mount et swap. Une signature est un objet type et uuid, tels que renvoyés par wipefs. Un disque vierge a une liste vide, une table vide, aucun enfant ni usage. Pour GPT, inclure les signatures de la table (y compris les deux en-têtes et le MBR protecteur si l’outil les montre), puis toutes les partitions. Le contrôleur compare leur parent, numéro, PARTUUID et taille.
- Une partition possède ref (préfixe ex200-), kind part, disk (un des deux rôles), number, partuuid, bytes, signatures, mount et swap. Un LV possède kind lvm, ref, vg, name, lv_uuid, bytes, signatures, mount et swap. La recette vérifie des LV linéaires actifs. Les LV non actifs ou d’une autre topologie sont refusés à ce stade. Une partition ou un disque PV déclare en plus son ref, son uuid LVM et son vg dans stage.pvs. Utiliser la chaîne vide pour un PV jamais rattaché. stage.vgs contient name, uuid et pe_bytes de chaque VG. Les membres, UUID et segments sont contrôlés par les rapports LVM et le graphe noyau.
- mount est null ou un objet target, type et options pour le seul montage approuvé sous /mnt/ex200-…. swap est un booléen qui décrit son usage effectif, indépendamment de la signature swap. Le contrôleur distingue un simple format swap et son activation. Pour P18 et P19, stage.before associe à chaque ref suivie son SHA-256 et, pour P18, la taille du système de fichiers constatée avant croissance via stat -f -c '%S %b' POINT (produit des deux nombres en octets).

Depuis la racine du dépôt **dans l’invité**, demander le contrôle en lecture seule :

Pour les appels en root, utiliser la [copie revue et protégée](trusted-lab-code.md). Les exemples suivants se lancent depuis sa racine dans l’invité qualifié.

~~~bash
sudo /usr/bin/env -i PATH=/usr/sbin:/usr/bin:/sbin:/bin /usr/bin/python3 -E -s \
    /usr/local/libexec/ex200/course/infrastructure/scripts/lib/storage_probe.py "$inventory" "$lab_id" "$dmi"
# Demander un état sans montage, swap ni dépendance sur un objet à retirer.
sudo /usr/bin/env -i PATH=/usr/sbin:/usr/bin:/sbin:/bin /usr/bin/python3 -E -s \
    /usr/local/libexec/ex200/course/infrastructure/scripts/lib/storage_probe.py "$inventory" "$lab_id" "$dmi" --idle ex200-jetable
~~~

Le bilan confirme l’état mesuré et imprime un JSON privé. Il ne lance aucune modification. Le contrôle --idle refuse une branche qui possède des dépendances ou un PV encore rattaché. À l’inverse, certaines extensions XFS exigent que le FS approuvé soit monté. Vérifier l’état spécifique de l’opération. Le script ne généralise pas le prévol de disque vierge à un PV, VG ou LV déjà en service.

Avant le premier essai, relever les versions de util-linux, lvm2 et udev, et conserver les sorties JSON réelles de lsblk, findmnt, wipefs en lecture seule, pvs, vgs et lvs. Comparer les UUID, LABEL et PARTUUID à l’ensemble des périphériques visibles. Vérifier `sudo lvmdevices --check` et consigner la portée de system.devices. Un PV portant une signature peut être exclu de la découverte par ce fichier. Examiner le seul lien de lab avant de corriger cette divergence, et conserver les rapports avant/après. Ne pas élargir les filtres aux périphériques étrangers.

## Porte de confirmation

Avant de saisir chaque commande irréversible, présenter dans la console la VM, le snapshot et le couple média/port, le lien by-id ou la filiation de l’objet et les conséquences de la commande. Refaire le prévol au plus près de l’opération, puis obtenir la confirmation explicite de l’encadrant pour cette cible et ce geste. Tout changement entre ces étapes renvoie à la première vérification. Pour fstab, conserver une sauvegarde et vérifier les entrées avant le reboot.

Le prévol compare des relevés séquentiels. Il n’acquiert pas de verrou sur le contrôleur, la topologie, LVM ou les espaces de noms. Il contrôle les montages visibles, les swaps, les holders et les descripteurs de bloc visibles dans /proc à l’instant de lecture. Un accès concurrent peut apparaître juste après. Il n’atteste pas seul l’inventaire VirtualBox, l’intégrité du snapshot ni les montages invisibles. Garder une session d’administration dédiée, un seul opérateur, aucun partage de média, et arrêter en cas d’ambiguïté. La découverte des PV RHEL 10 dépend de system.devices, vérifier sa portée sans l’élargir aux disques étrangers. [Gestion LVM sous RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/configuring_and_managing_logical_volumes/configuring_and_managing_logical_volumes)
