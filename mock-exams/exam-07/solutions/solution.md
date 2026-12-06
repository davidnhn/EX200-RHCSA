# Corrigé raisonné · EX07

Reprise de la plateforme Cuivre. Réserver 18 minutes au plan, 117 à l’exécution et le reste aux preuves et vérifications.
Repérer dès la lecture les gestes manuels et les dépendances. Confirmer les états courants à la remise, puis vérifier les résultats persistants au reboot de contrôle.

[Méthodes, options, vérifications et diagnostics](../../solution-reference.md)

## EX07-C01 · Trace de session

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Dans /var/lib/ex200-work/EX07, créer shell.txt contenant une seule ligne « EX07 session ». Le fichier se termine par un saut de ligne. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX07-C02 · Extraire les incidents

Avec grep, la chaîne citée « ERROR » doit désigner le champ voulu, pas une sous-chaîne d’un message. Préserver ordre et octets, puis comparer le résultat à une lecture indépendante de la source.

Contrôle · Écrire dans /var/lib/ex200-work/EX07/errors.txt les lignes de /srv/ex200-exam-input/EX07/events.log dont le niveau est ERROR, dans l’ordre et sans modification. Les champs sont séparés par un espace. [Projet P02](../../../projects/P02-log-analysis/README.md)

## EX07-C03 · Changer de compte

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Depuis la console multi-utilisateur, passer au compte operator07 dans une session de ce compte et montrer l’UID, le groupe principal et le dossier personnel utilisés. L’observateur consigne le passage. Effectuer ce passage après la création du compte demandée par la tâche Identités. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX07-C04 · Réorganiser la livraison

Examiner les chemins avec ls et stat. Employer mv -- SOURCE DESTINATION après contrôle que la destination est libre, puis comparer son contenu au témoin. -- met fin à l’interprétation des options.

Contrôle · Déplacer /var/lib/ex200-work/EX07/incoming.txt vers /var/lib/ex200-work/EX07/outgoing.txt, sans écraser d’autres données ni changer son contenu. Le chemin de départ doit disparaître. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX07-C05 · Appliquer des permissions

Appliquer le mode sur le chemin précis avec chmod. Le bit 2 des milliers sur un répertoire conserve le groupe des nouvelles entrées. Contrôler aussi le groupe numérique par stat et tester sous les deux identités.

Contrôle · Rendre /var/lib/ex200-work/EX07/access.txt lisible et inscriptible par son propriétaire, lisible par son groupe et inaccessible aux autres. Le mode final du fichier est 0640. [Projet P05](../../../projects/P05-permissions/README.md)

## EX07-C06 · Activer le dépôt RPM

Déclarer un identifiant unique dans /etc/yum.repos.d avec baseurl, enabled=1, gpgcheck=1, repo_gpgcheck=1 et clé approuvée. Vérifier le manifeste, le passage par cache vierge et l’historique de transaction.

Contrôle · Configurer ex200-ex07 dans /etc/yum.repos.d/EX07.repo, activé, URI http://10.200.20.10/lab/rpm/base, clé /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 vérifiée. Le paquet et les métadonnées doivent rester soumis aux signatures. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX07-C07 · Configurer la source Flatpak

Ajouter le remote à la portée système avec la clé publique contrôlée. Vérifier l’URL, le trousseau OSTree et les références disponibles, sans élargir la confiance.

Contrôle · Rendre le remote système ex200-ex07 accessible sur http://10.200.20.10/lab/flatpak/v1. Il doit utiliser uniquement la clé approuvée de l’exercice et garder la vérification des signatures. [Projet P08](../../../projects/P08-flatpak/README.md)

## EX07-C08 · Comparer un seuil

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX07/check.sh. Deux arguments décimaux non négatifs, mesure puis seuil. Écrire OK si la mesure atteint le seuil, LOW sinon, sur une ligne. Pour un appel invalide, code 64 et aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX07-C09 · Réutiliser une sortie système

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX07/lines.sh. Un argument désigne un fichier texte. Consommer le compte produit par une commande système et écrire seulement le nombre de caractères de nouvelle ligne suivi d’un saut de ligne. Pour un fichier absent ou une erreur de commande : code 64, stdout vide. [Projet P10](../../../projects/P10-admin-toolkit/README.md)

## EX07-C10 · Arrêt et démarrage ordonnés

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · En console, arrêter normalement exam01, constater l’arrêt côté VirtualBox, puis redémarrer. Relever les identités et démontrer deux boots distincts. Observer les activités transitoires avant cet arrêt. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX07-C11 · Récupération d’accès

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Sur un clone jetable et autorisé d’exam01, distinct de la tentative, regagner l’accès au compte fictif assigné par la console. Démontrer l’accès normal et SELinux enforcing après reprise, puis restaurer le clone. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX07-C12 · Modifier la priorité

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Porter le NI du worker CPU de la séance à 12 avant de l’arrêter. Relever l’identité du worker et la valeur effective pendant son exécution. [Projet P11](../../../projects/P11-process-performance/README.md)

## EX07-C13 · Retrouver un événement

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retrouver le message « EX07 diagnostic » de l’identifiant EX07-diag dans le boot courant. Montrer la priorité et l’horodatage au correcteur. [Projet P13](../../../projects/P13-system-logging/README.md)

## EX07-C14 · Service de statut

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Rendre ex200-ex07-status.service actif et joignable sur le port TCP 18407 d’exam01. GET /status.txt renvoie « EX07 status » suivi d’un saut de ligne. Démontrer un arrêt puis un démarrage observables. [Projet P12](../../../projects/P12-systemd-services/README.md)

## EX07-C15 · Partitionner GPT

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Sur les deux VDI qualifiés seulement, livrer les partitions GPT numérotées du plan de stockage. Vérifier type et alignement au Mio. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX07-C16 · Retirer la partition temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retirer une entrée temporaire vide de la séance et garder la preuve de son absence. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX07-C17 · Composer le groupe

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Le groupe ex200-ex07 contient exactement B1 et B2, tous deux inventoriés. Vérifier le groupe après reboot. [Projet P18](../../../projects/P18-lvm/README.md)

## EX07-C18 · Tracer l’ajout de B2

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Relever l’identité de B1 et B2 avant et après l’ajout de B2, ainsi que l’identité stable du groupe. [Projet P18](../../../projects/P18-lvm/README.md)

## EX07-C19 · Montage durable

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Monter le FS ext4 d’A1 par son UUID de FS sur /mnt/ex200-ex07-keep avec nodev,nosuid. Préserver les autres entrées fstab et établir ce montage sans intervention après reboot. [Projet P19](../../../projects/P19-mounts-swap/README.md)

## EX07-C20 · Monter trois formats

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Livrer A2 VFAT, A1 ext4 et A3 XFS. Utiliser les points /mnt/ex200-ex07-exchange, /mnt/ex200-ex07-keep et /mnt/ex200-ex07-data avec rw,nodev,nosuid. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX07-C21 · Tester le cycle de montage

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Observer une lecture, une écriture et un démontage contrôlé, puis remettre les montages de recette. [Projet P17](../../../projects/P17-disk-filesystems/README.md)

## EX07-C22 · Agrandir le LV et ext4

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Agrandir le LV work de ex200-ex07 à 1920 Mio et le FS ext4 jusqu’à sa capacité disponible. Conserver le témoin initial à /mnt/ex200-ex07-lv/witness.txt, monter avec nodev,nosuid et vérifier intégrité, taille et disponibilité après reboot. [Projet P18](../../../projects/P18-lvm/README.md)

## EX07-C23 · Travail ponctuel

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Planifier sous exam-candidate une seule écriture dans /var/lib/ex200-work/EX07/at.txt avec la ligne « EX07 at ». Présenter l’ID dans la file avant l’échéance puis l’événement réel après consommation. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX07-C24 · Cron récurrent

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Mettre en place sous exam-candidate une tâche cron toutes les minutes écrivant « EX07 cron » dans /var/lib/ex200-work/EX07/cron.txt. Corréler crontab, journal du lanceur et deux occurrences. Observer au boot suivant. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX07-C25 · Timer systemd

Associer timer et service du même nom. OnCalendar fixe les échéances et une unité .timer activée persiste. Comparer la prochaine occurrence et le journal du service, puis répéter après reboot.

Contrôle · Rendre ex200-ex07-report.timer actif et activé au boot, avec un service homonyme qui produit « EX07 timer » dans le journal. Prévoir une occurrence chaque minute UTC à la seconde 17. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX07-C26 · Choisir la cible durable

Lire systemctl get-default avant de modifier. set-default change le prochain démarrage et le redémarrage ordinaire doit atteindre la cible. La console et le snapshot restent disponibles.

Contrôle · Régler multi-user.target comme cible par défaut. Prouver son état déclaré et atteindre cette cible après un vrai démarrage normal. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX07-C27 · Transaction depuis fichiers

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Installer localement ex200-charlie-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX07-C28 · Mise à jour signée

Interroger RPM pour comparer Name, Version et Release. Vérifier la clé et effectuer la transaction complète avec DNF depuis les seules sources approuvées. Relire les dépendances, la valeur finale et dnf history.

Contrôle · Mettre à jour ex200-charlie-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX07-C29 · Atelier CDN distinct

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX07-C30 · Profil réseau persistant

Comparer la MAC et l’interface au relevé VirtualBox avant d’éditer avec nmcli. Fixer manuellement deux adresses sans passerelle, never-default dans les deux familles et autoconnect. Comparer UUID actif et configuration, puis sonde depuis le pair.

Contrôle · Livrer le profil actif ex200-ex07 sur la seule carte inventoriée. Adresses 10.200.20.21/24 et fd52:4853:4100:20::21/64, configuration manuelle et autoconnect. Aucune passerelle ni route extérieure. Vérifier après reboot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX07-C31 · Filtrage des deux sources

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Le port SSH 22 d’exam01 accepte server02 et refuse infra01 en IPv4 et IPv6. Confronter les décisions à la route source, au vrai service et à la règle effective de firewalld. Rejouer après reboot. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX07-C32 · Cycle d’un compte local

Contrôler la disponibilité du nom et de l’UID via getent. useradd -u -s -m crée l’identité affectée. Retirer seulement l’ancien compte expressément préparé, après examen des fichiers et processus qu’il détient.

Contrôle · Livrer operator07 UID 46017, shell /bin/bash et home /home/operator07. Retirer obsolete-07 et préserver les autres comptes. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX07-C33 · Délégation ciblée

Éditer une règle dédiée via visudo -f. Désigner commande absolue et arguments exacts. Vérifier visudo -c et sudo -l -U COMPTE sur commande positive et négative.

Contrôle · Permettre à operator07 de consulter avec sudo « /usr/bin/systemctl status sshd.service ». L’exécution de /usr/bin/id sous sudo doit être refusée. Préserver les délégations existantes. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX07-C34 · Masque de création

Configurer umask 027 pour l’identité prévue lors d’une vraie session de connexion. Comparer un fichier et un répertoire nouvellement créés. Les objets préexistants gardent leur mode.

Contrôle · Dans une nouvelle session de connexion exam-candidate, le masque par défaut est 0027. Vérifier l’effet sur un nouveau fichier et un nouveau répertoire sans toucher aux modes existants. [Projet P05](../../../projects/P05-permissions/README.md)

## EX07-C35 · Accès SSH par clé

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis server02, atteindre exam-candidate avec la clé d’exercice approuvée et l’empreinte hôte vérifiée en console. Une autre clé doit être refusée sans repli vers le mot de passe, dans les deux familles. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX07-C36 · Identifier les types

Comparer le domaine du processus avec ps -eZ et le type du fichier avec ls -Z. Rechercher la règle de chemin, définir l’exception persistante de ce dossier si nécessaire, puis appliquer restorecon. Rejouer matchpathcon et la vraie requête.

Contrôle · Identifier le domaine httpd_t du véritable Apache et le type httpd_sys_content_t du fichier /srv/ex200-ex07-web/probe.txt. Conserver l’association au processus et au fichier du jeu. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX07-C37 · Relais inverse restreint

Confronter le backend direct et le relais. Après le refus name_connect attribué au vrai processus et à l’instant, tester httpd_can_network_relay puis sa persistance. Contrôler la portée, la réponse et le maintien de l’autre refus.

Contrôle · Le chemin /relay/probe.txt du port 18207 doit relayer exclusivement le témoin « EX07 backend » d’infra01. Rendre persistant le booléen de relais ciblé. Garder la permission générale de connexion à off et /holdback.txt inaccessible (HTTP 403). [Projet P24](../../../projects/P24-selinux-web-server/README.md)

## Grille de révision

| Critère | Objectif | Projet |
| --- | --- | --- |
| EX07-C01 | D01.01 | P01 |
| EX07-C02 | D01.03 | P02 |
| EX07-C03 | D01.05 | P04 |
| EX07-C04 | D01.08 | P01 |
| EX07-C05 | D01.10 | P05 |
| EX07-C06 | D02.01 | P07 |
| EX07-C07 | D02.03 | P08 |
| EX07-C08 | D03.01 | P09 |
| EX07-C09 | D03.04 | P10 |
| EX07-C10 | D04.01 | P14 |
| EX07-C11 | D04.03 | P14 |
| EX07-C12 | D04.05 | P11 |
| EX07-C13 | D04.07 | P13 |
| EX07-C14 | D04.09 | P12 |
| EX07-C15 | D05.01 | P17 |
| EX07-C16 | D05.01 | P17 |
| EX07-C17 | D05.03 | P18 |
| EX07-C18 | D05.03 | P18 |
| EX07-C19 | D05.05 | P19 |
| EX07-C20 | D06.01 | P17 |
| EX07-C21 | D06.01 | P17 |
| EX07-C22 | D06.04 | P18 |
| EX07-C23 | D07.01 | P15 |
| EX07-C24 | D07.01 | P15 |
| EX07-C25 | D07.01 | P15 |
| EX07-C26 | D07.03 | P14 |
| EX07-C27 | D07.05 | P07 |
| EX07-C28 | D07.05 | P07 |
| EX07-C29 | D07.05 | P07 |
| EX07-C30 | D08.01 | P21 |
| EX07-C31 | D08.04 | P22 |
| EX07-C32 | D09.01 | P04 |
| EX07-C33 | D09.04 | P04 |
| EX07-C34 | D10.02 | P05 |
| EX07-C35 | D10.03 | P22 |
| EX07-C36 | D10.05 | P23 |
| EX07-C37 | D10.08 | P24 |
