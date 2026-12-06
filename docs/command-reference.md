# Référence de commandes

Les commandes ci-dessous orientent vers les pages de manuel. Les fichiers `02-command-reference.md` des projets documentent la syntaxe, les privilèges, les effets, le diagnostic et la persistance dans les scénarios livrés.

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

Références détaillées pour les paquets et l’automatisation. [RPM et transactions DNF](../projects/P06-rpm-package-administration/02-command-reference.md) · [Dépôts et clés RPM](../projects/P07-rpm-repository/02-command-reference.md) · [Flatpak et OSTree](../projects/P08-flatpak/02-command-reference.md) · [Bash et codes retour](../projects/P09-bash-scripting/02-command-reference.md) · [Formats et audit système](../projects/P10-admin-toolkit/02-command-reference.md).

Les références P06 à P08 donnent les commandes à confronter aux versions installées sur la VM RHEL 10, avec leurs pages de manuel et les sondes de disponibilité. Les résultats effectivement observés figurent dans le [rapport du lot 3](../reports/lot-03.md).

Références détaillées pour les opérations et la reprise. [Processus et TuneD](../projects/P11-process-performance/02-command-reference.md) · [Services](../projects/P12-systemd-services/02-command-reference.md) · [Journaux](../projects/P13-system-logging/02-command-reference.md) · [GRUB et secours](../projects/P14-boot-recovery/02-command-reference.md) · [Planification](../projects/P15-scheduled-maintenance/02-command-reference.md) · [Chrony](../projects/P16-time-synchronization/02-command-reference.md).

Références détaillées pour le stockage et le montage. [GPT et systèmes de fichiers](../projects/P17-disk-filesystems/02-command-reference.md) · [LVM](../projects/P18-lvm/02-command-reference.md) · [fstab et swap](../projects/P19-mounts-swap/02-command-reference.md) · [NFS et autofs](../projects/P20-nfs-autofs/02-command-reference.md). Pour une mutation bloc, utiliser d’abord le [prévol de qualification](storage-qualification.md).

Références détaillées du réseau et de la sécurité. [Double pile et DNS](../projects/P21-network-configuration/02-command-reference.md) · [SSH et firewalld](../projects/P22-ssh-firewall/02-command-reference.md) · [SELinux](../projects/P23-selinux-fundamentals/02-command-reference.md) · [Apache et politiques de ports](../projects/P24-selinux-web-server/02-command-reference.md) · [Diagnostic transversal](../projects/P25-incident-response/02-command-reference.md).
