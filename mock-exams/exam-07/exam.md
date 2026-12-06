# EX07 — Reprise de la plateforme Cuivre

Une série de symptômes affecte la plateforme Cuivre. Relever les constats intermédiaires, rétablir les fonctions attendues et préserver les données.

**180 minutes · 300 points.** Travailler manuellement sur la cible attribuée. [Topologie du candidat](topology.md)

Entrées /srv/ex200-exam-input/EX07, travaux /var/lib/ex200-work/EX07. Utiliser la documentation locale. Remettre le sujet avant le reboot de contrôle, hormis les gestes de démarrage demandés pendant l’épreuve. Préparer les observations intermédiaires avec l’évaluateur. La persistance est vérifiée sans intervention.

## Plan de stockage approuvé

Les deux VDI de 8 Gio sont reconnus par rôle, média, port et by-id. Attendre la confirmation avant toute écriture. Modifier uniquement les partitions concernées par les tâches. La partition temporaire B3, si demandée, fait 512 Mio. A1 est en ext4, exchange en VFAT, data en XFS. Le témoin A1 s’appelle witness.txt et le LV work initial, si présent, fait 512 Mio avec witness.txt.

| Partition | Mio | Rôle |
| --- | ---: | --- |
| A1 | 960 | keep |
| A2 | 416 | exchange |
| A3 | 1152 | data |
| A4 | 480 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

## EX07-T01 — Outils essentiels

### EX07-C01 — Trace de session (9 pts)

Dans /var/lib/ex200-work/EX07, créer shell.txt contenant une seule ligne « EX07 session ». Le fichier se termine par un saut de ligne.

### EX07-C02 — Extraire les incidents (9 pts)

Écrire dans /var/lib/ex200-work/EX07/errors.txt les lignes de /srv/ex200-exam-input/EX07/events.log dont le niveau est ERROR, dans l’ordre et sans modification. Les champs sont séparés par un espace.

### EX07-C03 — Changer de compte (9 pts)

Depuis la console multi-utilisateur, passer au compte operator07 dans une session de ce compte et montrer l’UID, le groupe principal et le dossier personnel utilisés. L’observateur consigne le passage. Effectuer ce passage après la création du compte demandée par la tâche Identités.

### EX07-C04 — Réorganiser la livraison (9 pts)

Déplacer /var/lib/ex200-work/EX07/incoming.txt vers /var/lib/ex200-work/EX07/outgoing.txt, sans écraser d’autres données ni changer son contenu. Le chemin de départ doit disparaître.

### EX07-C05 — Appliquer des permissions (8 pts)

Rendre /var/lib/ex200-work/EX07/access.txt lisible et inscriptible par son propriétaire, lisible par son groupe et inaccessible aux autres. Le mode final du fichier est 0640.

## EX07-T02 — Logiciels

### EX07-C06 — Activer le dépôt RPM (8 pts)

Configurer ex200-ex07 dans /etc/yum.repos.d/EX07.repo, activé, URI http://10.200.20.10/lab/rpm/base, clé /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 vérifiée. Le paquet et les métadonnées doivent rester soumis aux signatures.

### EX07-C07 — Configurer la source Flatpak (8 pts)

Rendre le remote système ex200-ex07 accessible sur http://10.200.20.10/lab/flatpak/v1. Il doit utiliser uniquement la clé approuvée de l’exercice et garder la vérification des signatures.

## EX07-T03 — Scripts

### EX07-C08 — Comparer un seuil (8 pts)

Écrire /var/lib/ex200-work/EX07/check.sh. Deux arguments décimaux non négatifs, mesure puis seuil. Écrire OK si la mesure atteint le seuil, LOW sinon, sur une ligne. Pour un appel invalide, code 64 et aucune sortie standard.

### EX07-C09 — Réutiliser une sortie système (8 pts)

Écrire /var/lib/ex200-work/EX07/lines.sh. Un argument désigne un fichier texte. Consommer le compte produit par une commande système et écrire seulement le nombre de caractères de nouvelle ligne suivi d’un saut de ligne. Pour un appel invalide, un fichier absent ou une erreur de commande : code 64, stdout vide.

## EX07-T04 — Exploitation

### EX07-C10 — Arrêt et démarrage ordonnés (8 pts)

En console, arrêter normalement exam01, constater l’arrêt côté VirtualBox, puis redémarrer. Relever les identités et démontrer deux boots distincts. Observer les activités transitoires avant cet arrêt.

### EX07-C11 — Récupération d’accès (8 pts)

Sur un clone jetable et autorisé d’exam01, distinct de la tentative, regagner l’accès au compte fictif assigné par la console. Démontrer l’accès normal et SELinux enforcing après reprise, puis restaurer le clone.

### EX07-C12 — Modifier la priorité (8 pts)

Porter le NI du worker CPU de la séance à 12 avant de l’arrêter. Relever l’identité du worker et la valeur effective pendant son exécution.

### EX07-C13 — Retrouver un événement (8 pts)

Retrouver le message « EX07 diagnostic » de l’identifiant EX07-diag dans le boot courant. Montrer la priorité et l’horodatage au correcteur.

### EX07-C14 — Service de statut (8 pts)

Rendre ex200-ex07-status.service actif et joignable sur le port TCP 18407 d’exam01. GET /status.txt renvoie « EX07 status » suivi d’un saut de ligne. Démontrer un arrêt puis un démarrage observables.

## EX07-T05 — Stockage local

### EX07-C15 — Partitionner GPT (8 pts)

Sur les deux VDI qualifiés seulement, livrer les partitions GPT numérotées du plan de stockage. Vérifier type et alignement au Mio.

### EX07-C16 — Retirer la partition temporaire (8 pts)

Retirer une entrée temporaire vide de la séance et garder la preuve de son absence.

### EX07-C17 — Composer le groupe (8 pts)

Le groupe ex200-ex07 contient exactement B1 et B2, tous deux inventoriés. Vérifier le groupe après reboot.

### EX07-C18 — Tracer l’ajout de B2 (8 pts)

Relever l’identité de B1 et B2 avant et après l’ajout de B2, ainsi que l’identité stable du groupe.

### EX07-C19 — Montage durable (8 pts)

Monter le FS ext4 d’A1 par son UUID de FS sur /mnt/ex200-ex07-keep avec nodev,nosuid. Préserver les autres entrées fstab et établir ce montage sans intervention après reboot.

## EX07-T06 — Systèmes de fichiers

### EX07-C20 — Monter trois formats (8 pts)

Livrer A2 VFAT, A1 ext4 et A3 XFS. Utiliser les points /mnt/ex200-ex07-exchange, /mnt/ex200-ex07-keep et /mnt/ex200-ex07-data avec rw,nodev,nosuid.

### EX07-C21 — Tester le cycle de montage (8 pts)

Observer une lecture, une écriture et un démontage contrôlé, puis remettre les montages de recette.

### EX07-C22 — Agrandir le LV et ext4 (8 pts)

Agrandir le LV work de ex200-ex07 à 1920 Mio et le FS ext4 jusqu’à sa capacité disponible. Conserver le témoin initial à /mnt/ex200-ex07-lv/witness.txt, monter avec nodev,nosuid et vérifier intégrité, taille et disponibilité après reboot. Faire relever les identités, la taille et l’empreinte du témoin avant extension.

## EX07-T07 — Maintenance

### EX07-C23 — Travail ponctuel (8 pts)

Planifier sous exam-candidate une seule écriture dans /var/lib/ex200-work/EX07/at.txt avec la ligne « EX07 at ». Présenter l’ID dans la file avant l’échéance puis l’événement réel après consommation.

### EX07-C24 — Cron récurrent (8 pts)

Mettre en place sous exam-candidate une tâche cron toutes les minutes écrivant « EX07 cron » dans /var/lib/ex200-work/EX07/cron.txt. Corréler crontab, journal du lanceur et deux occurrences. Observer au boot suivant.

### EX07-C25 — Timer systemd (8 pts)

Rendre ex200-ex07-report.timer actif et activé au boot, avec un service homonyme qui produit « EX07 timer » dans le journal. Prévoir une occurrence chaque minute UTC à la seconde 17.

### EX07-C26 — Choisir la cible durable (8 pts)

Régler multi-user.target comme cible par défaut. Prouver son état déclaré et atteindre cette cible après un vrai démarrage normal.

### EX07-C27 — Transaction depuis fichiers (8 pts)

Installer localement ex200-charlie-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après.

### EX07-C28 — Mise à jour signée (8 pts)

Mettre à jour ex200-charlie-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. Relever l’identifiant DNF et l’origine ex200-ex07-updates.

### EX07-C29 — Atelier CDN distinct (8 pts)

Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée.

## EX07-T08 — Réseau

### EX07-C30 — Profil réseau persistant (8 pts)

Livrer le profil actif ex200-ex07 sur la seule carte inventoriée. Adresses 10.200.20.21/24 et fd52:4853:4100:20::21/64, configuration manuelle et autoconnect. Aucune passerelle ni route extérieure. Vérifier après reboot.

### EX07-C31 — Filtrage des deux sources (8 pts)

Le port SSH 22 d’exam01 accepte server02 et refuse infra01 en IPv4 et IPv6. Confronter les décisions à la route source, au vrai service et à la règle effective de firewalld. Rejouer après reboot.

## EX07-T09 — Utilisateurs et groupes

### EX07-C32 — Cycle d’un compte local (8 pts)

Livrer operator07 UID 46017, shell /bin/bash et home /home/operator07. Retirer obsolete-07 et préserver les autres comptes.

### EX07-C33 — Délégation ciblée (8 pts)

Permettre à operator07 de consulter avec sudo « /usr/bin/systemctl --no-pager status sshd.service ». L’exécution de /usr/bin/id sous sudo doit être refusée. Préserver les délégations existantes. Limiter cette identité aux groupes operator07 et à cette seule règle sudo.

## EX07-T10 — Sécurité

### EX07-C34 — Masque de création (8 pts)

Dans une nouvelle session de connexion exam-candidate, le masque par défaut est 0027. Vérifier l’effet sur un nouveau fichier et un nouveau répertoire sans toucher aux modes existants.

### EX07-C35 — Accès SSH par clé (8 pts)

Depuis server02, atteindre exam-candidate avec la clé d’exercice approuvée et l’empreinte hôte vérifiée en console. Une autre clé doit être refusée sans repli vers le mot de passe, dans les deux familles.

### EX07-C36 — Identifier les types (8 pts)

Identifier le domaine httpd_t du véritable Apache et le type httpd_sys_content_t du fichier /srv/ex200-ex07-web/probe.txt. Conserver l’association au processus et au fichier du jeu.

### EX07-C37 — Relais inverse restreint (8 pts)

Le chemin /relay/probe.txt du port 18207 doit relayer exclusivement le témoin « EX07 backend » d’infra01. Rendre persistant le booléen de relais ciblé. Garder la permission générale de connexion à off et /holdback.txt inaccessible (HTTP 403).
