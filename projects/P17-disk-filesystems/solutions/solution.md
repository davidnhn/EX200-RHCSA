# Correction P17

Pour autonomous et challenge, prendre les tailles dans le sujet, conserver l’ordre A1 VFAT, A2 ext4, A3 XFS et utiliser B dans une séance de suppression distincte. Préparer chaque changement avec l’inventaire privé, un prévol et la confirmation de la cible. Relever table, tailles, types, alignement, puis suivre séparément les signatures. Pour les formats, appliquer à chaque partition reconnue sa commande mkfs uniquement après état --idle validé. Un label de VFAT doit rester court et compatible. Vérifier les UUID en lecture directe.

```bash
# L'UUID est celui de la partition XFS formatée et constatée sur le disque A.
sudo mount -t xfs -o rw,nodev,nosuid "UUID=$xfs_uuid" /mnt/ex200-p17-xfs
findmnt --mountpoint /mnt/ex200-p17-xfs
# Après écriture et lecture du témoin, fermer les usages avant le démontage.
sudo umount /mnt/ex200-p17-xfs
```

P17-I01. Reconnaître la différence entre table écrite et table noyau. Fermer uniquement les usages de la partition de lab, relancer partprobe et constater la disparition ou les nouvelles tailles. En dernier lieu, effectuer un démarrage identifié et refaire les lectures avant de poursuivre. P17-I02. Comparer le type via blkid, puis le même montage par point exact. Remonter le bon UUID et retrouver le témoin. Une différence de signature ne rend pas un formatage supplémentaire justifié. Après le reboot, comparer les témoins à leur lecture et SHA-256 lorsque cela s’applique.

Pour l’exercice B, appliquer les mêmes étapes de corrélation avant de retirer l’entrée, faire contrôler le résumé p avant w, puis comparer les PARTUUID visibles. Restaurer le snapshot B ou la séance entière selon la chaîne de restauration validée.
