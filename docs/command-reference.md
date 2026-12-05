# Référence de commandes

Les commandes ci-dessous orientent vers les pages de manuel. Les futurs fichiers `02-command-reference.md` des projets documenteront syntaxe, privilèges, effets, diagnostic, persistance et alternatives pour les commandes appliquées aux scénarios.

| Besoin | Repères | Documentation locale |
| --- | --- | --- |
| Flux, fichiers et recherche | `grep`, `tee`, `find`, `stat`, `readlink` | `man bash`, `man grep`, `info coreutils` |
| Session et transferts | `su`, `ssh`, `scp`, `sftp` | `man su`, `man ssh`, `man ssh_config` |
| Paquets et dépôts | `dnf`, `rpm`, `flatpak` | `man dnf`, `man dnf.conf`, `man flatpak-remote-add` |
| Services et journaux | `systemctl`, `journalctl`, `systemd-analyze` | `man systemctl`, `man journald.conf`, `man systemd.timer` |
| Processus, performance et temps | `ps`, `renice`, `tuned-adm`, `chronyc` | `man ps`, `man tuned-adm`, `man chrony.conf` |
| Partitions, LVM et montages | `lsblk`, `pvs`, `lvs`, `findmnt`, `blkid`, `swapon` | `man lsblk`, `man lvm`, `man fstab`, `man swapon` |
| NFS et autofs | `mount`, `findmnt`, `automount` | `man nfs`, `man exports`, `man auto.master` |
| Réseau et pare-feu | `nmcli`, `ip`, `ss`, `firewall-cmd` | `man nmcli`, `man ip-address`, `man firewalld.zones` |
| Comptes et confinement | `getent`, `chage`, `visudo`, `getenforce`, `semanage`, `restorecon` | `man chage`, `man sudoers`, `man semanage-fcontext`, `man restorecon` |
| Démarrage | `systemctl get-default`, `grubby`, `journalctl --list-boots` | `man systemd.target`, `man grubby` |

Chercher les pages et exemples installés avec `man -k`, `info` et les fichiers de `/usr/share/doc`. Pour retrouver la documentation d’un paquet installé, utiliser `rpm -qd` avec le nom du paquet. Le [référentiel](official-objectives.md) relie ces familles de commandes aux objectifs publics.

Références détaillées du premier parcours. [Infrastructure](../projects/P00-lab-environment/02-command-reference.md) · [Shell et fichiers](../projects/P01-linux-command-line/02-command-reference.md) · [Journaux et expressions](../projects/P02-log-analysis/02-command-reference.md) · [Archives et transferts](../projects/P03-backup-transfers/02-command-reference.md) · [Identités et sudo](../projects/P04-users-groups/02-command-reference.md) · [Permissions et masque](../projects/P05-permissions/02-command-reference.md).
