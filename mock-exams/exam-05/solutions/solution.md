# Corrigé raisonné · EX05

Nouveau serveur Amarante. Réserver 18 minutes au plan, 117 à l’exécution et le reste aux preuves et vérifications.
Repérer dès la lecture les gestes manuels et les dépendances. Confirmer les états courants à la remise, puis vérifier les résultats persistants au reboot de contrôle.

[Méthodes, options, vérifications et diagnostics](../../solution-reference.md)

## EX05-C01 · Trace de session

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Dans /var/lib/ex200-work/EX05, créer shell.txt contenant une seule ligne « EX05 session ». Le fichier se termine par un saut de ligne. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX05-C02 · Session distante

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Ouvrir une vraie session depuis server02 vers exam01 avec le compte exam-candidate. Confirmer l’empreinte hôte sur la console avant l’accès. Présenter le nom et l’UID obtenus. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX05-C03 · Transmettre une archive

Avec tar, -c crée, -f nomme l’archive, -z sélectionne gzip et -j bzip2. -C rend les noms relatifs au dossier source. Relire le catalogue par -t et vérifier les octets sans extraire sur un emplacement existant.

Contrôle · Créer /var/lib/ex200-work/EX05/backup.tar.gz en compression gzip. L’archive contient exactement source.txt et events.log de /srv/ex200-exam-input/EX05, par leur nom simple et avec leurs octets intacts. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX05-C04 · Réorganiser la livraison

Examiner les chemins avec ls et stat. Employer mv -- SOURCE DESTINATION après contrôle que la destination est libre, puis comparer son contenu au témoin. -- met fin à l’interprétation des options.

Contrôle · Déplacer /var/lib/ex200-work/EX05/incoming.txt vers /var/lib/ex200-work/EX05/outgoing.txt, sans écraser d’autres données ni changer son contenu. Le chemin de départ doit disparaître. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX05-C05 · Appliquer des permissions

Appliquer le mode sur le chemin précis avec chmod. Le bit 2 des milliers sur un répertoire conserve le groupe des nouvelles entrées. Contrôler aussi le groupe numérique par stat et tester sous les deux identités.

Contrôle · Rendre /var/lib/ex200-work/EX05/access.txt lisible et inscriptible par son propriétaire, lisible par son groupe et inaccessible aux autres. Le mode final du fichier est 0640. [Projet P05](../../../projects/P05-permissions/README.md)

## EX05-C06 · Activer le dépôt RPM

Déclarer un identifiant unique dans /etc/yum.repos.d avec baseurl, enabled=1, gpgcheck=1, repo_gpgcheck=1 et clé approuvée. Vérifier le manifeste, le passage par cache vierge et l’historique de transaction.

Contrôle · Configurer ex200-ex05 dans /etc/yum.repos.d/EX05.repo, activé, URI http://10.200.20.10/lab/rpm/base, clé /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 vérifiée. Le paquet et les métadonnées doivent rester soumis aux signatures. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX05-C07 · Configurer la source Flatpak

Ajouter le remote à la portée système avec la clé publique contrôlée. Vérifier l’URL, le trousseau OSTree et les références disponibles, sans élargir la confiance.

Contrôle · Rendre le remote système ex200-ex05 accessible sur http://10.200.20.10/lab/flatpak/v1. Il doit utiliser uniquement la clé approuvée de l’exercice et garder la vérification des signatures. [Projet P08](../../../projects/P08-flatpak/README.md)

## EX05-C08 · Comparer un seuil

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX05/check.sh. Deux arguments décimaux non négatifs, mesure puis seuil. Écrire OK si la mesure atteint le seuil, LOW sinon, sur une ligne. Pour un appel invalide, code 64 et aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX05-C09 · Préserver les arguments

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX05/enumerate.sh. Pour au moins un argument, écrire chaque argument sans changer ses espaces, sous la forme numéro:valeur, un par ligne à partir de 1. Sans argument, code 64 et aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX05-C10 · Arrêt et démarrage ordonnés

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · En console, arrêter normalement exam01, constater l’arrêt côté VirtualBox, puis redémarrer. Relever les identités et démontrer deux boots distincts. Observer les activités transitoires avant cet arrêt. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX05-C11 · Identifier et arrêter la charge

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Dans le compte ordinaire, identifier et arrêter le seul worker borné que l’observateur a lancé. Relever PID, UID, tick et consommation. Prouver la présence du worker témoin. [Projet P11](../../../projects/P11-process-performance/README.md)

## EX05-C12 · Appliquer un profil TuneD

Comparer tuned-adm active, les profils disponibles, la configuration retenue et tuned-adm verify. Conserver et restaurer le profil initial au besoin.

Contrôle · Appliquer virtual-guest et vérifier ses réglages sur l’invité. Le profil doit être en vigueur après redémarrage. [Projet P11](../../../projects/P11-process-performance/README.md)

## EX05-C13 · Conserver un journal

Filtrer sur boot et identifiant précis. logger -t identifie le témoin. Pour la persistance, reconnaître le mode journald, régler uniquement le drop-in du jeu, puis vérifier le marqueur de l’ancien boot après un vrai reboot.

Contrôle · Rendre le journal persistant, enregistrer le témoin « EX05 cycle » sous EX05-cycle avant de remettre le sujet. Le même événement doit rester visible dans le boot précédent après redémarrage, sans le réémettre. [Projet P13](../../../projects/P13-system-logging/README.md)

## EX05-C14 · Transférer sur le pair

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis exam01, transférer /srv/ex200-exam-input/EX05/source.txt vers le compte apprenant sur server02 sous le nom EX05-received.txt. Confirmer l’empreinte SSH indépendamment et obtenir sur le pair le même SHA-256 que l’original. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX05-C15 · Partitionner GPT

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Sur les deux VDI qualifiés seulement, livrer les partitions GPT numérotées du plan de stockage. Vérifier type et alignement au Mio. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX05-C16 · Retirer la partition temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retirer une entrée temporaire vide de la séance et garder la preuve de son absence. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX05-C17 · Composer le groupe

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Le groupe ex200-ex05 contient exactement B1 et B2, tous deux inventoriés. Vérifier le groupe après reboot. [Projet P18](../../../projects/P18-lvm/README.md)

## EX05-C18 · Tracer l’ajout de B2

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Relever l’identité de B1 et B2 avant et après l’ajout de B2, ainsi que l’identité stable du groupe. [Projet P18](../../../projects/P18-lvm/README.md)

## EX05-C19 · Montage durable

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Monter le FS ext4 d’A1 par son UUID de FS sur /mnt/ex200-ex05-keep avec nodev,nosuid. Préserver les autres entrées fstab et établir ce montage sans intervention après reboot. [Projet P19](../../../projects/P19-mounts-swap/README.md)

## EX05-C20 · Monter trois formats

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Livrer A2 VFAT, A1 ext4 et A3 XFS. Utiliser les points /mnt/ex200-ex05-exchange, /mnt/ex200-ex05-keep et /mnt/ex200-ex05-data avec rw,nodev,nosuid. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX05-C21 · Tester le cycle de montage

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Observer une lecture, une écriture et un démontage contrôlé, puis remettre les montages de recette. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX05-C22 · Automonter l’export

Comparer la source réelle et la version de protocole. Pour une carte indirecte, vérifier master, racine et clé, puis déclencher depuis l’identité autorisée. Un montage hard peut rester bloqué au noyau, utiliser la console et rétablir la source.

Contrôle · Rendre l’export 10.200.20.10:/srv/ex200-nfs/ex05 disponible par une carte indirecte sous /mnt/ex200-ex05-auto/share, en NFSv4.2, hard,nodev,nosuid. Observer le déclenchement et l’expiration, puis un nouvel accès au témoin. Rejouer après reboot. [Projet P20](../../../projects/P20-nfs-autofs/README.md)

## EX05-C23 · Rétablir l’accès d’équipe

Appliquer le mode sur le chemin précis avec chmod. Le bit 2 des milliers sur un répertoire conserve le groupe des nouvelles entrées. Contrôler aussi le groupe numérique par stat et tester sous les deux identités.

Contrôle · Sous /var/lib/ex200-work/EX05, obtenir shared comme répertoire de groupe atelier05 (GID 46105) avec mode 2770. Un membre doit pouvoir écrire, un compte étranger doit être refusé. [Projet P05](../../../projects/P05-permissions/README.md)

## EX05-C24 · Confirmer l’accès effectif

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Un membre doit pouvoir écrire dans shared et un compte étranger doit être refusé. [Projet P05](../../../projects/P05-permissions/README.md)

## EX05-C25 · Travail ponctuel

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Planifier sous exam-candidate une seule écriture dans /var/lib/ex200-work/EX05/at.txt avec la ligne « EX05 at ». Présenter l’ID dans la file avant l’échéance puis l’événement réel après consommation. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX05-C26 · Cron récurrent

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Mettre en place sous exam-candidate une tâche cron toutes les minutes écrivant « EX05 cron » dans /var/lib/ex200-work/EX05/cron.txt. Corréler crontab, journal du lanceur et deux occurrences. Observer au boot suivant. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX05-C27 · Timer systemd

Associer timer et service du même nom. OnCalendar fixe les échéances et une unité .timer activée persiste. Comparer la prochaine occurrence et le journal du service, puis répéter après reboot.

Contrôle · Rendre ex200-ex05-report.timer actif et activé au boot, avec un service homonyme qui produit « EX05 timer » dans le journal. Prévoir une occurrence chaque minute UTC à la seconde 15. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX05-C28 · Choisir la cible durable

Lire systemctl get-default avant de modifier. set-default change le prochain démarrage et le redémarrage ordinaire doit atteindre la cible. La console et le snapshot restent disponibles.

Contrôle · Régler multi-user.target comme cible par défaut. Prouver son état déclaré et atteindre cette cible après un vrai démarrage normal. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX05-C29 · Transaction depuis fichiers

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Installer localement ex200-charlie-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX05-C30 · Mise à jour signée

Interroger RPM pour comparer Name, Version et Release. Vérifier la clé et effectuer la transaction complète avec DNF depuis les seules sources approuvées. Relire les dépendances, la valeur finale et dnf history.

Contrôle · Mettre à jour ex200-charlie-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX05-C31 · Atelier CDN distinct

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX05-C32 · Modifier un argument de boot

Identifier le noyau par défaut et vérifier ses arguments avant de mettre à jour l’entrée assignée avec grubby. --update-kernel cible une entrée, --args ajoute la valeur requise. Lire /proc/cmdline après reboot et garder la valeur initiale pour la restauration.

Contrôle · Faire apparaître ex200.intent=ex05 dans l’entrée persistante du noyau de démarrage et dans la ligne noyau réellement utilisée après reboot. Conserver le défaut et le retour arrière approuvé. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX05-C33 · Profil réseau persistant

Comparer la MAC et l’interface au relevé VirtualBox avant d’éditer avec nmcli. Fixer manuellement deux adresses sans passerelle, never-default dans les deux familles et autoconnect. Comparer UUID actif et configuration, puis sonde depuis le pair.

Contrôle · Livrer le profil actif ex200-ex05 sur la seule carte inventoriée. Adresses 10.200.20.21/24 et fd52:4853:4100:20::21/64, configuration manuelle et autoconnect. Aucune passerelle ni route extérieure. Vérifier après reboot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX05-C34 · Activation durable de SSH

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Rendre sshd.service actif et activé au boot d’exam01. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX05-C35 · Disponibilité SSH du pair

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis server02, vérifier l’arrivée d’une bannière SSH d’exam01 sur IPv4 et IPv6, y compris au nouveau boot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX05-C36 · Cycle d’un compte local

Contrôler la disponibilité du nom et de l’UID via getent. useradd -u -s -m crée l’identité affectée. Retirer seulement l’ancien compte expressément préparé, après examen des fichiers et processus qu’il détient.

Contrôle · Livrer operator05 UID 46015, shell /bin/bash et home /home/operator05. Retirer obsolete-05 et préserver les autres comptes. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX05-C37 · Groupe d’équipe

Créer le groupe avec groupadd -g, puis ajouter un membre avec usermod -aG. -a préserve les autres groupes. Vérifier getent group avant et après.

Contrôle · Livrer atelier05 de GID 46105, avec operator05 comme seul membre supplémentaire déclaré de ce groupe local. Préserver les autres groupes. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX05-C38 · Ouverture Web dédiée

Rattacher la carte interne à la zone prévue. Ajouter seulement le port TCP demandé et appliquer sa version permanente. Contrôler les deux vues, l’écoute réelle et la provenance des autres règles.

Contrôle · Dans la zone ex200-ex05 de la seule carte interne, rendre le port TCP 18205 autorisé en runtime et permanent. Conserver le filtrage SSH du jeu s’il est évalué et préserver les autres zones. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX05-C39 · Accès SSH par clé

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis server02, atteindre exam-candidate avec la clé d’exercice approuvée et l’empreinte hôte vérifiée en console. Une autre clé doit être refusée sans repli vers le mot de passe, dans les deux familles. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX05-C40 · Identifier les types

Comparer le domaine du processus avec ps -eZ et le type du fichier avec ls -Z. Rechercher la règle de chemin, définir l’exception persistante de ce dossier si nécessaire, puis appliquer restorecon. Rejouer matchpathcon et la vraie requête.

Contrôle · Identifier le domaine httpd_t du véritable Apache et le type httpd_sys_content_t du fichier /srv/ex200-ex05-web/probe.txt. Conserver l’association au processus et au fichier du jeu. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX05-C41 · Port Apache confiné

Choisir le port libre prévu, observer le refus de liaison puis étiqueter localement le port TCP avec http_port_t. Vérifier la syntaxe Apache, la réponse depuis le pair et le maintien de la politique enforcing.

Contrôle · Publier /probe.txt sur le port TCP 18205 d’exam01 avec le vrai Apache en enforcing. Associer localement ce port à http_port_t. La réponse attendue est « EX05 web » suivie d’un saut de ligne et doit survivre au reboot. [Projet P24](../../../projects/P24-selinux-web-server/README.md)

## Grille de révision

| Critère | Objectif | Projet |
| --- | --- | --- |
| EX05-C01 | D01.01 | P01 |
| EX05-C02 | D01.04 | P03 |
| EX05-C03 | D01.06 | P03 |
| EX05-C04 | D01.08 | P01 |
| EX05-C05 | D01.10 | P05 |
| EX05-C06 | D02.01 | P07 |
| EX05-C07 | D02.03 | P08 |
| EX05-C08 | D03.01 | P09 |
| EX05-C09 | D03.03 | P09 |
| EX05-C10 | D04.01 | P14 |
| EX05-C11 | D04.04 | P11 |
| EX05-C12 | D04.06 | P11 |
| EX05-C13 | D04.08 | P13 |
| EX05-C14 | D04.10 | P03 |
| EX05-C15 | D05.01 | P17 |
| EX05-C16 | D05.01 | P17 |
| EX05-C17 | D05.03 | P18 |
| EX05-C18 | D05.03 | P18 |
| EX05-C19 | D05.05 | P19 |
| EX05-C20 | D06.01 | P17 |
| EX05-C21 | D06.01 | P17 |
| EX05-C22 | D06.03 | P20 |
| EX05-C23 | D06.05 | P05 |
| EX05-C24 | D06.05 | P05 |
| EX05-C25 | D07.01 | P15 |
| EX05-C26 | D07.01 | P15 |
| EX05-C27 | D07.01 | P15 |
| EX05-C28 | D07.03 | P14 |
| EX05-C29 | D07.05 | P07 |
| EX05-C30 | D07.05 | P07 |
| EX05-C31 | D07.05 | P07 |
| EX05-C32 | D07.06 | P14 |
| EX05-C33 | D08.01 | P21 |
| EX05-C34 | D08.03 | P21 |
| EX05-C35 | D08.03 | P21 |
| EX05-C36 | D09.01 | P04 |
| EX05-C37 | D09.03 | P04 |
| EX05-C38 | D10.01 | P22 |
| EX05-C39 | D10.03 | P22 |
| EX05-C40 | D10.05 | P23 |
| EX05-C41 | D10.07 | P24 |
