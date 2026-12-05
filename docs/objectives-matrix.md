# Matrice de couverture EX200 RHEL 10

Cette vue est générée depuis [le registre des objectifs](../progress/objectives.csv). Les identifiants suivent l’ordre des puces publiques dans chaque domaine. Les deux tableaux de chaque domaine partagent le même identifiant.

**62 objectifs cartographiés, 44 prévus, 10 partiels, 8 implémentés, 0 vérifiés sur RHEL 10.** Les scénarios et preuves ci-dessous décrivent les cibles de travail. Lire les statuts et leurs critères dans le [protocole de validation](vm-validation.md).

Le premier projet de chaque ligne porte les exercices indiqués. Les autres projets approfondissent ou réemploient la compétence. P00 prépare le socle. P25 combinera des objectifs des dix domaines et publiera ses correspondances par incident. Voir le [catalogue](../projects/README.md) et les [examens blancs](../mock-exams/README.md).

## D01 — Outils essentiels

Les 11 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D01.01 | Accéder à un shell et saisir des commandes valides | Expansions, guillemets, résolution via PATH | `bash`, `type`, `printf` | $PATH, ~/.bashrc |
| D01.02 | Rediriger les entrées et sorties | Descripteurs 0/1/2, pipes et ordre des redirections | `tee`, `Bash : >`, `>>`, `<`, `2>`, `2>&1` | Journaux de la fixture et rapports de sortie |
| D01.03 | Analyser du texte avec grep et des expressions régulières | Expressions de base et étendues, ancres, regex et glob | `grep`, `grep -E`, `sort`, `uniq` | Journaux de la fixture |
| D01.04 | Ouvrir une session distante via SSH | Client/serveur, clés hôte et identité distante | `ssh`, `ssh-keygen` | ~/.ssh/known_hosts, /etc/ssh/sshd_config |
| D01.05 | Se connecter et changer d’utilisateur en cible multi-utilisateur | Session de connexion, UID/GID et environnement | `login`, `su`, `sudo`, `id`, `systemctl` | /etc/passwd, /etc/sudoers.d/, multi-user.target |
| D01.06 | Archiver, compresser et restaurer avec tar, gzip et bzip2 | Archive, flux compressés, chemins de restauration | `tar`, `gzip`, `gunzip`, `bzip2`, `bunzip2` | Fichiers .tar.gz et .tar.bz2 de la fixture |
| D01.07 | Créer et éditer des fichiers texte | Tampon d’édition, fins de ligne et enregistrement | `vi`, `vim`, `nano` | Fichiers texte du scénario |
| D01.08 | Créer, supprimer, copier et déplacer fichiers et répertoires | Arborescence, métadonnées et effets selon la cible | `mkdir`, `touch`, `cp`, `mv`, `rm`, `find` | Arbre de fichiers de la fixture |
| D01.09 | Créer des liens physiques et symboliques | Inodes, compte de liens, liens relatifs et pendants | `ln`, `ls`, `stat`, `readlink` | Entrées de répertoire de la fixture |
| D01.10 | Lire et modifier les permissions standard ugo/rwx | Bits octaux et symboliques, traversée des répertoires | `ls`, `stat`, `chmod`, `chown`, `chgrp` | Modes et propriétaires de la fixture |
| D01.11 | Trouver et utiliser man, info et /usr/share/doc | Sections man, index local et documentation des paquets | `man`, `apropos`, `info`, `rpm -qd` | Manuels, pages info et /usr/share/doc/ |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D01.01 | P01 P09 · EX01 EX05 EX07 | Observer la résolution des commandes et les arguments contenant des espaces | Produire un inventaire de chemins complexes | Un motif se développe trop tôt | Inventaire attendu, arguments conservés et code retour | Comparer les fichiers rendus après réouverture de session | Implémenté |
| D01.02 | P02 P09 · EX01 EX06 EX08 | Séparer les flux d’une recherche et les recombiner | Extraire un rapport avec un journal d’erreurs distinct | Les erreurs atteignent le mauvais destinataire | Comparer contenu et nombre de lignes des deux flux | Sorties de fichier conservées si demandées | Implémenté |
| D01.03 | P02 P13 · EX01 EX06 EX07 | Filtrer des messages selon deux niveaux | Isoler les entrées d’une fenêtre dans un corpus inédit | Le motif accepte des niveaux voisins | Jeux positif et négatif, sortie normalisée | Consulter le rapport conservé si demandé | Implémenté |
| D01.04 | P03 P22 · EX01 EX05 EX08 | Valider l’empreinte et ouvrir une session inter-VM | Exécuter une tâche sur le bon hôte et la bonne identité | L’alias ne désigne plus le bon hôte | Connexion depuis le pair, hôte et utilisateur attestés | Rejouer depuis le pair si l’accès est permanent | Partiel |
| D01.05 | P04 P14 · EX01 EX06 EX07 | Comparer deux sessions et leurs répertoires personnels | Intégrer un opérateur et prouver le changement d’identité | Le contexte de session hérite du mauvais environnement | Démonstration en cible multi-utilisateur, identité et environnement attendus | Rejouer la connexion si le compte doit persister | Partiel |
| D01.06 | P03 P10 · EX01 EX05 EX08 | Créer puis extraire les deux formats | Livrer une sauvegarde et restaurer un sous-ensemble | Une archive mal nommée masque son format | Lister et tester l’intégrité, comparer les fichiers restaurés | Relire les archives si la livraison est permanente | Implémenté |
| D01.07 | P01 P12 · EX01 EX06 EX08 | Modifier et relire un fichier avec un éditeur | Appliquer des corrections dans un document local | Le fichier a été écrit ailleurs ou avec de mauvaises fins de ligne | Comparer chemin, encodage et contenu prescrits | Relire le fichier livré | Implémenté |
| D01.08 | P01 P03 · EX01 EX05 EX07 | Réorganiser une arborescence et vérifier les attributs | Migrer un jeu de fichiers et nettoyer l’ancienne zone | La destination existe déjà et change le résultat | Vérifier chemins, contenus, métadonnées et absences attendues | Contrôler l’arborescence livrée | Implémenté |
| D01.09 | P01 P05 · EX01 EX06 EX08 | Comparer inode et résolution des deux formes | Reproduire des alias dans une arborescence déplacée | Un lien relatif ne se résout plus | Comparer couple périphérique/inode et cible résolue | Relire les liens de l’arborescence livrée | Implémenté |
| D01.10 | P05 P01 · EX01 EX05 EX07 | Construire une matrice de droits pour trois identités | Appliquer des droits distincts à un arbre collaboratif | Le droit de traversée manque sur un parent | Stat et tests de lecture, écriture et traversée sous les identités cibles | Répéter les accès si droits permanents | Partiel |
| D01.11 | P01 P06 P14 · EX01 EX06 EX08 | Recouper une option dans les trois sources locales | Justifier une commande via la documentation installée | L’index apropos ou une page manque | Vérifier références et effet de la commande, observation pour la recherche | Sans objet pour la recherche documentaire | Implémenté |

## D02 — Gestion des logiciels

Les 4 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D02.01 | Configurer l’accès à des dépôts RPM | Identifiant, baseurl, métadonnées, signatures de paquets | `dnf repolist`, `dnf makecache`, `rpmkeys` | /etc/yum.repos.d/*.repo, /etc/pki/rpm-gpg/ |
| D02.02 | Installer et retirer des paquets RPM | Dépendances, transactions, base RPM | `dnf install`, `dnf remove`, `rpm -q` | Base RPM, historique DNF |
| D02.03 | Configurer l’accès à des dépôts Flatpak | Remote OSTree, signatures et portées utilisateur/système | `flatpak remote-add`, `flatpak remotes`, `flatpak remote-ls` | $XDG_DATA_HOME/flatpak/repo/config (par défaut ~/.local/share/flatpak/repo/config), /var/lib/flatpak/repo/config |
| D02.04 | Installer et désinstaller des applications Flatpak | ID, branche, architecture, origine, runtime et sandbox | `flatpak install`, `flatpak uninstall`, `flatpak list`, `flatpak info`, `flatpak run` | /var/lib/flatpak/, $XDG_DATA_HOME/flatpak/ (par défaut ~/.local/share/flatpak/) |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D02.01 | P07 P06 · EX02 EX05 EX07 | Déclarer un dépôt de lab et vérifier sa provenance | Rétablir l’accès à deux canaux indépendants | URL invalide ou clé incompatible | Vérifier source active, métadonnées et vérification de signature | Rejouer la découverte du dépôt après reboot | Prévu |
| D02.02 | P06 P07 · EX02 EX06 EX08 | Installer puis retirer un paquet de test | Mettre l’inventaire en conformité avec deux états imposés | Une dépendance rend le retrait inapproprié | Interroger NEVRA, présence et absence et lancer l’outil installé | Repérer la même version et les absences après reboot | Prévu |
| D02.03 | P08 · EX02 EX05 EX07 | Configurer et interroger un remote local dans les deux portées | Rétablir la connexion au catalogue dans la portée imposée | URL, signature ou portée incorrecte | Contrôler le remote, ses références, la clé attendue et le compte cible | Interroger de nouveau le remote hors ligne | Prévu |
| D02.04 | P08 · EX02 EX06 EX08 | Installer et exécuter une application fictive avec son runtime | Livrer un inventaire précis en supprimant une application demandée | Runtime absent ou application installée dans la mauvaise portée | Vérifier application, origine, runtime, portée et lancement depuis le compte cible | Rejouer liste et lancement hors ligne | Prévu |

## D03 — Scripts shell simples

Les 4 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D03.01 | Exécuter du code selon une condition | Valeurs de retour, tests de chaîne et comparaison numérique | `if`, `elif`, `test`, `[[ … ]]` | Script et jeux d’entrées du scénario |
| D03.02 | Traiter une entrée de fichier ou de ligne de commande par boucle | Itération, IFS, lecture brute et dernière ligne | `for`, `while`, `read -r` | Fichier d’entrée et arguments |
| D03.03 | Traiter les paramètres d’un script | Paramètres positionnels, quotage et validation d’arité | `$#`, `$1`, `"$@"`, `shift` | Interface du script et fixture |
| D03.04 | Réutiliser la sortie de commandes dans un script | Substitution, flux, codes retour et échec intermédiaire | `$(…)`, `$?`, `awk`, `set -o pipefail` | Entrées de l’inventaire et rapport |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D03.01 | P09 P10 · EX02 EX05 EX07 | Choisir une branche selon existence et seuil | Valider des fichiers et renvoyer les codes prescrits | Comparaison lexicale appliquée à des nombres | Cas succès, limite et erreur avec code et message attendus | Sans objet pour la logique | Prévu |
| D03.02 | P09 P10 · EX02 EX06 EX08 | Parcourir des lignes et une liste d’arguments | Traiter noms avec espaces, doublons et dernière ligne sans LF | La boucle scinde les noms ou perd une ligne | Comparer le traitement de cas représentatifs et invalides | Sans objet pour la logique | Prévu |
| D03.03 | P09 P10 · EX02 EX05 EX08 | Analyser deux arguments et documenter l’usage | Traiter une liste variable et refuser les mauvais appels | Un argument absent déclenche une erreur imprévue | Tester appels valides, absents, surnuméraires et espacés | Sans objet pour la logique | Prévu |
| D03.04 | P10 P09 · EX02 EX06 EX07 | Consommer des métriques et produire un rapport | Gérer une commande vide, valide et en échec | Le dernier maillon d’un pipe masque une erreur | Comparer résultat, codes et diagnostic sur données simulées | Sans objet pour le traitement | Prévu |

## D04 — Systèmes en fonctionnement

Les 10 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D04.01 | Démarrer, redémarrer et arrêter normalement | Arrêt ordonné, sessions, identifiants de boot | `systemctl reboot`, `systemctl poweroff`, `shutdown` | Journal de démarrage, /proc/sys/kernel/random/boot_id |
| D04.02 | Démarrer manuellement dans des cibles différentes | Cibles systemd, choix temporaire et dépendances | `GRUB`, `systemctl isolate`, `systemctl list-units` | Entrée de boot et graphe des targets |
| D04.03 | Interrompre le démarrage pour regagner l’accès au système | GRUB, initramfs, console et procédure RHEL de récupération | `Menu GRUB`, `console`, `média d’installation RHEL` | Boot Loader Specification, racine du système, journal |
| D04.04 | Repérer les processus consommateurs et les arrêter | PID, PPID, métriques CPU et RSS, signaux | `ps`, `top`, `pgrep`, `kill` | /proc/PID/, charges de test bornées |
| D04.05 | Ajuster l’ordonnancement des processus | Niceness, privilèges et valeur effective | `nice`, `renice`, `ps` | /proc/PID/stat |
| D04.06 | Gérer les profils de réglage des performances | TuneD, profils, service et conformité | `tuned-adm list`, `active`, `profile`, `verify` | /etc/tuned/, profils installés |
| D04.07 | Localiser et interpréter journaux et fichiers de log | Boot ID, unité, priorité, horodatage et syslog | `journalctl`, `logger`, `grep` | /var/log/, journal systemd |
| D04.08 | Conserver les journaux système | Stockage volatile, persistant et rotation | `journalctl --flush`, `journalctl --list-boots`, `systemd-analyze cat-config` | /etc/systemd/journald.conf.d/, /var/log/journal/ |
| D04.09 | Démarrer, arrêter et contrôler un service réseau | État systemd, écoute et réponse d’un protocole | `systemctl`, `ss`, `curl` | Unités systemd et configuration du service |
| D04.10 | Transférer des fichiers de façon sécurisée entre hôtes | SSH, SFTP, vérification d’identité et intégrité | `scp`, `sftp`, `sha256sum` | Clés hôte et chemins de dépôt de la fixture |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D04.01 | P14 P13 · EX05 EX07 | Observer démarrage et arrêt depuis la console | Exécuter une maintenance et établir la preuve de reprise | Un arrêt bloque sur une unité | Événements de l’hyperviseur, boot ID distinct et services revenus | Le nouveau boot fait partie de la preuve | Prévu |
| D04.02 | P14 · EX06 EX08 | Démarrer en cible de maintenance puis revenir en multi-utilisateur | Atteindre une autre cible au prochain démarrage ponctuel | Cible active différente de celle demandée | Observer la cible attendue et ses unités au boot | Confirmer que la cible par défaut initiale est conservée | Prévu |
| D04.03 | P14 P25 · EX07 | Récupérer une VM jetable à la console | Diagnostiquer un démarrage bloqué puis rétablir l’accès autorisé | La VM s’arrête en mode d’urgence | Preuve de console et démarrage normal avec accès rétabli | Tester un démarrage normal après la récupération | Prévu |
| D04.04 | P11 P25 · EX05 EX08 | Identifier une charge CPU et une charge mémoire de test | Arrêter les seules charges désignées | Confusion entre processus et PID réutilisé | Vérifier métriques avant action, disparition et services témoins conservés | Sans objet pour le PID | Prévu |
| D04.05 | P11 · EX06 EX07 | Lancer puis ajuster une charge de test | Respecter une priorité imposée sans arrêter la charge | L’identité ou la valeur de niceness est incorrecte | Mesurer NI sous le PID et le propriétaire attendus | Sans objet pour le processus ponctuel | Prévu |
| D04.06 | P11 · EX05 EX08 | Sélectionner un profil et vérifier ses réglages | Diagnostiquer un profil inadéquat pour une VM fictive | Profil actif différent du profil prescrit | Comparer profil actif et résultat de vérification | Rejouer la vérification TuneD après reboot | Prévu |
| D04.07 | P13 P02 P25 · EX02 EX06 EX07 | Corréler un message journalisé et un fichier de log | Reconstruire la chronologie d’un incident | Le filtre regarde un autre démarrage | Comparer extraits, sources, horodatages et explication | Relire le bon boot selon le scénario | Prévu |
| D04.08 | P13 · EX02 EX05 EX08 | Créer un événement témoin et configurer sa rétention | Livrer des journaux consultables après reprise | Le journal précédent a disparu | Vérifier réglage effectif et événement témoin dans le journal | Retrouver l’événement avec l’identité du boot précédent | Prévu |
| D04.09 | P12 P22 · EX02 EX06 EX07 | Comparer unité active, socket et réponse HTTP | Rétablir une réponse depuis un client pair | Unité active mais point de service inopérant | Tester démarrage et arrêt, socket et requête depuis le pair | Uniquement si le scénario exige une activation automatique | Prévu |
| D04.10 | P03 P22 · EX01 EX05 EX08 | Déposer et récupérer deux fichiers avec intégrité vérifiée | Livrer une archive valide à un pair | Mauvais chemin distant ou droits d’écriture absents | Comparer empreintes et destination réelle | Vérifier les fichiers déposés si la conservation est demandée | Partiel |

## D05 — Stockage local

Les 6 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D05.01 | Lister, créer et supprimer des partitions GPT | GPT, alignement, périphériques parents et signatures | `lsblk`, `fdisk`, `parted`, `partprobe` | Table GPT du disque de lab identifié |
| D05.02 | Créer et retirer des volumes physiques LVM | Label PV, dépendances VG et dispositifs LVM | `pvcreate`, `pvs`, `pvremove` | Métadonnées PV, /etc/lvm/devices/system.devices si utilisé |
| D05.03 | Affecter des volumes physiques à des groupes de volumes | VG, extents, membres et capacité disponible | `vgcreate`, `vgextend`, `vgreduce`, `vgs`, `pvs` | Métadonnées VG sur les PV |
| D05.04 | Créer et supprimer des volumes logiques | LV, allocation, activation et dépendances | `lvcreate`, `lvremove`, `lvs` | Métadonnées LVM et liens /dev/mapper/ |
| D05.05 | Monter automatiquement par UUID ou label | fstab, identifiants et unités générées par systemd | `blkid`, `findmnt`, `mount`, `systemctl daemon-reload` | /etc/fstab, unités .mount générées |
| D05.06 | Ajouter partitions, LV et swap en préservant les données | Stockage additionnel, capacité, swap et intégrité témoin | `lsblk`, `lvs`, `mkswap`, `swapon`, `sha256sum` | Table GPT, métadonnées LVM, /etc/fstab |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D05.01 | P17 P25 · EX03 EX05 EX07 | Inspecter puis partitionner un disque désigné | Ajuster une table GPT avec partition témoin conservée | La vue du noyau est obsolète ou la partition erronée | Vérifier table GPT, partition supprimée, tailles et contenu témoin | Retrouver la table et les partitions sur le bon disque | Prévu |
| D05.02 | P18 · EX03 EX06 EX08 | Initialiser un PV dédié et retirer un PV vide de test | Préparer puis nettoyer un disque LVM de réserve | Le PV de test est encore affecté au VG | Interroger PV, état d’affectation et signature avant/après | Relever PV restants et absences après reboot | Prévu |
| D05.03 | P18 · EX03 EX05 EX07 | Composer puis lire la topologie d’un VG | Ajouter un PV et vérifier l’affectation | Le PV est associé au mauvais VG | Comparer liste de PV par UUID, VG et capacité libre | Relever la même composition du VG après reboot | Prévu |
| D05.04 | P18 · EX03 EX06 EX08 | Créer deux LV et retirer le LV jetable | Livrer une topologie de LV conforme au budget d’extents | Le LV visé possède un montage actif | Vérifier noms, tailles, activation et absence du LV retiré | Rejouer les assertions sur les LV attendus | Prévu |
| D05.05 | P19 P17 P18 · EX03 EX05 EX07 | Déclarer deux montages avec UUID et label | Rétablir des montages permanents avec les options prescrites | Un UUID est invalide ou un label ambigu | Vérifier entrée et montage effectif avec type, source, options et capacité | Nouveau boot sans montage manuel puis test d’I/O | Prévu |
| D05.06 | P19 P17 P18 · EX03 EX06 EX08 | Ajouter une partition, un LV et de la swap avec contrôle du témoin | Augmenter les ressources du serveur tout en préservant l’existant | Swap préparée mais inactive ou non persistante | Comparer état initial, capacité nouvelle, swap active et empreinte témoin | Vérifier volumes, swap et empreinte après reboot | Prévu |

## D06 — Systèmes de fichiers

Les 5 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D06.01 | Créer, utiliser, monter et démonter VFAT, ext4 et XFS | Superblocs, points de montage, propriétés des formats | `mkfs.vfat`, `mkfs.ext4`, `mkfs.xfs`, `mount`, `umount`, `findmnt` | Disques identifiés et points de montage |
| D06.02 | Monter et démonter des systèmes de fichiers NFS | Version NFS, identités numériques et options client | `mount -t nfs`, `umount`, `findmnt` | /etc/exports côté serveur, /etc/fstab si montage permanent |
| D06.03 | Configurer autofs | Map directe ou indirecte, déclenchement et expiration | `automount`, `systemctl`, `findmnt` | /etc/auto.master.d/*.autofs, /etc/auto.* |
| D06.04 | Étendre des volumes logiques existants | Taille bloc et taille du FS, croissance XFS/ext4 | `lvextend`, `xfs_growfs`, `resize2fs`, `lvs`, `df` | Métadonnées LVM et systèmes de fichiers |
| D06.05 | Diagnostiquer et corriger les permissions de fichiers | Propriétaire, groupes effectifs et traversée des parents | `namei`, `stat`, `id`, `chmod`, `chown`, `runuser` | Arbre collaboratif, ou groupes locaux selon scénario |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D06.01 | P17 P19 · EX03 EX05 EX07 | Manipuler les trois formats et des fichiers témoins | Affecter les formats à des volumes et réaliser un cycle I/O | Format inattendu ou point masqué par un autre montage | Contrôler source, type, options, capacité, lecture/écriture puis démontage | Rejouer les montages permanents exigés | Prévu |
| D06.02 | P20 · EX03 EX06 EX08 | Monter un export NFSv4 et lire un témoin | Consommer deux exports avec les droits prescrits | Source, options ou export incompatibles | Vérifier lecture/écriture selon droits, source et démontage client | Tester un montage automatiquement retrouvé si exigé | Prévu |
| D06.03 | P20 · EX03 EX05 EX08 | Configurer une map directe et une map indirecte | Déclencher deux accès distincts à la demande | Clé absente ou source incorrecte dans la map | Observer déclenchement réel et lecture, puis expiration si demandée | Après reboot vérifier autofs actif et refaire l’accès | Prévu |
| D06.04 | P18 P19 · EX03 EX06 EX07 | Agrandir un LV XFS et un LV ext4 avec témoin | Atteindre des tailles différentes tout en préservant les fichiers | LV agrandi mais système de fichiers de taille inchangée | Vérifier tailles LV/FS et sommes de contrôle | Vérifier capacités, montage et fichiers après reboot | Prévu |
| D06.05 | P05 P25 · EX01 EX03 EX05 EX08 | Localiser un répertoire parent inaccessible | Rétablir les droits d’un groupe et conserver un refus tiers | Un parent refuse la traversée malgré un fichier lisible | Exécuter les accès permis et refusés sous les identités cibles | Répéter avec de nouvelles sessions après reboot | Partiel |

## D07 — Déploiement et maintenance

Les 6 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D07.01 | Planifier des tâches avec at, cron et les timers systemd | Planification ponctuelle/récurrente, environnement, timers calendaires | `at`, `atq`, `crontab`, `systemctl list-timers`, `systemd-analyze calendar` | Crontabs, /etc/systemd/system/*.timer, unités .service |
| D07.02 | Démarrer et arrêter des services et activer leur démarrage automatique | État actif, activation, dépendances et installation d’une unité | `systemctl start`, `stop`, `enable`, `is-enabled` | /etc/systemd/system/, liens *.wants/ |
| D07.03 | Configurer une cible de démarrage par défaut | default.target, liens et sélection temporaire | `systemctl set-default`, `get-default`, `is-active` | /etc/systemd/system/default.target |
| D07.04 | Configurer un client de synchronisation horaire | NTP, choix de source, décalage et acquisition | `chronyc tracking`, `sources`, `waitsync`, `systemctl` | /etc/chrony.conf, /etc/chrony.d/ selon installation |
| D07.05 | Installer et mettre à jour des paquets depuis CDN, dépôt distant ou fichier local | Provenance, NEVRA, résolution des dépendances et certificats RHSM | `dnf install`, `dnf upgrade`, `dnf history`, `rpm -q`, `subscription-manager` | /etc/yum.repos.d/, paquets locaux, configuration RHSM |
| D07.06 | Modifier le chargeur de démarrage | GRUB, BLS, sélection du noyau et paramètres persistants | `grubby`, `cat`, `journalctl` | /boot/loader/entries/, /proc/cmdline |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D07.01 | P15 P10 · EX02 EX05 EX07 | Programmer un travail avec chacun des trois mécanismes | Livrer une maintenance ponctuelle et deux récurrentes | Calendrier invalide ou timer non activé | Vérifier déclaration, déclenchement réel et marqueur par mécanisme | Tester calendriers récurrents après reboot et une tâche at encore en attente si prévue | Prévu |
| D07.02 | P12 P25 · EX02 EX06 EX08 | Administrer un service et observer son effet | Déployer un service conforme à deux états de démarrage | Service démarré mais désactivé au boot | Contrôler activité, activation et résultat applicatif, avec essai d’arrêt | Rejouer les tests avant tout démarrage manuel | Prévu |
| D07.03 | P14 · EX05 EX07 | Changer la cible par défaut d’une VM et vérifier le lien | Imposer une cible après démarrage ordinaire | Un changement à chaud est confondu avec le défaut | Contrôler cible déclarée et cible atteinte | Démarrer sans surcharge de la ligne du noyau | Prévu |
| D07.04 | P16 · EX06 EX08 | Associer le client à l’horloge isolée | Faire respecter une source précise et mesurer la synchronisation | Client actif sans source sélectionnée | Vérifier source sélectionnée, état synchronisé et délai borné | Attendre l’acquisition après reboot puis répéter | Prévu |
| D07.05 | P07 P06 · EX02 EX05 EX06 EX07 EX08 | Réaliser les transactions sur les trois sources, CDN en séance connectée dédiée | Installer puis mettre à jour un paquet par provenance imposée | Version identique ou mauvais dépôt sélectionné | Prouver versions avant/après, source, intégrité et état de transaction | Vérifier versions et fonctionnalité, sans CDN dans la simulation | Prévu |
| D07.06 | P14 · EX05 EX08 | Ajouter un paramètre bénin puis comparer persistant et actif | Appliquer un changement réversible à une entrée désignée | Seul le prochain boot a été modifié | Comparer entrée BLS, noyau courant et ligne réellement appliquée | Redémarrer via l’entrée attendue et vérifier /proc/cmdline | Prévu |

## D08 — Réseau

Les 4 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D08.01 | Configurer des adresses IPv4 et IPv6 | Préfixes, adresses, routes et profils NetworkManager | `nmcli`, `ip address`, `ip route`, `ping` | /etc/NetworkManager/system-connections/ |
| D08.02 | Configurer la résolution de noms d’hôtes | NSS, DNS A/AAAA et résolution locale | `getent ahosts`, `nmcli`, `dig`, `hostnamectl` | /etc/hosts, /etc/nsswitch.conf, profil NM et /etc/resolv.conf géré |
| D08.03 | Activer les services réseau au démarrage | Activation systemd, écoute et disponibilité pour un pair | `systemctl is-enabled`, `ss`, `curl ou ssh` | Unité du service et fichiers de configuration |
| D08.04 | Restreindre l’accès réseau avec firewalld | Portée par zone et source, décisions d’autorisation et de refus | `firewall-cmd`, `ss`, `curl` | /etc/firewalld/zones/, profil NM |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D08.01 | P21 · EX04 EX05 EX07 | Configurer les deux familles sur une interface identifiée | Rétablir la connexion double pile sur un segment de test | Préfixe ou route défectueuse, profil non activé | Vérifier profils, adresses, routes et test distant dans chaque famille | Tester l’activation automatique et rejouer les sondes | Prévu |
| D08.02 | P21 · EX04 EX06 EX08 | Configurer un nom local et consulter les réponses DNS | Faire résoudre deux hôtes de lab et vérifier la source | Le mauvais serveur est sélectionné ou une entrée locale masque DNS | Comparer résolution NSS, interrogations DNS et adresses attendues | Rejouer depuis la VM avec le profil réactivé | Prévu |
| D08.03 | P21 P12 P22 · EX04 EX05 EX08 | Activer un service réseau et interroger sa réponse | Livrer un service joignable sans intervention au boot | Le service écoute seulement sur loopback | Vérifier activation et réponse documentée depuis un pair | Rejouer après reboot sans action préalable | Prévu |
| D08.04 | P22 P24 · EX04 EX06 EX07 | Limiter un service à une source de lab | Autoriser un pair et refuser une autre source contrôlée | La règle est associée à la mauvaise zone | Tester succès et refus depuis des sources désignées, service opérationnel | Répéter les deux tests avec la configuration persistante | Prévu |

## D09 — Utilisateurs et groupes

Les 4 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D09.01 | Créer, modifier et supprimer des utilisateurs locaux | UID, compte de service, shell et répertoire personnel | `useradd`, `usermod`, `userdel`, `getent` | /etc/passwd, /etc/shadow, /etc/skel/ |
| D09.02 | Changer les mots de passe et régler leur vieillissement | Expiration, avertissement, verrouillage et interaction PAM | `passwd`, `passwd -S`, `chage` | /etc/shadow, /etc/login.defs |
| D09.03 | Gérer groupes locaux et adhésions | GID, groupe primaire, groupes supplémentaires et session fraîche | `groupadd`, `groupmod`, `groupdel`, `usermod`, `getent`, `id` | /etc/group, /etc/gshadow |
| D09.04 | Configurer l’accès privilégié | Délégation ciblée, syntaxe sudoers et validation | `visudo`, `sudo -l`, `sudo` | /etc/sudoers, /etc/sudoers.d/ |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D09.01 | P04 · EX01 EX05 EX07 | Créer un compte interactif et modifier un compte de test | Concilier plusieurs états de comptes, dont un retrait ciblé | UID inattendu ou mauvais répertoire personnel | Vérifier identité, shell, propriétaires, présence et absence | Relire les comptes et ouvrir une session si demandé | Partiel |
| D09.02 | P04 · EX01 EX06 EX08 | Définir une politique sur un compte fictif | Distinguer compte expiré, verrouillé et échéance de mot de passe | Mauvais champ d’expiration appliqué | Vérifier paramètres du compte et statut, observation si authentification demandée | Confirmer les paramètres avec une nouvelle session | Partiel |
| D09.03 | P04 P05 · EX01 EX05 EX08 | Ajouter et retirer un membre en conservant les autres groupes | Livrer les groupes et adhésions d’une équipe | Une modification remplace accidentellement des adhésions | Comparer membres et droits d’une nouvelle session sous identité réelle | Rejouer en session fraîche après reboot si demandé | Partiel |
| D09.04 | P04 · EX01 EX06 EX07 | Déléguer une commande bornée à un groupe | Permettre une action précise et conserver un refus sur une autre | Drop-in ignoré ou délégation trop large | Vérifier syntaxe, action autorisée et refus sous identité cible | Rejouer avec session fraîche et règles conservées | Partiel |

## D10 — Sécurité

Les 8 lignes reformulent les objectifs publics du domaine. [Fiche officielle EX200, rubrique Objectifs](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam)

| ID | Objectif | Concepts | Commandes repères | Configuration ou état |
| --- | --- | --- | --- | --- |
| D10.01 | Configurer le pare-feu local avec firewalld | Zones, services et états runtime et permanent | `firewall-cmd`, `systemctl`, `ss` | /etc/firewalld/, fichiers de services installés |
| D10.02 | Gérer les permissions par défaut des fichiers | Umask, mode de création et héritage de session | `umask`, `stat`, `mkdir`, `touch` | Profil du shell utilisateur ou système, selon scénario |
| D10.03 | Configurer l’authentification SSH par clé | Paire de clés, empreintes, identité et autorisations | `ssh-keygen`, `ssh-copy-id`, `ssh`, `sshd -t` | ~/.ssh/authorized_keys, /etc/ssh/sshd_config.d/ |
| D10.04 | Régler SELinux sur enforcing et permissive | Mode global actif, configuration persistante et AVC | `getenforce`, `setenforce`, `sestatus` | /etc/selinux/config |
| D10.05 | Lister et identifier les contextes de fichiers et processus | Type, domaine, étiquette et politique chargée | `ls -Z`, `ps -eZ`, `matchpathcon` | Attributs étendus et base de politique SELinux |
| D10.06 | Restaurer les contextes de fichiers par défaut | Politique de chemin, association locale et réétiquetage | `restorecon`, `matchpathcon`, `semanage fcontext` | Règles fcontext et attributs de sécurité |
| D10.07 | Gérer les étiquettes SELinux des ports | Couple protocole/port, type SELinux et autorisation d’écoute | `semanage port`, `ss`, `curl` | Associations locales de ports et configuration du service |
| D10.08 | Modifier la politique SELinux au moyen de booléens | Règles conditionnelles, portée et persistance | `getsebool`, `setsebool`, `semanage boolean` | État courant et politique locale persistante |

| ID | Projets · examens | Guidé | Autonome | Incident | Validation | Après reboot | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D10.01 | P22 P24 · EX04 EX05 EX08 | Ouvrir un service et comparer états courant et permanent | Publier un port de lab dans la zone prescrite | La règle temporaire disparaît après reboot | Vérifier règle active et persistante et requête depuis le pair | Rejouer la requête et le contrôle de zone après reboot | Prévu |
| D10.02 | P05 P04 · EX01 EX04 EX06 EX07 | Comparer les modes à la création sous deux masques | Mettre en place des valeurs différentes pour deux usages | Le test relit un fichier créé avant le changement | Créer et mesurer un fichier et un répertoire sous chaque identité | Ouvrir une nouvelle session, créer de nouveaux objets et vérifier | Partiel |
| D10.03 | P22 P03 · EX04 EX05 EX07 | Déployer une clé de lab depuis un pair | Prouver l’accès par la clé attendue et le refus d’une autre clé | Droits du répertoire SSH ou mauvaise clé autorisée | Authentification sans repli mot de passe, test positif et négatif depuis pair | Rejouer avec sshd et droits persistants | Prévu |
| D10.04 | P23 P24 · EX04 EX06 EX08 | Observer les deux modes sur une VM isolée puis revenir à enforcing | Rétablir enforcing courant et persistant après diagnostic | Le mode runtime et le fichier de configuration divergent | Observer transition contrôlée, mode final et configuration | Vérifier enforcing après redémarrage | Prévu |
| D10.05 | P23 P24 · EX04 EX05 EX07 | Associer un fichier et un processus à leurs contextes | Expliquer les types actifs d’un service et de ses données | Le domaine du service est confondu avec le type du fichier | Vérifier contextes réels et association aux bons objets/PID | Relire les contextes du service relancé si demandé | Prévu |
| D10.06 | P23 P24 · EX04 EX06 EX08 | Comparer contexte courant et attendu avant restauration | Rétablir les étiquettes d’une arborescence et vérifier la règle | Étiquette manuelle perdue au réétiquetage | Vérifier l’étiquette persistante attendue et fonctionnement en enforcing | Rejouer comparaison et test du service après reboot | Prévu |
| D10.07 | P24 P23 · EX04 EX05 EX08 | Associer un port de lab au type du service | Rétablir une écoute HTTP dédiée en enforcing | Le port est ouvert au pare-feu mais le service ne peut écouter | Vérifier l’association, socket et réponse depuis le pair | Rejouer en enforcing et contrôler l’association après reboot | Prévu |
| D10.08 | P24 P23 · EX04 EX06 EX07 | Observer l’effet d’un booléen documenté sur un service | Autoriser une fonction requise avec la modification minimale | Le booléen est incorrect ou la valeur est seulement temporaire | Vérifier valeur, accès prévu et maintien d’un contrôle négatif | Rejouer en enforcing avec la valeur persistante | Prévu |

## Scénarios, assertions et preuves déclarées

Les tests cités portent sur les sorties ou les décisions en fixture. Les observations relèvent de la recette et les preuves RHEL 10 d’une exécution consignée.

| Objectif | Scénarios et incidents | Assertions | Tests + / − | Post-reboot et observations | Reste ou niveau de preuve |
| --- | --- | --- | --- | --- | --- |
| D01.01 | [P01-G01](../projects/P01-linux-command-line/03-guided-lab.md#p01-g01), [P01-E01](../projects/P01-linux-command-line/04-independent-lab.md#p01-e01), [P01-C01](../projects/P01-linux-command-line/08-challenge.md#p01-c01), [P01-I01](../projects/P01-linux-command-line/05-troubleshooting.md#p01-i01) | P01-A01, P01-A02 | [T-P01-FILES](../tests/integration/labs.bats) / [T-P01-FILES](../tests/integration/labs.bats) | [Script](../projects/P01-linux-command-line/scripts/validate-after-reboot.sh), [P01-M01](../projects/P01-linux-command-line/tests/README.md#p01-m01) | Vérification RHEL 10 à faire |
| D01.07 | [P01-G01](../projects/P01-linux-command-line/03-guided-lab.md#p01-g01), [P01-E01](../projects/P01-linux-command-line/04-independent-lab.md#p01-e01), [P01-C01](../projects/P01-linux-command-line/08-challenge.md#p01-c01), [P01-I01](../projects/P01-linux-command-line/05-troubleshooting.md#p01-i01) | P01-A06 | [T-P01-FILES](../tests/integration/labs.bats) / [T-P01-FILES](../tests/integration/labs.bats) | [Script](../projects/P01-linux-command-line/scripts/validate-after-reboot.sh), [P01-M01](../projects/P01-linux-command-line/tests/README.md#p01-m01) | Vérification RHEL 10 à faire |
| D01.08 | [P01-G01](../projects/P01-linux-command-line/03-guided-lab.md#p01-g01), [P01-E01](../projects/P01-linux-command-line/04-independent-lab.md#p01-e01), [P01-C01](../projects/P01-linux-command-line/08-challenge.md#p01-c01), [P01-I01](../projects/P01-linux-command-line/05-troubleshooting.md#p01-i01) | P01-A01, P01-A02, P01-A03, P01-A04, P01-A05 | [T-P01-FILES](../tests/integration/labs.bats) / [T-P01-FILES](../tests/integration/labs.bats) | [Script](../projects/P01-linux-command-line/scripts/validate-after-reboot.sh) | Vérification RHEL 10 à faire |
| D01.09 | [P01-G01](../projects/P01-linux-command-line/03-guided-lab.md#p01-g01), [P01-E01](../projects/P01-linux-command-line/04-independent-lab.md#p01-e01), [P01-C01](../projects/P01-linux-command-line/08-challenge.md#p01-c01), [P01-I02](../projects/P01-linux-command-line/05-troubleshooting.md#p01-i02) | P01-A07 | [T-P01-FILES](../tests/integration/labs.bats) / [T-P01-FILES](../tests/integration/labs.bats) | [Script](../projects/P01-linux-command-line/scripts/validate-after-reboot.sh) | Vérification RHEL 10 à faire |
| D01.11 | [P01-G01](../projects/P01-linux-command-line/03-guided-lab.md#p01-g01), [P01-E01](../projects/P01-linux-command-line/04-independent-lab.md#p01-e01), [P01-C01](../projects/P01-linux-command-line/08-challenge.md#p01-c01), [P01-I01](../projects/P01-linux-command-line/05-troubleshooting.md#p01-i01) | P01-A09 | [T-P01-DOC](../tests/integration/labs.bats) / [T-P01-DOC](../tests/integration/labs.bats) | Sans objet, [P01-M02](../projects/P01-linux-command-line/tests/README.md#p01-m02) | Vérification RHEL 10 à faire |
| D01.02 | [P02-G01](../projects/P02-log-analysis/03-guided-lab.md#p02-g01), [P02-E01](../projects/P02-log-analysis/04-independent-lab.md#p02-e01), [P02-C01](../projects/P02-log-analysis/08-challenge.md#p02-c01), [P02-I02](../projects/P02-log-analysis/05-troubleshooting.md#p02-i02) | P02-A01, P02-A02, P02-A05 | [T-P02-REPORT](../tests/integration/labs.bats) / [T-P02-REPORT](../tests/integration/labs.bats) | [Script](../projects/P02-log-analysis/scripts/validate-after-reboot.sh), [P02-M01](../projects/P02-log-analysis/tests/README.md#p02-m01) | Vérification RHEL 10 à faire |
| D01.03 | [P02-G01](../projects/P02-log-analysis/03-guided-lab.md#p02-g01), [P02-E01](../projects/P02-log-analysis/04-independent-lab.md#p02-e01), [P02-C01](../projects/P02-log-analysis/08-challenge.md#p02-c01), [P02-I01](../projects/P02-log-analysis/05-troubleshooting.md#p02-i01) | P02-A01, P02-A03, P02-A04 | [T-P02-REPORT](../tests/integration/labs.bats) / [T-P02-REPORT](../tests/integration/labs.bats) | [Script](../projects/P02-log-analysis/scripts/validate-after-reboot.sh), [P02-M01](../projects/P02-log-analysis/tests/README.md#p02-m01) | Vérification RHEL 10 à faire |
| D01.04 | [P03-G01](../projects/P03-backup-transfers/03-guided-lab.md#p03-g01), [P03-E01](../projects/P03-backup-transfers/04-independent-lab.md#p03-e01), [P03-C01](../projects/P03-backup-transfers/08-challenge.md#p03-c01), [P03-I02](../projects/P03-backup-transfers/05-troubleshooting.md#p03-i02) | P03-A05, P03-A06 | [T-P03-PIN](../tests/integration/assertions.bats), [T-P03-PEER](../tests/integration/assertions.bats) / [T-P03-PIN](../tests/integration/assertions.bats), [T-P03-PEER](../tests/integration/assertions.bats) | [Script](../projects/P03-backup-transfers/scripts/validate-after-reboot.sh), [P03-M01](../projects/P03-backup-transfers/tests/README.md#p03-m01) | Connexion SSH réelle et contrôle du couple source/pair à observer. |
| D01.06 | [P03-G01](../projects/P03-backup-transfers/03-guided-lab.md#p03-g01), [P03-E01](../projects/P03-backup-transfers/04-independent-lab.md#p03-e01), [P03-C01](../projects/P03-backup-transfers/08-challenge.md#p03-c01), [P03-I01](../projects/P03-backup-transfers/05-troubleshooting.md#p03-i01) | P03-A01, P03-A02, P03-A03, P03-A04 | [T-P03-ARCHIVE](../tests/integration/labs.bats) / [T-P03-ARCHIVE](../tests/integration/labs.bats) | [Script](../projects/P03-backup-transfers/scripts/validate-after-reboot.sh) | Vérification RHEL 10 à faire |
| D04.10 | [P03-G01](../projects/P03-backup-transfers/03-guided-lab.md#p03-g01), [P03-E01](../projects/P03-backup-transfers/04-independent-lab.md#p03-e01), [P03-C01](../projects/P03-backup-transfers/08-challenge.md#p03-c01), [P03-I02](../projects/P03-backup-transfers/05-troubleshooting.md#p03-i02) | P03-A06, P03-A07 | [T-P03-ARCHIVE](../tests/integration/labs.bats), [T-P03-PEER](../tests/integration/assertions.bats) / [T-P03-ARCHIVE](../tests/integration/labs.bats), [T-P03-PEER](../tests/integration/assertions.bats) | [Script](../projects/P03-backup-transfers/scripts/validate-after-reboot.sh), [P03-M01](../projects/P03-backup-transfers/tests/README.md#p03-m01) | Transferts SCP et SFTP réels et journal de leur observation manquants. |
| D01.05 | [P04-G01](../projects/P04-users-groups/03-guided-lab.md#p04-g01), [P04-E01](../projects/P04-users-groups/04-independent-lab.md#p04-e01), [P04-C01](../projects/P04-users-groups/08-challenge.md#p04-c01), [P04-I01](../projects/P04-users-groups/05-troubleshooting.md#p04-i01) | P04-A21, P04-A22 | — / — | [Script](../projects/P04-users-groups/scripts/validate-after-reboot.sh), [P04-M02](../projects/P04-users-groups/tests/README.md#p04-m02) | Cible systemd et session PAM à tester sur RHEL 10. |
| D09.01 | [P04-G01](../projects/P04-users-groups/03-guided-lab.md#p04-g01), [P04-E01](../projects/P04-users-groups/04-independent-lab.md#p04-e01), [P04-C01](../projects/P04-users-groups/08-challenge.md#p04-c01), [P04-I01](../projects/P04-users-groups/05-troubleshooting.md#p04-i01) | P04-A03, P04-A04, P04-A05, P04-A06, P04-A11 | — / — | [Script](../projects/P04-users-groups/scripts/validate-after-reboot.sh), [P04-M01](../projects/P04-users-groups/tests/README.md#p04-m01) | Vérifier sur VM le cycle de vie, les homes et les états de comptes. |
| D09.02 | [P04-G01](../projects/P04-users-groups/03-guided-lab.md#p04-g01), [P04-E01](../projects/P04-users-groups/04-independent-lab.md#p04-e01), [P04-C01](../projects/P04-users-groups/08-challenge.md#p04-c01), [P04-I01](../projects/P04-users-groups/05-troubleshooting.md#p04-i01) | P04-A13 | [T-P04-AGE](../tests/integration/assertions.bats) / [T-P04-AGE](../tests/integration/assertions.bats) | [Script](../projects/P04-users-groups/scripts/validate-after-reboot.sh), [P04-M03](../projects/P04-users-groups/tests/README.md#p04-m03) | Comparer les dates et le renouvellement dans les outils RHEL 10. |
| D09.03 | [P04-G01](../projects/P04-users-groups/03-guided-lab.md#p04-g01), [P04-E01](../projects/P04-users-groups/04-independent-lab.md#p04-e01), [P04-C01](../projects/P04-users-groups/08-challenge.md#p04-c01), [P04-I01](../projects/P04-users-groups/05-troubleshooting.md#p04-i01) | P04-A01, P04-A02, P04-A07, P04-A08, P04-A09, P04-A10, P04-A12 | [T-P04-GROUPS](../tests/integration/assertions.bats) / [T-P04-GROUPS](../tests/integration/assertions.bats) | [Script](../projects/P04-users-groups/scripts/validate-after-reboot.sh), [P04-M01](../projects/P04-users-groups/tests/README.md#p04-m01) | Vérifier NSS, groupe primaire, groupes secondaires et cycle transitoire en VM. |
| D09.04 | [P04-G01](../projects/P04-users-groups/03-guided-lab.md#p04-g01), [P04-E01](../projects/P04-users-groups/04-independent-lab.md#p04-e01), [P04-C01](../projects/P04-users-groups/08-challenge.md#p04-c01), [P04-I02](../projects/P04-users-groups/05-troubleshooting.md#p04-i02) | P04-A14, P04-A15, P04-A16, P04-A17, P04-A18, P04-A19, P04-A20 | [T-P04-SUDO](../tests/integration/assertions.bats) / [T-P04-SUDO](../tests/integration/assertions.bats) | [Script](../projects/P04-users-groups/scripts/validate-after-reboot.sh), [P04-M04](../projects/P04-users-groups/tests/README.md#p04-m04) | Vérifier sudoers effectif, métadonnées et test d’accès en VM. |
| D01.10 | [P05-G01](../projects/P05-permissions/03-guided-lab.md#p05-g01), [P05-E01](../projects/P05-permissions/04-independent-lab.md#p05-e01), [P05-C01](../projects/P05-permissions/08-challenge.md#p05-c01), [P05-I01](../projects/P05-permissions/05-troubleshooting.md#p05-i01), [P05-I02](../projects/P05-permissions/05-troubleshooting.md#p05-i02) | P05-A01, P05-A02, P05-A03, P05-A04, P05-A05, P05-A06, P05-A07 | [T-P05-MODE](../tests/integration/assertions.bats), [T-P05-CLEANUP](../tests/integration/assertions.bats) / [T-P05-MODE](../tests/integration/assertions.bats), [T-P05-CLEANUP](../tests/integration/assertions.bats) | [Script](../projects/P05-permissions/scripts/validate-after-reboot.sh), [P05-M01](../projects/P05-permissions/tests/README.md#p05-m01) | Modes, droits d’identité et effet du sticky bit à qualifier sur RHEL 10. |
| D06.05 | [P05-G01](../projects/P05-permissions/03-guided-lab.md#p05-g01), [P05-E01](../projects/P05-permissions/04-independent-lab.md#p05-e01), [P05-C01](../projects/P05-permissions/08-challenge.md#p05-c01), [P05-I01](../projects/P05-permissions/05-troubleshooting.md#p05-i01), [P05-I02](../projects/P05-permissions/05-troubleshooting.md#p05-i02) | P05-A04, P05-A05, P05-A06, P05-A07 | [T-P05-MODE](../tests/integration/assertions.bats), [T-P05-CLEANUP](../tests/integration/assertions.bats) / [T-P05-MODE](../tests/integration/assertions.bats), [T-P05-CLEANUP](../tests/integration/assertions.bats) | [Script](../projects/P05-permissions/scripts/validate-after-reboot.sh), [P05-M01](../projects/P05-permissions/tests/README.md#p05-m01) | Reproduire les refus et confirmer les causes sous plusieurs comptes sur RHEL 10. |
| D10.02 | [P05-G01](../projects/P05-permissions/03-guided-lab.md#p05-g01), [P05-E01](../projects/P05-permissions/04-independent-lab.md#p05-e01), [P05-C01](../projects/P05-permissions/08-challenge.md#p05-c01), [P05-I02](../projects/P05-permissions/05-troubleshooting.md#p05-i02) | P05-A06 | [T-P05-MODE](../tests/integration/assertions.bats), [T-P05-CLEANUP](../tests/integration/assertions.bats) / [T-P05-MODE](../tests/integration/assertions.bats), [T-P05-CLEANUP](../tests/integration/assertions.bats) | [Script](../projects/P05-permissions/scripts/validate-after-reboot.sh), [P05-M01](../projects/P05-permissions/tests/README.md#p05-m01) | Vérifier les créations habituelles en session PAM sur RHEL 10. |
