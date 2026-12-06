# Du disque au fichier

```mermaid
flowchart LR
    A[VDI VirtualBox] --> B[Disque bloc]
    B --> C[Table GPT]
    C --> D[Partition VFAT]
    C --> E[Partition ext4]
    C --> F[Partition XFS]
    D --> G[Montage VFS]
    E --> G
    F --> G
    G --> H[Répertoire et fichiers]
```

Un périphérique bloc représente un espace adressable en secteurs. Le secteur logique est l’unité de positionnement présentée au noyau. Le secteur physique est l’unité effective minimale d’accès du média. Une frontière non alignée peut provoquer des lectures-modifications-écritures supplémentaires. Une origine sur un multiple de 1 Mio convient aux tailles courantes du lab. Vérifier l’alignement réel et les frontières dans l’éditeur et la vue du noyau, surtout lorsque lsblk montre START en secteurs.

Le MBR historique conserve la table dans le premier secteur et possède des limites de taille et de nombre d’entrées. GPT possède un en-tête et une table principaux, une copie de secours et un MBR protecteur. Chaque partition a un GUID de **type** et un GUID d’**identité** (PARTUUID). Un changement de type dans GPT n’écrit pas un nouveau système de fichiers. Le nom, le type et l’identité se consultent séparément.

Un formatage écrit la structure du format choisi. Il peut détruire la capacité de relire les données existantes. La suppression d’une entrée GPT rend la partition invisible dans la table sans effacer forcément les octets. L’effacement des signatures fait disparaître les marqueurs utilisés par les sondes et constitue une autre écriture destructive. wipefs --no-act en mode d’inventaire permet de voir ces marqueurs. Un superbloc décrit la structure d’un système de fichiers et porte notamment son UUID et son label. Le PARTUUID identifie le conteneur GPT, tandis que l’UUID du système de fichiers change normalement au reformatage. Les labels sont utiles pour l’exploitation, à condition d’être uniques et compatibles avec le format.

VFAT est adapté à un échange simple et ne possède pas les métadonnées Unix ni la journalisation d’ext4/XFS. uid, gid, fmask et dmask définissent ses permissions vues au montage. ext4 journalise et gère permissions, propriétaires et attributs Linux. XFS journalise également et convient aux grandes capacités et à l’extension en ligne. Monter un système de fichiers raccorde sa racine à un point de montage. Les fichiers déjà présents sous le point de montage sont alors masqués jusqu’au démontage. findmnt atteste la source montée. df mesure la capacité du FS, distincte de celle du périphérique bloc. [Stockage RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_storage_devices/disk-partitions)
