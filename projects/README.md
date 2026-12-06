# Catalogue des projets

P00 installe le socle commun. Les 25 projets pratiques réutilisent ses VM et snapshots. Les prérequis indiquent l’ordre d’acquisition des compétences. L’état système attendu est fourni par le snapshot ou le setup propre à chaque projet.

Chaque dossier est associé à un lot dans la [feuille de route](../ROADMAP.md). Le [registre](../progress/projects.csv) alimente cette vue. La [matrice](../docs/objectives-matrix.md) donne les scénarios associés.

| Projet | Lot | Prérequis directs | Objectifs en responsabilité principale | Périmètre | Statut |
| --- | --- | --- | --- | --- | --- |
| [P00 — Lab Environment Setup](P00-lab-environment/README.md) | 2 | — | — | Installer le socle isolé, créer inventaire et snapshots. | Partiel |
| [P01 — Linux Command Line Mastery](P01-linux-command-line/README.md) | 2 | P00 | D01.01, D01.07, D01.08, D01.09, D01.11 | Manipuler fichiers, liens, éditeur et documentation locale. | Implémenté |
| [P02 — Log Analysis and Text Processing](P02-log-analysis/README.md) | 2 | P01 | D01.02, D01.03 | Analyser des journaux fictifs et produire des rapports. | Implémenté |
| [P03 — Backup, Archives and Remote Transfers](P03-backup-transfers/README.md) | 2 | P01 | D01.04, D01.06, D04.10 | Archiver, restaurer et transférer vers une machine du lab. | Partiel |
| [P04 — Enterprise Identity Management](P04-users-groups/README.md) | 2 | P01 | D01.05, D09.01, D09.02, D09.03, D09.04 | Administrer utilisateurs locaux, groupes, vieillissement et sudo. | Partiel |
| [P05 — Secure Collaborative File Server](P05-permissions/README.md) | 2 | P04 | D01.10, D06.05, D10.02 | Créer et diagnostiquer des répertoires collaboratifs. | Partiel |
| [P06 — RPM Package Administration](P06-rpm-package-administration/README.md) | 3 | P01 | D02.02 | Administrer les transactions de paquets et leur inventaire. | Partiel |
| [P07 — Enterprise RPM Repository](P07-rpm-repository/README.md) | 3 | P06 | D02.01, D07.05 | Configurer des dépôts signés et prouver l’origine des transactions. | Partiel |
| [P08 — Flatpak Application Management](P08-flatpak/README.md) | 3 | P06 | D02.03, D02.04 | Gérer remotes, applications et runtimes en contexte isolé. | Partiel |
| [P09 — Bash Scripting Fundamentals](P09-bash-scripting/README.md) | 3 | P01 P02 | D03.01, D03.02, D03.03 | Écrire et corriger des scripts traitant des entrées variées. | Implémenté |
| [P10 — System Administration Toolkit](P10-admin-toolkit/README.md) | 3 | P03 P04 P09 | D03.04 | Assembler des outils de contrôle et d’inventaire. | Implémenté |
| [P11 — Process and Performance Management](P11-process-performance/README.md) | 4 | P01 | D04.04, D04.05, D04.06 | Piloter charges, priorités et profils TuneD. | Partiel |
| [P12 — Systemd Service Administration](P12-systemd-services/README.md) | 4 | P03 P06 | D04.09, D07.02 | Administrer unités et services joignables depuis un pair. | Partiel |
| [P13 — Linux Logging and Diagnostics](P13-system-logging/README.md) | 4 | P02 P12 | D04.07, D04.08 | Interpréter et préserver les journaux de plusieurs boots. | Partiel |
| [P14 — Boot and System Recovery](P14-boot-recovery/README.md) | 4 | P12 P13 | D04.01, D04.02, D04.03, D07.03, D07.06 | Travailler cibles, GRUB et récupération à la console. | Partiel |
| [P15 — Scheduled Maintenance](P15-scheduled-maintenance/README.md) | 4 | P09 P12 | D07.01 | Administrer at, cron et calendriers systemd. | Partiel |
| [P16 — Internal Time Synchronization](P16-time-synchronization/README.md) | 4 | P12 | D07.04 | Synchroniser un client auprès d’une horloge isolée. | Partiel |
| [P17 — Disk Partitioning and Filesystems](P17-disk-filesystems/README.md) | 5 | P01 | D05.01, D06.01 | Gérer partitions GPT, ext4, VFAT et XFS. | Partiel |
| [P18 — Logical Volume Management](P18-lvm/README.md) | 5 | P17 | D05.02, D05.03, D05.04, D06.04 | Construire et agrandir la topologie PV, VG et LV. | Partiel |
| [P19 — Persistent Mounts and Swap](P19-mounts-swap/README.md) | 5 | P14 P18 | D05.05, D05.06 | Garantir montages et swap après redémarrage. | Partiel |
| [P20 — Enterprise NFS and Autofs](P20-nfs-autofs/README.md) | 5 | P12 P19 | D06.02, D06.03 | Consommer des exports NFS et monter à la demande. | Partiel |
| [P21 — Enterprise Network Configuration](P21-network-configuration/README.md) | 6 | P03 P12 | D08.01, D08.02, D08.03 | Établir profils double pile, DNS et services persistants. | Partiel |
| [P22 — SSH and Firewall Administration](P22-ssh-firewall/README.md) | 6 | P04 P21 | D08.04, D10.01, D10.03 | Administrer authentification par clé et filtrage ciblé. | Partiel |
| [P23 — SELinux Fundamentals](P23-selinux-fundamentals/README.md) | 6 | P05 P12 | D10.04, D10.05, D10.06 | Observer les modes, contextes et refus SELinux. | Partiel |
| [P24 — Secure Web Server with SELinux](P24-selinux-web-server/README.md) | 6 | P22 P23 | D10.07, D10.08 | Déployer un service HTTP confiné sur un port dédié. | Partiel |
| [P25 — Enterprise Linux Incident Response](P25-incident-response/README.md) | 6 | P07 P08 P10 P11 P15 P16 P20 P24 | — | Diagnostiquer des incidents d’exploitation sur les dix domaines. | Partiel |

Les dossiers suivent le modèle `projects/<id>-<directory>/` du registre.
