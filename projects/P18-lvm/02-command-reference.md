# Interroger, allouer et étendre

| Besoin | Repères et effets |
| --- | --- |
| Découverte | pvs -o pv_name,pv_uuid,vg_name,vg_uuid,pv_size et pvdisplay CHEMIN donnent l’identité PV. vgs -o vg_name,vg_uuid,pv_count,vg_extent_size,vg_free et vgdisplay NOM lisent les groupes. lvs -a -o lv_name,lv_uuid,lv_size,segtype,devices et lvdisplay LV éclairent les segments. Pour un parseur, utiliser --reportformat json --units b --nosuffix. |
| PV | sudo pvcreate LIEN écrit l’étiquette sur le seul support qualifié. sudo pvremove LIEN retire l’étiquette d’un PV vide confirmé, hors VG et à l’état --idle. Garder les UUID et signatures avant et après. |
| VG | sudo vgcreate -s 4M GROUPE PV associe le disque au groupe, avec des extents de 4 Mio. vgextend GROUPE SECOND_PV ajoute un PV. Contrôler les UUID et la capacité libre. vgremove sur un groupe rend ses LV inaccessibles si encore présents. Valider le plan et le réserver à un groupe de lab vidé. |
| Retrait d’un PV vide | sudo vgreduce GROUPE PV retire du groupe le seul PV désigné si ses extents sont libres. Vérifier UUID, compte d’extents alloués, topologie et témoins avant puis après. Cette action laisse normalement l’étiquette PV à traiter comme un état distinct. |
| LV | sudo lvcreate -L 512M -n data GROUPE réserve une capacité absolue. -l 128 indique 128 extents (512 Mio à 4 Mio). lvremove GROUPE/OBJET détruit le LV choisi après preuve d’identité, absence de montage, swap et dépendance. |
| Étendre | lvextend -L 1G LV fixe la taille finale. lvextend -L +512M LV ajoute 512 Mio. lvextend -l +128 LV ajoute 128 extents. -l +100%FREE affecte tout l’espace libre du VG. Garder de quoi finir les autres volumes. Sans signe +, le pourcentage exprime une taille selon sa base, pas un incrément. |
| Croître XFS | sudo xfs_growfs POINT étend le FS XFS monté sur l’espace disponible après croissance du LV. Comparer df et stat -f avant et après, puis relire le témoin. |
| Croître ext4 | sudo resize2fs LV lit sa capacité actuelle lorsqu’aucune taille n’est donnée. Vérifier le support de la croissance en ligne et les deux tailles réelles. |
| Croissance coordonnée | sudo lvextend -r -L +512M LV demande l’extension du LV et du FS. Examiner le résultat de chaque couche si une opération échoue. |

**EX200.** PV, VG, LV, croissance du FS et contrôle de l’intégrité. **Compléments.** Segments, devicesfile et analyse des limites de réduction. [Croissance XFS et ext4](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/managing_file_systems/index)
