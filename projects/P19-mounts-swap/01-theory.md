# Stockage qui revient après le démarrage

```mermaid
flowchart TD
    F[/etc/fstab] --> G[systemd-fstab-generator]
    G --> M[unités .mount]
    G --> W[unités .swap]
    B[udev · UUID, LABEL et PARTUUID] --> M
    B --> W
    M --> V[VFS · montage actif]
    W --> K[Noyau · swap active]
```

Le VFS associe un système de fichiers à un point de montage. Un sudo mount explicite agit sur le boot courant. fstab décrit une intention durable que systemd-fstab-generator traduit en unités .mount et .swap au démarrage ou au rechargement du gestionnaire. Vérifier la source trouvée, les dépendances, le type et les options effectives. La source UUID est celle du superbloc, LABEL est un nom de FS qui doit être unique, PARTUUID vient de la table GPT. Le même périphérique peut porter plusieurs identités complémentaires.

| Champ fstab | Rôle |
| --- | --- |
| 1 · fs_spec | Périphérique, UUID, LABEL, PARTUUID ou source réseau. |
| 2 · fs_file | Point de montage. Le type swap utilise none dans ce lab. |
| 3 · fs_vfstype | Type de FS, par exemple ext4, xfs, nfs ou swap. |
| 4 · fs_mntops | Options séparées par virgules. defaults correspond aux choix usuels, noauto écarte l’activation automatique, nodev et nosuid limitent l’interprétation du contenu, _netdev identifie un besoin réseau. |
| 5 · fs_freq | Fréquence historique de dump. 0 désactive ce repère. |
| 6 · fs_passno | Ordre de vérification généralement 1 pour la racine ext4, 2 pour les autres FS concernés et 0 pour les entrées à ne pas vérifier ainsi, dont XFS et swap. |

La mémoire virtuelle permet d’adresser plus que les pages actuellement en RAM. La swap fournit un espace de stockage paginé. mkswap écrit une signature et un UUID sur la source. swapon inscrit la zone au noyau. swapoff doit déplacer ou relire les pages, avec un coût RAM et E/S. free synthétise l’espace RAM et swap. Un espace préparé mais inactif ne contribue pas au mécanisme.

Pour ajouter de la capacité en préservant les données, réserver les nouveaux extents et partitions dans l’espace libre attesté. Enregistrer l’état et le témoin du volume existant, créer la nouvelle zone et vérifier le témoin existant après chaque phase. Les entrées fstab du système restent intactes. Prévoir la console et le snapshot, tester à chaud la configuration et confirmer les unités au boot suivant. Un mount -a réussi peut profiter de montages déjà actifs et n’exerce pas à lui seul l’ordre de démarrage réel.
