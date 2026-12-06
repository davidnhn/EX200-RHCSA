# EX05 — Nouveau serveur Amarante

Un nouveau serveur doit accueillir les équipes Amarante. Mettre en service les accès, les volumes et le portail sur la nouvelle machine.

**180 minutes · 300 points.** Travailler manuellement sur la cible attribuée. [Topologie du candidat](topology.md)

Entrées /srv/ex200-exam-input/EX05, travaux /var/lib/ex200-work/EX05. Utiliser la documentation locale. Remettre le sujet avant le reboot de contrôle, hormis les gestes de démarrage demandés pendant l’épreuve. Préparer les observations intermédiaires avec l’évaluateur. La persistance est vérifiée sans intervention.

## Plan de stockage approuvé

Les deux VDI de 8 Gio sont reconnus par rôle, média, port et by-id. Attendre la confirmation avant toute écriture. Modifier uniquement les partitions concernées par les tâches. La partition temporaire B3, si demandée, fait 512 Mio. A1 est en ext4, exchange en VFAT, data en XFS. Le témoin A1 s’appelle witness.txt et le LV work initial, si présent, fait 512 Mio avec witness.txt.

| Partition | Mio | Rôle |
| --- | ---: | --- |
| A1 | 832 | keep |
| A2 | 352 | exchange |
| A3 | 1024 | data |
| A4 | 416 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

## EX05-T01 — Outils essentiels

### EX05-C01 — Trace de session (8 pts)

Dans /var/lib/ex200-work/EX05, créer shell.txt contenant une seule ligne « EX05 session ». Le fichier se termine par un saut de ligne.

### EX05-C02 — Session distante (8 pts)

Ouvrir une vraie session depuis server02 vers exam01 avec le compte exam-candidate. Confirmer l’empreinte hôte sur la console avant l’accès. Présenter le nom et l’UID obtenus.

### EX05-C03 — Transmettre une archive (8 pts)

Créer /var/lib/ex200-work/EX05/backup.tar.gz en compression gzip. L’archive contient exactement source.txt et events.log de /srv/ex200-exam-input/EX05, par leur nom simple et avec leurs octets intacts.

### EX05-C04 — Réorganiser la livraison (8 pts)

Déplacer /var/lib/ex200-work/EX05/incoming.txt vers /var/lib/ex200-work/EX05/outgoing.txt, sans écraser d’autres données ni changer son contenu. Le chemin de départ doit disparaître.

### EX05-C05 — Appliquer des permissions (8 pts)

Rendre /var/lib/ex200-work/EX05/access.txt lisible et inscriptible par son propriétaire, lisible par son groupe et inaccessible aux autres. Le mode final du fichier est 0640.

## EX05-T02 — Logiciels

### EX05-C06 — Activer le dépôt RPM (8 pts)

Configurer ex200-ex05 dans /etc/yum.repos.d/EX05.repo, activé, URI http://10.200.20.10/lab/rpm/base, clé /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 vérifiée. Le paquet et les métadonnées doivent rester soumis aux signatures.

### EX05-C07 — Configurer la source Flatpak (8 pts)

Rendre le remote système ex200-ex05 accessible sur http://10.200.20.10/lab/flatpak/v1. Il doit utiliser uniquement la clé approuvée de l’exercice et garder la vérification des signatures.

## EX05-T03 — Scripts

### EX05-C08 — Comparer un seuil (8 pts)

Écrire /var/lib/ex200-work/EX05/check.sh. Deux arguments décimaux non négatifs, mesure puis seuil. Écrire OK si la mesure atteint le seuil, LOW sinon, sur une ligne. Pour un appel invalide, code 64 et aucune sortie standard.

### EX05-C09 — Préserver les arguments (8 pts)

Écrire /var/lib/ex200-work/EX05/enumerate.sh. Pour au moins un argument, écrire chaque argument sans changer ses espaces, sous la forme numéro:valeur, un par ligne à partir de 1. Sans argument, code 64 et aucune sortie standard.

## EX05-T04 — Exploitation

### EX05-C10 — Arrêt et démarrage ordonnés (8 pts)

En console, arrêter normalement exam01, constater l’arrêt côté VirtualBox, puis redémarrer. Relever les identités et démontrer deux boots distincts. Observer les activités transitoires avant cet arrêt.

### EX05-C11 — Identifier et arrêter la charge (8 pts)

Dans le compte ordinaire, identifier et arrêter le seul worker borné que l’observateur a lancé. Relever PID, UID, tick et consommation. Prouver la présence du worker témoin.

### EX05-C12 — Appliquer un profil TuneD (8 pts)

Appliquer virtual-guest et vérifier ses réglages sur l’invité. Le profil doit être en vigueur après redémarrage.

### EX05-C13 — Conserver un journal (8 pts)

Rendre le journal persistant, enregistrer le témoin « EX05 cycle » sous EX05-cycle avant de remettre le sujet. Le même événement doit rester visible dans le boot précédent après redémarrage, sans le réémettre.

### EX05-C14 — Transférer sur le pair (7 pts)

Depuis exam01, transférer /srv/ex200-exam-input/EX05/source.txt vers le compte apprenant sur server02 sous le nom EX05-received.txt. Confirmer l’empreinte SSH indépendamment et obtenir sur le pair le même SHA-256 que l’original.

## EX05-T05 — Stockage local

### EX05-C15 — Partitionner GPT (7 pts)

Sur les deux VDI qualifiés seulement, livrer les partitions GPT numérotées du plan de stockage. Vérifier type et alignement au Mio.

### EX05-C16 — Retirer la partition temporaire (7 pts)

Retirer une entrée temporaire vide de la séance et garder la preuve de son absence.

### EX05-C17 — Composer le groupe (7 pts)

Le groupe ex200-ex05 contient exactement B1 et B2, tous deux inventoriés. Vérifier le groupe après reboot.

### EX05-C18 — Tracer l’ajout de B2 (7 pts)

Relever l’identité de B1 et B2 avant et après l’ajout de B2, ainsi que l’identité stable du groupe.

### EX05-C19 — Montage durable (7 pts)

Monter le FS ext4 d’A1 par son UUID de FS sur /mnt/ex200-ex05-keep avec nodev,nosuid. Préserver les autres entrées fstab et établir ce montage sans intervention après reboot.

## EX05-T06 — Systèmes de fichiers

### EX05-C20 — Monter trois formats (7 pts)

Livrer A2 VFAT, A1 ext4 et A3 XFS. Utiliser les points /mnt/ex200-ex05-exchange, /mnt/ex200-ex05-keep et /mnt/ex200-ex05-data avec rw,nodev,nosuid.

### EX05-C21 — Tester le cycle de montage (7 pts)

Observer une lecture, une écriture et un démontage contrôlé, puis remettre les montages de recette.

### EX05-C22 — Automonter l’export (7 pts)

Rendre l’export 10.200.20.10:/srv/ex200-nfs/ex05 disponible par une carte indirecte sous /mnt/ex200-ex05-auto/share, en NFSv4.2, hard,nodev,nosuid. Observer le déclenchement et l’expiration, puis un nouvel accès au témoin. Rejouer après reboot. Configurer le délai d’expiration de la carte à 30 secondes.

### EX05-C23 — Rétablir l’accès d’équipe (7 pts)

Sous /var/lib/ex200-work/EX05, obtenir shared comme répertoire de groupe atelier05 (GID 46105) avec mode 2770. Un membre doit pouvoir écrire, un compte étranger doit être refusé.

### EX05-C24 — Confirmer l’accès effectif (7 pts)

Un membre doit pouvoir écrire dans shared et un compte étranger doit être refusé.

## EX05-T07 — Maintenance

### EX05-C25 — Travail ponctuel (7 pts)

Planifier sous exam-candidate une seule écriture dans /var/lib/ex200-work/EX05/at.txt avec la ligne « EX05 at ». Présenter l’ID dans la file avant l’échéance puis l’événement réel après consommation.

### EX05-C26 — Cron récurrent (7 pts)

Mettre en place sous exam-candidate une tâche cron toutes les minutes écrivant « EX05 cron » dans /var/lib/ex200-work/EX05/cron.txt. Corréler crontab, journal du lanceur et deux occurrences. Observer au boot suivant.

### EX05-C27 — Timer systemd (7 pts)

Rendre ex200-ex05-report.timer actif et activé au boot, avec un service homonyme qui produit « EX05 timer » dans le journal. Prévoir une occurrence chaque minute UTC à la seconde 15.

### EX05-C28 — Choisir la cible durable (7 pts)

Régler multi-user.target comme cible par défaut. Prouver son état déclaré et atteindre cette cible après un vrai démarrage normal.

### EX05-C29 — Transaction depuis fichiers (7 pts)

Installer localement ex200-charlie-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après.

### EX05-C30 — Mise à jour signée (7 pts)

Mettre à jour ex200-charlie-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. Relever l’identifiant DNF et l’origine ex200-ex05-updates.

### EX05-C31 — Atelier CDN distinct (7 pts)

Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée.

### EX05-C32 — Modifier un argument de boot (7 pts)

Faire apparaître ex200.intent=ex05 dans l’entrée persistante du noyau de démarrage et dans la ligne noyau réellement utilisée après reboot. Conserver le défaut et le retour arrière approuvé.

## EX05-T08 — Réseau

### EX05-C33 — Profil réseau persistant (7 pts)

Livrer le profil actif ex200-ex05 sur la seule carte inventoriée. Adresses 10.200.20.21/24 et fd52:4853:4100:20::21/64, configuration manuelle et autoconnect. Aucune passerelle ni route extérieure. Vérifier après reboot.

### EX05-C34 — Activation durable de SSH (7 pts)

Rendre sshd.service actif et activé au boot d’exam01.

### EX05-C35 — Disponibilité SSH du pair (7 pts)

Depuis server02, vérifier l’arrivée d’une bannière SSH d’exam01 sur IPv4 et IPv6, y compris au nouveau boot.

## EX05-T09 — Utilisateurs et groupes

### EX05-C36 — Cycle d’un compte local (7 pts)

Livrer operator05 UID 46015, shell /bin/bash et home /home/operator05. Retirer obsolete-05 et préserver les autres comptes.

### EX05-C37 — Groupe d’équipe (7 pts)

Livrer atelier05 de GID 46105, avec operator05 comme seul membre supplémentaire déclaré de ce groupe local. Préserver les autres groupes.

## EX05-T10 — Sécurité

### EX05-C38 — Ouverture Web dédiée (7 pts)

Dans la zone ex200-ex05 de la seule carte interne, rendre le port TCP 18205 autorisé en runtime et permanent. Conserver le filtrage SSH du jeu s’il est évalué et préserver les autres zones.

### EX05-C39 — Accès SSH par clé (7 pts)

Depuis server02, atteindre exam-candidate avec la clé d’exercice approuvée et l’empreinte hôte vérifiée en console. Une autre clé doit être refusée sans repli vers le mot de passe, dans les deux familles.

### EX05-C40 — Identifier les types (7 pts)

Identifier le domaine httpd_t du véritable Apache et le type httpd_sys_content_t du fichier /srv/ex200-ex05-web/probe.txt. Conserver l’association au processus et au fichier du jeu.

### EX05-C41 — Port Apache confiné (7 pts)

Publier /probe.txt sur le port TCP 18205 d’exam01 avec le vrai Apache en enforcing. Associer localement ce port à http_port_t. La réponse attendue est « EX05 web » suivie d’un saut de ligne et doit survivre au reboot.
