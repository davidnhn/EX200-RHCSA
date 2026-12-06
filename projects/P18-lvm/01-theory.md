# LVM, une allocation entre le disque et le système de fichiers

```mermaid
flowchart TD
    A[VDI A] --> PA[PV A]
    B[VDI B] --> PB[PV B]
    PA --> VG[VG · réserve de Physical Extents]
    PB --> VG
    VG --> L1[LV linéaire · Logical Extents]
    VG --> L2[Autre LV linéaire]
    L1 --> X[XFS]
    L2 --> E[ext4]
    X --> M1[Montage XFS]
    E --> M2[Montage ext4]
```

Un PV porte une étiquette et des métadonnées LVM et participe ou non à un groupe. Le VG réunit les réserves de Physical Extents (PE) de ses PV. Les Logical Extents (LE) d’un LV linéaire correspondent à des PE affectés. Un VG de 4 Mio par extent alloue des multiples de cette taille. Des segments peuvent occuper plusieurs régions ou PV. La carte device-mapper rend le LV visible comme un périphérique bloc. Un nom /dev/NOM_VG/NOM_LV se résout vers le même appareil qu’un lien mapper, tandis que les UUID LVM identifient les objets indépendamment de leurs noms. Les UUID des FS restent une autre couche.

La découverte dépend du pilote, des filtres et du fichier devices de LVM. RHEL 10 utilise normalement /etc/lvm/devices/system.devices. Un PV absent de la liste de découverte peut tout de même porter une signature. Lire les deux sources de vérité et refuser un VG incomplet ou des parents non identifiés. pvcreate initialise, pvremove invalide l’étiquette, vgextend ajoute un PV au groupe. Un PV en usage ne se retire qu’après décision et mise hors service des allocations selon la procédure autorisée. Un LV monté ne doit pas être supprimé. La suppression de l’objet peut rendre irrécupérables les données adressées par lui.

lvextend change l’allocation du périphérique bloc. L’outil du système de fichiers doit ensuite exploiter la capacité nouvelle. XFS grandit en ligne en utilisant son **point de montage** avec xfs_growfs. ext4 s’agrandit avec resize2fs sur le **périphérique** et peut généralement le faire monté pour une croissance en ligne. Vérifier les conditions du format et les versions dans l’invité. lvextend -r demande une coordination avec le système de fichiers. Si l’étape de FS échoue après agrandissement du LV, examiner les deux tailles avant de relancer. Consigner des empreintes SHA-256 hors du volume avant l’extension et comparer après. Une capacité correcte ne prouve pas l’intégrité.

Ce lab pratique la croissance. XFS ne se réduit pas sur place. Une réduction d’ext4 demande normalement un état démonté, des vérifications et un ordre sûr de réduction des couches. Une erreur de taille ou d’ordre peut couper des blocs encore utilisés. [Guide LVM RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/configuring_and_managing_logical_volumes/configuring_and_managing_logical_volumes)
## Registre des dispositifs et capacité

Sur RHEL 10, LVM consulte généralement `system.devices` pour sélectionner les supports qu’il peut utiliser. Si `lsblk` voit un PV que `pvs` omet, relire `lvmdevices` avec l’inventaire de qualification. L’ajout d’un chemin approuvé avec `lvmdevices --adddev` change cette politique, même si les données ne bougent pas. Ne manipuler que les supports désignés. Un VG réserve des extents et le système de fichiers administre encore ses propres blocs. L’agrandissement d’un LV sans extension du FS ne libère donc pas d’espace utilisable dans le montage.

Comparer `pvs -o pv_name,pv_uuid,vg_name`, `vgs -o vg_uuid,pv_count,vg_free`, `lvs -o lv_uuid,lv_size,devices` et la capacité effective du FS. La mesure bénigne `dumpe2fs -h` donne le nombre et la taille des blocs ext4. XFS se vérifie sur son point de montage via `xfs_info`. Après extension, comparer le SHA-256 externe du témoin et garder UUID, capacité et montage au reboot.
