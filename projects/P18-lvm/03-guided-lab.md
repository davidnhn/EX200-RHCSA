# Agrandir deux volumes sans perdre leurs données

## P18-G01

Partir du snapshot vierge, distinct de P17, avec les deux VDI de 8 Gio reconnus. Préflight et confirmation pour chaque geste d’écriture suivant le [protocole](../../docs/storage-qualification.md). Sélectionner les deux liens by-id tels que constatés, sous les variables pv_a et pv_b.

1. À partir du seul A, pratiquer pvcreate. Contrôler qu’il est visible et sans VG. Pour apprendre le retrait hors VG, pratiquer pvremove et vérifier l’absence de signature PV dans une phase certifiée --idle, puis réinitialiser ce même A. Dans la séance suivante, créer ex200-p18-guided avec un PE de 4 Mio sur A. Vérifier PV, UUID VG et espace libre. Initialiser B séparément, vérifier son absence d’affectation puis utiliser vgextend pour le rattacher. Vérifier les UUID des deux membres et la capacité en octets.
2. Créer xfs de 512 Mio, ext4 de 768 Mio et un LV de test jetable de 64 Mio. Employer -L ou calculer les extents avec -l. Relever les LV et retirer jetable en le ciblant précisément dans l’état --idle. Le groupe final conserve xfs et ext4.
3. Formater les deux LV retenus après contrôle de leurs identités et état inactif côté montage. Monter les FS aux points /mnt/ex200-p18-xfs et /mnt/ex200-p18-ext4 avec rw,nodev,nosuid. Déposer les témoins correspondants à la séance. Capturer dans l’inventaire leur SHA-256 et la capacité de départ avec stat -f. Garder une copie privée hors des LV.
4. Étendre séparément les volumes et systèmes de fichiers. Vérifier l’espace libre et la correspondance des chemins avec /dev/ex200-p18-guided/{xfs,ext4} avant confirmation.

```bash
# Fixer la capacité finale du LV XFS.
sudo lvextend -L 1024M "$lv_xfs"
# La croissance XFS porte sur le montage déjà contrôlé.
sudo xfs_growfs /mnt/ex200-p18-xfs
# Pour ext4, +768M ajoute une capacité par rapport aux 768 Mio initiaux.
sudo lvextend -L +768M "$lv_ext4"
sudo resize2fs "$lv_ext4"
lvs -o lv_name,lv_size,devices
df -hT /mnt/ex200-p18-xfs /mnt/ex200-p18-ext4
```

5. Relire les données et le SHA-256 après chaque mutation et après le redémarrage de cette VM. Vérifier identité et activation après le boot. Dans P18, remonter ces volumes manuellement pour refaire la mesure. P19 couvre l’automatisation du montage. Garder les relevés des phases de création, de retrait et de réextension dans le rapport local.

### Atelier séparé · retirer un PV vide

Sur un snapshot dédié et qualifié, créer le VG temporaire ex200-p18-retrait avec les deux PV dédiés et aucun LV. Comparer pvs et vgs, puis confirmer que le PV B n’a aucun extent alloué (pvs -o pv_name,pv_uuid,pv_pe_count,pv_pe_alloc_count) et qu’il n’a ni montage ni dépendance. Prévoler l’état PV rattaché complet et le groupe choisi. Avec confirmation de cette cible, appliquer vgreduce ex200-p18-retrait "$pv_b". Observer le même UUID PV maintenant hors VG et le VG réduit à A. Lorsque le groupe d’exercice est effectivement vide, constater cette absence de LV, confirmer son identité puis, si l’exercice le prévoit, le retirer par vgremove ex200-p18-retrait. Comparer les rapports et restaurer le snapshot. Ne jamais utiliser --removemissing ou un retrait global pour cet essai.
