# Ajouter sans déplacer les données

## P19-G01

Prendre un snapshot qualifié distinct. Au départ A possède une GPT et une partition ext4 de 512 Mio avec un témoin sous /mnt/ex200-p19-base. B est vierge. Contrôler le rôle des VDI et l’espace libre. Calculer le SHA-256 du témoin et garder la preuve en dehors du volume. Sauvegarder fstab dans un fichier privé distinct en root:root et 0600.

Dans l’inventaire final, renseigner `stage.before.fstab_baseline` avec le chemin absolu de la référence initiale root:root 0600. La recette compare les entrées dans le même ordre en écartant uniquement les quatre nouvelles entrées approuvées du jeu. La référence doit donc précéder leur ajout.

1. Préflight et confirmation avant chaque écriture. Ajouter A2 XFS de 512 Mio sans modifier A1. Créer sur B une GPT, B1 de 4096 Mio de type Linux LVM et B2 de 256 Mio de type Linux swap. Pour chaque partition, relire la table et le PARTUUID avant d’écrire une signature.
2. Sur B1, créer le PV, le groupe ex200-p19-guided et un LV de 1024 Mio, puis formater ce LV en ext4. Sur seule B2 vérifiée inactive, créer la signature swap. Contrôler les sources et les UUID. Monter A2 et le LV, puis mesurer leurs capacités. Nommer A2 E19GEXTRA.
3. Ajouter uniquement les quatre lignes du jeu au fstab existant, en substituant les UUID observés. Conserver les lignes antérieures. L’exemple décrit la forme à reporter après vérification.

```fstab
UUID=UUID_BASE /mnt/ex200-p19-base ext4 rw,nodev,nosuid 0 2
LABEL=E19GEXTRA /mnt/ex200-p19-extra xfs rw,nodev,nosuid 0 0
UUID=UUID_VOLUME /mnt/ex200-p19-lv ext4 rw,nodev,nosuid 0 2
UUID=UUID_SWAP none swap sw 0 0
```

4. Vérifier la différence exacte par rapport à la sauvegarde, puis sudo findmnt --verify --verbose et sudo systemctl daemon-reload. S’il faut faire une répétition à chaud, démonter uniquement les trois points identifiés, remonter par point et activer la seule swap attendue. Lire le fichier témoin de A1. Conserver boot ID, état et codes.
5. Avec la console et le snapshot prêts, redémarrer. Avant tout démarrage ou montage manuel des objets du jeu, relever les trois montages, les options, l’état swap et le SHA-256. Si le boot échoue, revenir via la console et restaurer l’état sûr.
