# Partitionner et observer

| Repère | Syntaxe et résultat |
| --- | --- |
| Inventaire | lsblk -b -o NAME,TYPE,SIZE,MAJ:MIN,PKNAME,PARTUUID,PARTTYPE,PTTYPE liste en octets la topologie noyau, les liens d’ascendance et les deux GUID. udevadm info --query=property --name=LIEN explique le lien by-id et ID_PATH. |
| Signatures | sudo blkid -p CHEMIN sonde directement le format (UUID, LABEL, TYPE). sudo wipefs --no-act --output TYPE,UUID CHEMIN affiche les signatures sans écriture. Si des outils divergent, arrêter et revoir l’état. |
| Édition GPT | sudo fdisk LIEN ouvre l’éditeur interactif. p imprime, g prépare une table GPT, n crée une entrée, t change son type, d la retire, q abandonne et w écrit. Le résumé g/n/t/d avant w ne prouve aucun changement disque. Choisir la seule entrée confirmée. |
| Éditeur alternatif | sudo parted LIEN unit MiB print free affiche valeurs et espaces en Mio. align-check optimal N vérifie l’alignement recommandé. mklabel gpt et mkpart modifient la table sans étape finale de type w. Préparer l’état et confirmer avant chaque écriture. |
| Relecture | sudo partprobe LIEN demande au noyau de relire la table. Vérifier ensuite lsblk et udevadm settle si nécessaire. Si le noyau signale un périphérique utilisé, identifier sa dépendance. |
| Créer les formats | sudo mkfs.vfat -n LABEL PARTITION, sudo mkfs.ext4 -L LABEL PARTITION, sudo mkfs.xfs -L LABEL PARTITION écrivent un nouveau FS. Vérifier les signatures, l’identité et le démontage, puis confirmer l’écriture qui remplace le contenu. |
| Montage | sudo mount -t TYPE -o rw,nodev,nosuid SOURCE POINT choisit format, source et options. nodev et nosuid neutralisent l’interprétation des nœuds de périphérique et des bits set-ID sur l’exercice. sudo umount POINT détache le FS après fermeture des usages. |
| Contrôle | findmnt --mountpoint POINT --output SOURCE,TARGET,FSTYPE,OPTIONS inspecte ce seul montage. df -hT POINT affiche l’espace utile et le type. L’identité de la source se confirme indépendamment par UUID, PARTUUID et major:minor. |

**EX200.** Créer, supprimer, consulter des partitions GPT et utiliser les trois formats. **Compléments.** Comparer les signatures redondantes de GPT, les tailles de secteur et les mécanismes de permissions VFAT. [Manuel RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/managing_file_systems/index)
