# Vérifier le client NFS

| Besoin | Repères et résultat |
| --- | --- |
| Préparer | Installer nfs-utils pour les commandes client, autofs pour l’automonteur. Sur infra01, exportfs -v lit les exports, cibles et options. exportfs -ra relit la configuration et applique les changements, sous une console identifiée. |
| Monter | sudo mount -t nfs -o vers=4.2,proto=tcp,hard,rw,nodev,nosuid SERVEUR:/EXPORT POINT choisit version, transport, politique de reprise et options de VFS. sudo umount POINT détache la vue cliente après fermeture des usages. |
| Observer | findmnt --mountpoint POINT -o SOURCE,TARGET,FSTYPE,OPTIONS et nfsstat -m montrent la provenance et les attributs négociés. id -u et id -g permettent de comparer les identités des deux invités. |
| Persistant | Ajouter la seule ligne de lab au fstab et utiliser _netdev pour le besoin réseau explicite. sudo findmnt --verify --verbose et sudo systemctl daemon-reload précèdent la preuve au vrai boot. |
| Cartes indirectes | /etc/auto.master ou une entrée *.autofs sous /etc/auto.master.d désigne la racine et un fichier auto.*. Dans ce fichier, une ligne clé, options, source gouverne le sous-montage. |
| Cartes directes | Le point /- en master indique une carte où chaque clé est un chemin absolu et distinct. Éviter un chevauchement avec un montage fstab ou une autre carte. |
| Activer autofs | sudo systemctl enable --now autofs.service active le démon et son lien de boot. Après changement, vérifier automount -m et les journaux puis recharger ou redémarrer le service selon la modification. Relire la table noyau sans parcourir le point. |
| Prouver l’expiration | Observer sans accès au point pendant plusieurs intervalles du timeout. La sortie complète de findmnt --list évite la résolution de chemin du point. Après disparition du montage NFS, lire le témoin et prouver le nouveau montage. |

**EX200.** Montage/démontage client, accès réel et autofs. **Compléments.** Préparation serveur, analyse NFSv3/NFSv4, AUTH_SYS, Kerberos et intégration SELinux.
