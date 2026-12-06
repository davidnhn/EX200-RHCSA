# Préparer trois partitions et un témoin

## P17-G01

Réserver server01, les deux médias de 8 Gio et le snapshot de l’état vierge. Appliquer la [qualification de stockage](../../docs/storage-qualification.md). Désigner le lien by-id du disque A depuis l’inventaire. B sert au test de création d’une table et de suppression d’une partition temporaire. Garder les sorties initiales et la confirmation de chaque geste irréversible.

1. Lire avec sudo fdisk -l LIEN le disque A. Dans fdisk interactif, préparer GPT puis trois entrées alignées de 256, 512 et 768 Mio, dans cet ordre. Employer le type Microsoft basic data pour la première et Linux filesystem pour les deux autres. Une valeur de fin +256M exprime une taille relative au secteur de départ dans fdisk. Contrôler p, confirmer en console et écrire avec w. Quitter avec q si une seule identité ou frontière diverge.
2. Relire la table et les nœuds noyau. Relever les PARTUUID et les chemins stables de chaque partition. Les liens by-id des partitions se découvertent, ils ne sont pas déduits d’un /dev/sdX. Enregistrer l’état approuvé, puis exiger --idle pour chaque partition avant formatage. Former VFAT, ext4 et XFS respectivement avec les commandes de [référence](02-command-reference.md). Relire les signatures immédiatement.
3. Créer sur la VM les points /mnt/ex200-p17-vfat, /mnt/ex200-p17-ext4 et /mnt/ex200-p17-xfs. Monter chaque format et confirmer sa provenance. Conserver un témoin par montage, l’écrire sous l’identité appropriée et le relire avant le démontage. Sur VFAT, ajouter uid et gid du compte apprenant si nécessaire, sans changer les options communes du test. Vérifier le point par nom, source et type.

```bash
# UUID réel relevé dans l'inventaire de cette phase.
sudo mount -t ext4 -o rw,nodev,nosuid "UUID=$ext4_uuid" /mnt/ex200-p17-ext4
findmnt --mountpoint /mnt/ex200-p17-ext4 --output SOURCE,FSTYPE,OPTIONS
df -hT /mnt/ex200-p17-ext4
```

4. Sur B, documenter d’abord le disque vierge et le plan temporaire. Créer une entrée GPT de 128 Mio sans FS, relire son PARTUUID, puis la retirer après le contrôle --idle. Vérifier qu’aucun enfant n’est présent. Garder cette observation intermédiaire de suppression. Restaurer l’état de B par le snapshot prévu pour ce média ou l’état initial du jeu avant le verdict qui exige B vierge. Si seul un snapshot de VM entière est disponible, traiter l’exercice de suppression dans une séance distincte, puis reprendre la séance A.
5. Avec les trois formats montés, lancer la validation. Démonter après fermeture des usages, ajuster la déclaration d’état au mode démonté et rejouer le validateur. Après reboot, vérifier GPT et UUID stables avant de remonter manuellement et de relire les témoins. Le montage automatique est traité dans P19.
