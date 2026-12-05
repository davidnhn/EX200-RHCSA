# Référence de recette

| Commande | Syntaxe, effet et contrôle |
| --- | --- |
| `VBoxManage list vms` | Lit les noms et UUID enregistrés par le compte courant. `list dvds` interroge le catalogue de médias. Une liste vide sous un autre compte ne décrit pas le profil utilisateur. Voir `VBoxManage --help`. |
| `VBoxManage showvminfo <vm> --machinereadable` | Récupère des champs structurés d’une VM nommée ou par UUID, notamment l’état, le média et les NIC. Aucun changement. Vérifier `VMState`, SATA et `nic1`. |
| `Get-FileHash -Algorithm SHA256 <ISO>` | Calcule l’empreinte sur le fichier local. Comparer à l’empreinte de la version et de l’architecture téléchargées depuis Red Hat. |
| `systemd-detect-virt --vm` | Limite la détection aux VM. Attend `oracle` sur VirtualBox. Voir `man systemd-detect-virt`. |
| `lsblk -o NAME,PATH,SIZE,TYPE,MOUNTPOINTS,SERIAL` | Sélectionne colonnes et métadonnées des périphériques. Lire la hiérarchie. Les signatures floues exigent `wipefs --no-act` sur le disque explicitement identifié. Voir `man lsblk` et `man wipefs`. |
| `udevadm info --query=property --name=<by-id>` | Lit les propriétés udev du nœud résolu. Conserver `ID_PATH` et l’identité série pour corréler le port. Voir `man udevadm`. |
| `nmcli connection show --active` | Liste les profils activés, puis `ip -4 route` et `ip -6 route` montrent les routes courantes de chaque famille. Modifier les profils depuis la console, selon le [guidé](03-guided-lab.md). Voir `man nmcli`. |
| `getenforce` | Lit l’état effectif SELinux. Après reboot, attendre `Enforcing`. Voir `man getenforce`. |
| `VBoxManage snapshot <vm> take <nom>` | Crée une sauvegarde de la configuration et de la chaîne de disques. Pour le parcours, VM arrêtée et emplacement libre. Relever `snapshot <vm> list`. |
