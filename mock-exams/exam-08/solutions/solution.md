# Corrigé raisonné · EX08

Passation du site Dune. Réserver 18 minutes au plan, 117 à l’exécution et le reste aux preuves et vérifications.
Repérer dès la lecture les gestes manuels et les dépendances. Confirmer les états courants à la remise, puis vérifier les résultats persistants au reboot de contrôle.

[Méthodes, options, vérifications et diagnostics](../../solution-reference.md)

## EX08-C01 · Capturer un flux

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Enregistrer la sortie standard correspondant au contenu intégral de /srv/ex200-exam-input/EX08/source.txt dans /var/lib/ex200-work/EX08/redirected.txt. Préserver les octets et laisser la source en place. [Projet P02](../../../projects/P02-log-analysis/README.md)

## EX08-C02 · Session distante

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Ouvrir une vraie session depuis server02 vers exam01 avec le compte exam-candidate. Confirmer l’empreinte hôte sur la console avant l’accès. Présenter le nom et l’UID obtenus. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX08-C03 · Transmettre une archive

Avec tar, -c crée, -f nomme l’archive, -z sélectionne gzip et -j bzip2. -C rend les noms relatifs au dossier source. Relire le catalogue par -t et vérifier les octets sans extraire sur un emplacement existant.

Contrôle · Créer /var/lib/ex200-work/EX08/backup.tar.bz2 en compression bzip2. L’archive contient exactement source.txt et events.log de /srv/ex200-exam-input/EX08, par leur nom simple et avec leurs octets intacts. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX08-C04 · Éditer un fichier

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Créer /var/lib/ex200-work/EX08/notice.txt avec la ligne « EX08 admissible » et un saut de ligne final. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX08-C05 · Créer les liens

ln crée un autre nom du même inode. ln -s crée une référence textuelle, ici relative au dossier. Comparer stat et readlink séparément.

Contrôle · Dans /var/lib/ex200-work/EX08, conserver links-source.txt. Créer links-hard comme lien physique vers ce fichier et links-symbolic comme lien symbolique relatif ciblant exactement links-source.txt. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX08-C06 · Consulter la documentation locale

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retrouver hors ligne une référence pertinente dans man, info et /usr/share/doc. Expliquer une option de vérification de fichier et démontrer son effet dans la séance. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX08-C07 · Gérer le paquet d’exercice

Interroger RPM pour comparer Name, Version et Release. Vérifier la clé et effectuer la transaction complète avec DNF depuis les seules sources approuvées. Relire les dépendances, la valeur finale et dnf history.

Contrôle · Installer le paquet ex200-charlie-agent en version 1.0-1 depuis les sources signées de la séance et retirer l’ancien composant ex200-charlie-obsolete s’il est présent. Conserver les dépendances requises. [Projet P06](../../../projects/P06-rpm-package-administration/README.md)

## EX08-C08 · Déployer une application Flatpak

Interroger l’ID et la portée. Installer depuis le remote approuvé, vérifier le runtime, lancer la CLI d’exercice puis retirer seulement l’application de contrôle.

Contrôle · Rendre org.example.Ex200.Checklist et son runtime disponibles dans la portée système. Retirer org.example.Ex200.Inventory de cette portée et observer un lancement de l’application conservée. [Projet P08](../../../projects/P08-flatpak/README.md)

## EX08-C09 · Parcourir des valeurs

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX08/sum.sh. Un argument désigne un fichier d’entiers décimaux non négatifs, un par ligne. Écrire la somme sur une ligne, y compris si la dernière ligne est sans saut final. Entrée invalide ou absente : code 64, aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX08-C10 · Préserver les arguments

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX08/enumerate.sh. Pour au moins un argument, écrire chaque argument sans changer ses espaces, sous la forme numéro:valeur, un par ligne à partir de 1. Sans argument, code 64 et aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX08-C11 · Cible de démarrage ponctuelle

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Depuis la console, démontrer un démarrage ponctuel en rescue.target puis un retour à la cible normale. Conserver le défaut déclaré avant et après. Utiliser uniquement le snapshot dédié. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX08-C12 · Identifier et arrêter la charge

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Dans le compte ordinaire, identifier et arrêter le seul worker borné que l’observateur a lancé. Relever PID, UID, tick et consommation. Prouver la présence du worker témoin. [Projet P11](../../../projects/P11-process-performance/README.md)

## EX08-C13 · Appliquer un profil TuneD

Comparer tuned-adm active, les profils disponibles, la configuration retenue et tuned-adm verify. Conserver et restaurer le profil initial au besoin.

Contrôle · Appliquer virtual-guest et vérifier ses réglages sur l’invité. Le profil doit être en vigueur après redémarrage. [Projet P11](../../../projects/P11-process-performance/README.md)

## EX08-C14 · Conserver un journal

Filtrer sur boot et identifiant précis. logger -t identifie le témoin. Pour la persistance, reconnaître le mode journald, régler uniquement le drop-in du jeu, puis vérifier le marqueur de l’ancien boot après un vrai reboot.

Contrôle · Rendre le journal persistant, enregistrer le témoin « EX08 cycle » sous EX08-cycle avant de remettre le sujet. Le même événement doit rester visible dans le boot précédent après redémarrage, sans le réémettre. [Projet P13](../../../projects/P13-system-logging/README.md)

## EX08-C15 · Transférer sur le pair

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis exam01, transférer /srv/ex200-exam-input/EX08/source.txt vers le compte apprenant sur server02 sous le nom EX08-received.txt. Confirmer l’empreinte SSH indépendamment et obtenir sur le pair le même SHA-256 que l’original. [Projet P03](../../../projects/P03-backup-transfers/README.md)

## EX08-C16 · Gérer les PV

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Les partitions B1 et B2 désignées sont deux PV avec identités distinctes. [Projet P18](../../../projects/P18-lvm/README.md)

## EX08-C17 · Créer et retirer un PV temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Lors d’un essai séparé du snapshot, créer et retirer le PV temporaire B3 vide hors VG, puis démontrer l’absence de signature du PV retiré. [Projet P18](../../../projects/P18-lvm/README.md)

## EX08-C18 · Gérer les LV

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Dans ex200-ex08, livrer le LV linéaire work de 2048 Mio. [Projet P18](../../../projects/P18-lvm/README.md)

## EX08-C19 · Créer et retirer un LV temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Démontrer la création et la suppression d’un LV temporaire vide du même groupe sans toucher aux volumes utilisés. [Projet P18](../../../projects/P18-lvm/README.md)

## EX08-C20 · Ajout non destructif et swap

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Ajouter la swap sur A4 et la retrouver active après redémarrage. Vérifier le témoin de A1 sous /mnt/ex200-ex08-keep. L’état de référence du témoin doit rester inchangé au fil des ajouts. [Projet P19](../../../projects/P19-mounts-swap/README.md)

## EX08-C21 · Accéder à un export NFS

Comparer la source réelle et la version de protocole. Pour une carte indirecte, vérifier master, racine et clé, puis déclencher depuis l’identité autorisée. Un montage hard peut rester bloqué au noyau, utiliser la console et rétablir la source.

Contrôle · Monter 10.200.20.10:/srv/ex200-nfs/ex08 sur /mnt/ex200-ex08-nfs en NFSv4.2, hard,nodev,nosuid. Lire le témoin « EX08 export ». Observer le démontage, puis restaurer la vue pour la correction. [Projet P20](../../../projects/P20-nfs-autofs/README.md)

## EX08-C22 · Automonter l’export

Comparer la source réelle et la version de protocole. Pour une carte indirecte, vérifier master, racine et clé, puis déclencher depuis l’identité autorisée. Un montage hard peut rester bloqué au noyau, utiliser la console et rétablir la source.

Contrôle · Rendre l’export 10.200.20.10:/srv/ex200-nfs/ex08 disponible par une carte indirecte sous /mnt/ex200-ex08-auto/share, en NFSv4.2, hard,nodev,nosuid. Observer le déclenchement et l’expiration, puis un nouvel accès au témoin. Rejouer après reboot. Configurer le délai d’expiration de la carte à 30 secondes. [Projet P20](../../../projects/P20-nfs-autofs/README.md)

## EX08-C23 · Rétablir l’accès d’équipe

Appliquer le mode sur le chemin précis avec chmod. Le bit 2 des milliers sur un répertoire conserve le groupe des nouvelles entrées. Contrôler aussi le groupe numérique par stat et tester sous les deux identités.

Contrôle · Sous /var/lib/ex200-work/EX08, obtenir shared comme répertoire de groupe atelier08 (GID 46108) avec mode 2770. Un membre doit pouvoir écrire, un compte étranger doit être refusé. [Projet P05](../../../projects/P05-permissions/README.md)

## EX08-C24 · Confirmer l’accès effectif

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Un membre doit pouvoir écrire dans shared et un compte étranger doit être refusé. [Projet P05](../../../projects/P05-permissions/README.md)

## EX08-C25 · Unité de contrôle automatique

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Activer ex200-ex08-check.service au démarrage. Son exécution réussie produit /var/lib/ex200-work/EX08/ready.txt contenant « EX08 ready ». Arrêter et démarrer l’unité en séance puis confirmer l’effet après reboot. [Projet P12](../../../projects/P12-systemd-services/README.md)

## EX08-C26 · Synchroniser en réseau isolé

Configurer une seule source persistante vers infra01 avec iburst. Vérifier chronyc sources, l’état de sélection, tracking et le stratum avant et après reboot. La référence de lab est indépendante d’UTC.

Contrôle · Configurer Chrony pour sélectionner 10.200.20.10, référence de lab de stratum 10. Le client doit être synchronisé en stratum 11 et l’échantillon récent après reboot. [Projet P16](../../../projects/P16-time-synchronization/README.md)

## EX08-C27 · Transaction depuis fichiers

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Installer localement ex200-alpha-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX08-C28 · Mise à jour signée

Interroger RPM pour comparer Name, Version et Release. Vérifier la clé et effectuer la transaction complète avec DNF depuis les seules sources approuvées. Relire les dépendances, la valeur finale et dnf history.

Contrôle · Mettre à jour ex200-alpha-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. Relever l’identifiant DNF et l’origine ex200-ex08-updates. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX08-C29 · Atelier CDN distinct

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX08-C30 · Modifier un argument de boot

Identifier le noyau par défaut et vérifier ses arguments avant de mettre à jour l’entrée assignée avec grubby. --update-kernel cible une entrée, --args ajoute la valeur requise. Lire /proc/cmdline après reboot et garder la valeur initiale pour la restauration.

Contrôle · Faire apparaître ex200.intent=ex08 dans l’entrée persistante du noyau de démarrage et dans la ligne noyau réellement utilisée après reboot. Conserver le défaut et le retour arrière approuvé. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX08-C31 · Résolution du nom

Distinguer hostnamectl, accès NSS et réponse du DNS. Tester A et AAAA via le résolveur configuré et explicitement sur infra01. Une ligne /etc/hosts peut masquer un défaut. Conserver l’autorité du profil NetworkManager.

Contrôle · Configurer le nom statique ex08.lab.test. Le DNS d’infra01, le résolveur configuré et NSS doivent renvoyer les adresses de l’examen. Aucune entrée locale ne doit masquer ce nom. Observer après reboot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX08-C32 · Activation durable de SSH

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Rendre sshd.service actif et activé au boot d’exam01. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX08-C33 · Disponibilité SSH du pair

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Depuis server02, vérifier l’arrivée d’une bannière SSH d’exam01 sur IPv4 et IPv6, y compris au nouveau boot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX08-C34 · Vieillissement de mot de passe

Configurer le mot de passe par saisie interactive. chage -m 1 -M 60 -W 7 fixe minimum, maximum et avertissement. Vérifier par chage -l sans afficher /etc/shadow ni hash.

Contrôle · Sous le compte operator08, configurer un mot de passe de séance actif, minimum 1 jour, maximum 60 et avertissement 7. Le secret reste privé. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX08-C35 · Groupe d’équipe

Créer le groupe avec groupadd -g, puis ajouter un membre avec usermod -aG. -a préserve les autres groupes. Vérifier getent group avant et après.

Contrôle · Livrer atelier08 de GID 46108, avec operator08 comme seul membre supplémentaire déclaré de ce groupe local. Préserver les autres groupes. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX08-C36 · Ouverture Web dédiée

Rattacher la carte interne à la zone prévue. Ajouter seulement le port TCP demandé et appliquer sa version permanente. Contrôler les deux vues, l’écoute réelle et la provenance des autres règles.

Contrôle · Dans la zone ex200-ex08 de la seule carte interne, rendre le port TCP 18208 autorisé en runtime et permanent. Conserver le filtrage SSH du jeu s’il est évalué et préserver les autres zones. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX08-C37 · Enforcing et permissive

Sur l’invité de lab identifié et isolé, vérifier le mode déclaré et le mode réel. Toute observation permissive est brève, en console et avec retour immédiat à enforcing.

Contrôle · Observer le passage contrôlé au mode permissif et le retour immédiat à enforcing sur le snapshot autorisé. Le mode courant et la configuration pour le prochain boot doivent être enforcing. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX08-C38 · Restaurer le contexte de chemin

Comparer le domaine du processus avec ps -eZ et le type du fichier avec ls -Z. Rechercher la règle de chemin, définir l’exception persistante de ce dossier si nécessaire, puis appliquer restorecon. Rejouer matchpathcon et la vraie requête.

Contrôle · Rétablir le contexte httpd_sys_content_t attendu de /srv/ex200-ex08-web/probe.txt. La politique effective de chemin et le type réel doivent coïncider aussi après reboot. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX08-C39 · Port Apache confiné

Choisir le port libre prévu, observer le refus de liaison puis étiqueter localement le port TCP avec http_port_t. Vérifier la syntaxe Apache, la réponse depuis le pair et le maintien de la politique enforcing.

Contrôle · Publier /probe.txt sur le port TCP 18208 d’exam01 avec le vrai Apache en enforcing. Associer localement ce port à http_port_t. La réponse attendue est « EX08 web » suivie d’un saut de ligne et doit survivre au reboot. [Projet P24](../../../projects/P24-selinux-web-server/README.md)

## EX08-C40 · Observer le mode permissif transitoire

Identifier le snapshot et garder la console. Lire getenforce, puis effectuer le passage temporaire sous le regard de l’évaluateur. Utiliser setenforce 0 pour le mode courant permissif et setenforce 1 pour reprendre enforcing. Le fichier /etc/selinux/config fixe le défaut du prochain boot. Observer le résultat du service seulement après le retour à enforcing. [Recette P23](../../../projects/P23-selinux-fundamentals/03-guided-lab.md)

## Grille de révision

| Critère | Objectif | Projet |
| --- | --- | --- |
| EX08-C01 | D01.02 | P02 |
| EX08-C02 | D01.04 | P03 |
| EX08-C03 | D01.06 | P03 |
| EX08-C04 | D01.07 | P01 |
| EX08-C05 | D01.09 | P01 |
| EX08-C06 | D01.11 | P01 |
| EX08-C07 | D02.02 | P06 |
| EX08-C08 | D02.04 | P08 |
| EX08-C09 | D03.02 | P09 |
| EX08-C10 | D03.03 | P09 |
| EX08-C11 | D04.02 | P14 |
| EX08-C12 | D04.04 | P11 |
| EX08-C13 | D04.06 | P11 |
| EX08-C14 | D04.08 | P13 |
| EX08-C15 | D04.10 | P03 |
| EX08-C16 | D05.02 | P18 |
| EX08-C17 | D05.02 | P18 |
| EX08-C18 | D05.04 | P18 |
| EX08-C19 | D05.04 | P18 |
| EX08-C20 | D05.06 | P19 |
| EX08-C21 | D06.02 | P20 |
| EX08-C22 | D06.03 | P20 |
| EX08-C23 | D06.05 | P05 |
| EX08-C24 | D06.05 | P05 |
| EX08-C25 | D07.02 | P12 |
| EX08-C26 | D07.04 | P16 |
| EX08-C27 | D07.05 | P07 |
| EX08-C28 | D07.05 | P07 |
| EX08-C29 | D07.05 | P07 |
| EX08-C30 | D07.06 | P14 |
| EX08-C31 | D08.02 | P21 |
| EX08-C32 | D08.03 | P21 |
| EX08-C33 | D08.03 | P21 |
| EX08-C34 | D09.02 | P04 |
| EX08-C35 | D09.03 | P04 |
| EX08-C36 | D10.01 | P22 |
| EX08-C37 | D10.04 | P23 |
| EX08-C38 | D10.06 | P23 |
| EX08-C39 | D10.07 | P24 |
| EX08-C40 | D10.04 | P23 |

## Mise en œuvre et contrôles

Les exemples partent de la VM et du snapshot du sujet. Exécuter les tâches utilisateur sous le compte ordinaire. Le prévol de stockage précède toute mutation. Renseigner les variables du sujet depuis les données et consoles approuvées.

[Programmes Bash, unités et opérations de stockage détaillés](../../solution-reference.md)

### Recette EX08-C01 · Capturer un flux

La redirection du shell écrit le fichier. Relire les octets et le saut final.

~~~bash
cat -- /srv/ex200-exam-input/EX08/source.txt > /var/lib/ex200-work/EX08/redirected.txt
cmp -- /srv/ex200-exam-input/EX08/source.txt /var/lib/ex200-work/EX08/redirected.txt
~~~

### Recette EX08-C02 · Session distante

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX08-C03 · Transmettre une archive

Changer de répertoire avec -C, conserver les noms simples. -c crée, -z ou -j compressent et -f désigne le fichier.

~~~bash
tar -cjf /var/lib/ex200-work/EX08/backup.tar.bz2 -C /srv/ex200-exam-input/EX08 source.txt events.log
tar -tf /var/lib/ex200-work/EX08/backup.tar.bz2
tar -xOf /var/lib/ex200-work/EX08/backup.tar.bz2 source.txt | cmp - /srv/ex200-exam-input/EX08/source.txt
~~~

### Recette EX08-C04 · Éditer un fichier

La redirection du shell écrit le fichier. Relire les octets et le saut final.

~~~bash
printf '%s\n' 'EX08 admissible' > /var/lib/ex200-work/EX08/notice.txt
cat -- /var/lib/ex200-work/EX08/notice.txt
~~~

### Recette EX08-C05 · Créer les liens

L’inode est partagé par le lien dur. La cible du lien symbolique est relative à son propre répertoire.

~~~bash
cd -- /var/lib/ex200-work/EX08
ln -- links-source.txt links-hard
ln -s -- links-source.txt links-symbolic
stat -c '%d:%i %h' -- links-source.txt links-hard
readlink -- links-symbolic
~~~

### Recette EX08-C06 · Consulter la documentation locale

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX08-C07 · Gérer le paquet d’exercice

Définir rpm_dir pour les fichiers originaux. Relire l’historique pour associer source, version et identifiant à la transaction.

~~~bash
rpm -K "$rpm_dir/ex200-charlie-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-charlie-common-1.0-1.noarch.rpm"
sudo dnf --disablerepo='*' install "$rpm_dir/ex200-charlie-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-charlie-common-1.0-1.noarch.rpm"
sudo dnf remove ex200-charlie-obsolete
rpm -q ex200-charlie-agent ex200-charlie-common
rpm -V ex200-charlie-agent ex200-charlie-common
sudo dnf history list
test -n "$transaction_id" && sudo dnf history info "$transaction_id"
~~~

### Recette EX08-C08 · Déployer une application Flatpak

Vérifier la portée et l’origine. Désinstaller seulement le témoin et lancer l’application en compte ordinaire.

~~~bash
sudo flatpak install --system ex200-ex08 org.example.Ex200.Checklist//stable
sudo flatpak uninstall --system org.example.Ex200.Inventory
flatpak info --system --show-origin --show-runtime org.example.Ex200.Checklist
flatpak run --system org.example.Ex200.Checklist
~~~

### Recette EX08-C09 · Parcourir des valeurs

Écrire sous le compte ordinaire à partir du programme complet D03.02 de la référence commune. Rejouer syntaxe, arité, cas limites et espaces.

~~~bash
bash -n -- /var/lib/ex200-work/EX08/sum.sh
test -r /var/lib/ex200-work/EX08/sum.sh
~~~

### Recette EX08-C10 · Préserver les arguments

Écrire sous le compte ordinaire à partir du programme complet D03.03 de la référence commune. Rejouer syntaxe, arité, cas limites et espaces.

~~~bash
bash -n -- /var/lib/ex200-work/EX08/enumerate.sh
test -r /var/lib/ex200-work/EX08/enumerate.sh
~~~

### Recette EX08-C11 · Cible de démarrage ponctuelle

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX08-C12 · Identifier et arrêter la charge

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX08-C13 · Appliquer un profil TuneD

Comparer profil actif, disponibilité et résultat de la vérification.

~~~bash
sudo systemctl enable --now tuned.service
tuned-adm list
sudo tuned-adm profile virtual-guest
tuned-adm active
sudo tuned-adm verify
~~~

### Recette EX08-C14 · Conserver un journal

Émettre le marqueur du boot initial une fois. Au second boot, relire la référence précisée par l’énoncé.

~~~bash
logger -t EX08-cycle -- 'EX08 cycle'
journalctl --list-boots
journalctl -b -1 -t EX08-cycle --no-pager
~~~

### Recette EX08-C15 · Transférer sur le pair

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX08-C16 · Gérer les PV

Pour pv, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX08-C17 · Créer et retirer un PV temporaire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX08-C18 · Gérer les LV

Pour lv, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
sudo lvs -o lv_name,lv_uuid,lv_size,devices ex200-ex08
~~~

### Recette EX08-C19 · Créer et retirer un LV temporaire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX08-C20 · Ajout non destructif et swap

Pour swap, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX08-C21 · Accéder à un export NFS

Ajouter la ligne à fstab. _netdev ordonne le montage après le réseau. Confirmer le point précis avant et après reboot.

~~~bash
# 10.200.20.10:/srv/ex200-nfs/ex08 /mnt/ex200-ex08-nfs nfs vers=4.2,hard,nodev,nosuid,_netdev 0 0
sudo findmnt --verify
sudo systemctl daemon-reload
sudo mount -- /mnt/ex200-ex08-nfs
cat -- /mnt/ex200-ex08-nfs/witness.txt
~~~

### Recette EX08-C22 · Automonter l’export

Installer les deux cartes en root:root, 0644. Observer sans parcourir le répertoire, puis lire, attendre l’expiration et relire.

~~~bash
# /etc/auto.master.d/ex08.autofs
# /mnt/ex200-ex08-auto /etc/auto.ex08 --timeout=30
# /etc/auto.ex08
# share -fstype=nfs,vers=4.2,hard,nodev,nosuid 10.200.20.10:/srv/ex200-nfs/ex08
sudo systemctl enable --now autofs.service
sudo systemctl reload autofs.service
findmnt -t nfs,nfs4
cat -- /mnt/ex200-ex08-auto/share/witness.txt
# Fermer les accès, attendre la disparition dans findmnt et répéter la lecture.
~~~

### Recette EX08-C23 · Rétablir l’accès d’équipe

Le mode est octal. Le SGID d’un répertoire transmet le groupe. Vérifier la traversée des parents sous les deux identités.

~~~bash
install -d -m 2770 -- /var/lib/ex200-work/EX08/shared
sudo chgrp -- 46108 /var/lib/ex200-work/EX08/shared
chmod 2770 -- /var/lib/ex200-work/EX08/shared
stat -c '%a %U:%G %F' -- /var/lib/ex200-work/EX08/shared
~~~

### Recette EX08-C24 · Confirmer l’accès effectif

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX08-C25 · Unité de contrôle automatique

Installer l’unité du modèle commun, adapter son nom et vérifier sa syntaxe. Un oneshot sans RemainAfterExit peut revenir à inactive après succès.

~~~bash
sudo systemd-analyze verify /etc/systemd/system/ex200-ex08-check.service
sudo systemctl daemon-reload
sudo systemctl enable --now ex200-ex08-check.service
sudo journalctl -b -u ex200-ex08-check.service --no-pager
~~~

### Recette EX08-C26 · Synchroniser en réseau isolé

Déclarer server 10.200.20.10 iburst dans chrony.conf. Vérifier la sélection et la convergence.

~~~bash
sudo chronyd -p
sudo systemctl restart chronyd.service
chronyc -n sources -v
chronyc tracking
~~~

### Recette EX08-C27 · Transaction depuis fichiers

Définir rpm_dir pour les fichiers originaux. Relire l’historique pour associer source, version et identifiant à la transaction.

~~~bash
rpm -K "$rpm_dir/ex200-alpha-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-alpha-common-1.0-1.noarch.rpm"
sudo dnf --disablerepo='*' install "$rpm_dir/ex200-alpha-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-alpha-common-1.0-1.noarch.rpm"
rpm -q ex200-alpha-agent ex200-alpha-common
rpm -V ex200-alpha-agent ex200-alpha-common
sudo dnf history list
test -n "$transaction_id" && sudo dnf history info "$transaction_id"
~~~

### Recette EX08-C28 · Mise à jour signée

Définir rpm_dir pour les fichiers originaux. Relire l’historique pour associer source, version et identifiant à la transaction.

~~~bash
sudo dnf --disablerepo='*' --enablerepo=ex200-ex08-updates upgrade ex200-alpha-agent
rpm -q ex200-alpha-agent ex200-alpha-common
rpm -V ex200-alpha-agent ex200-alpha-common
sudo dnf history list
test -n "$transaction_id" && sudo dnf history info "$transaction_id"
~~~

### Recette EX08-C29 · Atelier CDN distinct

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX08-C30 · Modifier un argument de boot

Définir kernel par grubby et vérifier le snapshot avant le changement d’une seule entrée. Lire la dernière commande au démarrage suivant.

~~~bash
kernel=$(grubby --default-kernel)
sudo grubby --info="$kernel"
sudo grubby --update-kernel="$kernel" --args=ex200.intent=ex08
sudo grubby --info="$kernel"
cat /proc/cmdline
~~~

### Recette EX08-C31 · Résolution du nom

Définir profile avec le nom du profil actif. Vérifier NSS et chaque réponse directe du DNS d’infra01.

~~~bash
sudo hostnamectl set-hostname ex08.lab.test
nmcli con mod "$profile" ipv4.dns 10.200.20.10 ipv6.dns fd52:4853:4100:20::10
nmcli con up "$profile"
getent ahostsv4 ex08.lab.test
dig @10.200.20.10 ex08.lab.test A +short
dig @fd52:4853:4100:20::10 ex08.lab.test AAAA +short
~~~

### Recette EX08-C32 · Activation durable de SSH

Installer l’unité du modèle commun, adapter son nom et vérifier sa syntaxe. Un oneshot sans RemainAfterExit peut revenir à inactive après succès.

~~~bash
sudo sshd -t
sudo systemctl daemon-reload
sudo systemctl enable --now sshd.service
sudo journalctl -b -u sshd.service --no-pager
~~~

### Recette EX08-C33 · Disponibilité SSH du pair

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX08-C34 · Vieillissement de mot de passe

Saisir le mot de passe de lab interactivement. Observer uniquement l’âge et la politique.

~~~bash
sudo passwd operator08
sudo chage -m 1 -M 60 -W 7 operator08
sudo chage -l operator08
~~~

### Recette EX08-C35 · Groupe d’équipe

Créer le GID annoncé et ajouter à la liste existante via -aG. Ouvrir une nouvelle session avant la mesure.

~~~bash
sudo groupadd -g 46108 atelier08
sudo usermod -aG atelier08 operator08
id -Gn operator08
~~~

### Recette EX08-C36 · Ouverture Web dédiée

Confirmer la zone du profil. La commande sans --permanent modifie l’état courant. Le second appel prépare le boot suivant.

~~~bash
sudo firewall-cmd --zone=ex200-ex08 --add-port=18208/tcp
sudo firewall-cmd --permanent --zone=ex200-ex08 --add-port=18208/tcp
sudo firewall-cmd --get-active-zones
~~~

### Recette EX08-C37 · Enforcing et permissive

Relever le mode courant et la valeur déclarée. Le passage permissif est réservé à la console isolée en présence de l’évaluateur.

~~~bash
getenforce
grep -E '^SELINUX=' /etc/selinux/config
sudo setenforce 1
sestatus
~~~

### Recette EX08-C38 · Restaurer le contexte de chemin

Comparer règle de chemin, processus et type réel. Corriger le type durable si la règle n’existe pas et appliquer restorecon.

~~~bash
ls -Zd -- /srv/ex200-ex08-web/probe.txt
matchpathcon /srv/ex200-ex08-web/probe.txt
ps -eZ | grep httpd_t
sudo restorecon -v -- /srv/ex200-ex08-web/probe.txt
~~~

### Recette EX08-C39 · Port Apache confiné

Vérifier les associations existantes avant d’ajouter une politique et garder le mode enforcing. Comparer les requêtes positives et le refus témoin.

~~~bash
sudo semanage port -a -t http_port_t -p tcp 18208
sudo httpd -t
sudo systemctl reload httpd.service
getenforce
curl --noproxy '*' -i http://10.200.20.21:18208/probe.txt
~~~

### Recette EX08-C40 · Observer le mode permissif transitoire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.
