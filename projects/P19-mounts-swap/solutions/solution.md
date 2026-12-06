# Correction P19

Appliquer les valeurs du jeu. Rapprocher les parents GPT et LVM du [contrat des médias](../../../docs/storage-qualification.md). A1 reste la source ext4 initiale. Conserver son UUID et son SHA-256. A2 porte le label XFS attendu, et le LV ext4 est adressé par son UUID. Dans guided, utiliser la partition B2 pour swap. Dans les deux autres jeux, utiliser le LV swap documenté. Mettre seulement les quatre entrées du jeu dans fstab et relire le diff avant et après sauvegarde. Restaurer les valeurs exactes de départ avec le snapshot au besoin.

```bash
# Vérifier sans déclencher toutes les entrées ni écraser fstab.
sudo findmnt --verify --verbose
sudo systemctl daemon-reload
findmnt --fstab -o SOURCE,TARGET,FSTYPE,OPTIONS
swapon --show --bytes
```

P19-I01. Croiser la source de l’erreur avec les UUID réellement observés et créer le point de montage réservé s’il est absent. Corriger le seul type ou identifiant en faute. Refaire findmnt --verify avant le reboot. P19-I02. Lire le journal et les unités générées pour identifier noauto, la mauvaise association ou la dépendance manquante. Une activation manuelle de la swap permet de constater que la signature est reconnue. Corriger fstab puis vérifier la reprise depuis un vrai reboot, avec un état mémoire compatible si swapoff est nécessaire pour un test. Contrôler la somme du témoin à chaque étape.
