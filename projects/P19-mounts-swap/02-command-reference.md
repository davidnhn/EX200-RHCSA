# Vérifier la déclaration et ses effets

| Action | Commande, options et validation |
| --- | --- |
| Préparer | lsblk -b -o NAME,TYPE,SIZE,FSTYPE,UUID,PARTUUID lit la table bloc. blkid -p désigne une sonde par périphérique. Conserver une copie root et 0600 de /etc/fstab avant de l’éditer avec sudoedit. |
| Vérifier fstab | sudo findmnt --verify --verbose vérifie la lisibilité et cohérence des entrées. findmnt --fstab lit les lignes déclarées. Une erreur de syntaxe, de type ou de source doit être corrigée avant redémarrage. |
| Recharger | sudo systemctl daemon-reload régénère notamment les unités issues du fichier. systemd-escape --path --suffix=mount CHEMIN produit le nom d’unité. systemctl cat, show et status montrent le résultat du générateur. |
| Montage ponctuel | sudo mount POINT lit l’entrée fstab correspondante. sudo mount -a examine les entrées automatiques et peut enclencher plusieurs montages. Préférer les points connus un par un dans l’exercice. sudo umount POINT exige l’arrêt des accès de ce seul point. |
| Swap | sudo mkswap SOURCE prépare la signature sur le volume vérifié et démonté. sudo swapon SOURCE active un espace identifié. swapon --show --bytes --output NAME,TYPE,SIZE,USED,PRIO confronte capacité et activité. free -m montre les agrégats. |
| Retrait ponctuel | sudo swapoff SOURCE vise la zone de lab, après vérification de Used et de la disponibilité RAM. Éviter la désactivation en période de charge. Contrôler que les autres zones restent présentes. |
| Après reboot | findmnt --mountpoint POINT --output SOURCE,TARGET,FSTYPE,OPTIONS et swapon --show sont comparés aux identifiants attendus dans la nouvelle preuve de boot. Lire le témoin via son montage réel. |

**EX200.** Monter par UUID/label, ajouter du stockage et configurer la swap de façon persistante. **Compléments.** Unités générées, stratégie d’arrêt et diagnostic des dépendances. [Systèmes de fichiers RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html-single/managing_file_systems/index)
