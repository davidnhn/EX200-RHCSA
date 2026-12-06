# Partage à la demande et partage permanent

## P20-G01

Sur infra01 et server01 qualifiées, garder le réseau 10.200.10.0/24 et SELinux enforcing. Consoles et snapshots disponibles. Préparer côté infra01 les deux exports guided du [modèle](configs/nfs.exports.example). Autoriser uniquement 10.200.10.11 aux exports. Ouvrir NFS dans la seule zone de l’interface interne, puis constater exportfs -v. Sur le serveur et le client, attribuer UID 45120 et groupe 45120 au compte de lab ex200-nfs-writer. Créer aussi sur le client ex200-nfs-denied d’UID 45121, sans appartenance au groupe 45120. Vérifier l’absence de conflit avec des comptes existants. Sous chaque export, mettre witness.txt lisible, contenu EX200 guided shared ou EX200 guided direct selon la source. Créer sous shared un dossier probe de mode 0770 avec propriétaire et groupe autorisant seulement le compte d’écriture. Garder les contextes attendus sous la politique SELinux.

```bash
# Après vérification des deux IP et du point local dédié.
sudo mount -t nfs -o vers=4.2,proto=tcp,hard,rw,nodev,nosuid \
    10.200.10.10:/srv/ex200-nfs/guided/shared /mnt/ex200-p20-static
findmnt --mountpoint /mnt/ex200-p20-static
nfsstat -m
# Ce mode de validation demande explicitement des écritures temporaires.
sudo bash scripts/validate.sh "$lab_id" "$dmi" guided manual --io
# Fermer les accès, puis montrer que le démontage est effectif.
sudo umount /mnt/ex200-p20-static
```

Ajouter la ligne durable pour /mnt/ex200-p20-static au fstab existant avec les mêmes options et _netdev. Préparer les deux cartes autofs selon les [exemples](configs/README.md). La racine indirecte /mnt/ex200-p20-auto porte la clé guided. Le chemin direct est /mnt/ex200-p20-direct. Charger la configuration autofs et vérifier son inventaire. Ne pas utiliser ces chemins comme répertoire courant.

Obtenir une sortie de table avant l’accès, puis lancer la recette autofs avec un marqueur hexadécimal de 16 caractères. Garder la ligne complète P20_autofs de cette sortie. Quitter les points, attendre plus que le timeout et relever la table sans résoudre ces chemins. Appeler expiry avec le même marqueur et la ligne complète citée. Le contrôle exige les mêmes identités et le même boot, dans une fenêtre de 45 à 900 secondes, puis constate l’absence et déclenche à nouveau. Après reboot, vérifier la partie persistent avant tout mount manuel, puis utiliser un nouveau marqueur pour le premier accès autofs. Maintenir root_squash et rejouer le test des identités en séance dédiée. Avant d’accéder aux chemins, confronter automount -m, les journaux du dernier rechargement et les fichiers maîtres. Les doublons et cartes concurrentes doivent être corrigés avant le verdict.
