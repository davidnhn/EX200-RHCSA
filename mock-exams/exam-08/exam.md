# EX08 — Passation du site Dune

Reprendre le site Dune après passation. Contrôler les témoins, compléter la recette des services et produire des preuves de livraison.

**180 minutes · 300 points.** Travailler manuellement sur la cible attribuée. [Topologie du candidat](topology.md)

Entrées /srv/ex200-exam-input/EX08, travaux /var/lib/ex200-work/EX08. Utiliser la documentation locale. Remettre le sujet avant le reboot de contrôle, hormis les gestes de démarrage demandés pendant l’épreuve. Préparer les observations intermédiaires avec l’évaluateur. La persistance est vérifiée sans intervention.

## Plan de stockage approuvé

Les deux VDI de 8 Gio sont reconnus par rôle, média, port et by-id. Attendre la confirmation avant toute écriture. Modifier uniquement les partitions concernées par les tâches. La partition temporaire B3, si demandée, fait 512 Mio. A1 est en ext4, exchange en VFAT, data en XFS. Le témoin A1 s’appelle witness.txt et le LV work initial, si présent, fait 512 Mio avec witness.txt.

| Partition | Mio | Rôle |
| --- | ---: | --- |
| A1 | 1024 | keep |
| A2 | 448 | exchange |
| A3 | 1216 | data |
| A4 | 512 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

## EX08-T01 — Outils essentiels

### EX08-C01 — Capturer un flux (8 pts)

Enregistrer la sortie standard correspondant au contenu intégral de /srv/ex200-exam-input/EX08/source.txt dans /var/lib/ex200-work/EX08/redirected.txt. Préserver les octets et laisser la source en place.

### EX08-C02 — Session distante (8 pts)

Ouvrir une vraie session depuis server02 vers exam01 avec le compte exam-candidate. Confirmer l’empreinte hôte sur la console avant l’accès. Présenter le nom et l’UID obtenus.

### EX08-C03 — Transmettre une archive (8 pts)

Créer /var/lib/ex200-work/EX08/backup.tar.bz2 en compression bzip2. L’archive contient exactement source.txt et events.log de /srv/ex200-exam-input/EX08, par leur nom simple et avec leurs octets intacts.

### EX08-C04 — Éditer un fichier (8 pts)

Créer /var/lib/ex200-work/EX08/notice.txt avec la ligne « EX08 admissible » et un saut de ligne final.

### EX08-C05 — Créer les liens (8 pts)

Dans /var/lib/ex200-work/EX08, conserver links-source.txt. Créer links-hard comme lien physique vers ce fichier et links-symbolic comme lien symbolique relatif ciblant exactement links-source.txt.

### EX08-C06 — Consulter la documentation locale (8 pts)

Retrouver hors ligne une référence pertinente dans man, info et /usr/share/doc. Expliquer une option de vérification de fichier et démontrer son effet dans la séance.

## EX08-T02 — Logiciels

### EX08-C07 — Gérer le paquet d’exercice (8 pts)

Installer le paquet ex200-charlie-agent en version 1.0-1 depuis les sources signées de la séance et retirer l’ancien composant ex200-charlie-obsolete s’il est présent. Conserver les dépendances requises.

### EX08-C08 — Déployer une application Flatpak (8 pts)

Rendre org.example.Ex200.Checklist et son runtime disponibles dans la portée système. Retirer org.example.Ex200.Inventory de cette portée et observer un lancement de l’application conservée.

## EX08-T03 — Scripts

### EX08-C09 — Parcourir des valeurs (8 pts)

Écrire /var/lib/ex200-work/EX08/sum.sh. Un argument désigne un fichier d’entiers décimaux non négatifs, un par ligne. Écrire la somme sur une ligne, y compris si la dernière ligne est sans saut final. Entrée invalide ou absente : code 64, aucune sortie standard.

### EX08-C10 — Préserver les arguments (8 pts)

Écrire /var/lib/ex200-work/EX08/enumerate.sh. Pour au moins un argument, écrire chaque argument sans changer ses espaces, sous la forme numéro:valeur, un par ligne à partir de 1. Sans argument, code 64 et aucune sortie standard.

## EX08-T04 — Exploitation

### EX08-C11 — Cible de démarrage ponctuelle (8 pts)

Depuis la console, démontrer un démarrage ponctuel en rescue.target puis un retour à la cible normale. Conserver le défaut déclaré avant et après. Utiliser uniquement le snapshot dédié.

### EX08-C12 — Identifier et arrêter la charge (8 pts)

Dans le compte ordinaire, identifier et arrêter le seul worker borné que l’observateur a lancé. Relever PID, UID, tick et consommation. Prouver la présence du worker témoin.

### EX08-C13 — Appliquer un profil TuneD (8 pts)

Appliquer virtual-guest et vérifier ses réglages sur l’invité. Le profil doit être en vigueur après redémarrage.

### EX08-C14 — Conserver un journal (8 pts)

Rendre le journal persistant, enregistrer le témoin « EX08 cycle » sous EX08-cycle avant de remettre le sujet. Le même événement doit rester visible dans le boot précédent après redémarrage, sans le réémettre.

### EX08-C15 — Transférer sur le pair (8 pts)

Depuis exam01, transférer /srv/ex200-exam-input/EX08/source.txt vers le compte apprenant sur server02 sous le nom EX08-received.txt. Confirmer l’empreinte SSH indépendamment et obtenir sur le pair le même SHA-256 que l’original.

## EX08-T05 — Stockage local

### EX08-C16 — Gérer les PV (8 pts)

Les partitions B1 et B2 désignées sont deux PV avec identités distinctes.

### EX08-C17 — Créer et retirer un PV temporaire (8 pts)

Lors d’un essai séparé du snapshot, créer et retirer le PV temporaire B3 vide hors VG, puis démontrer l’absence de signature du PV retiré.

### EX08-C18 — Gérer les LV (8 pts)

Dans ex200-ex08, livrer le LV linéaire work de 2048 Mio.

### EX08-C19 — Créer et retirer un LV temporaire (8 pts)

Démontrer la création et la suppression d’un LV temporaire vide du même groupe sans toucher aux volumes utilisés.

### EX08-C20 — Ajout non destructif et swap (8 pts)

Ajouter la swap sur A4 et la retrouver active après redémarrage. Vérifier le témoin de A1 sous /mnt/ex200-ex08-keep. L’état de référence du témoin doit rester inchangé au fil des ajouts.

## EX08-T06 — Systèmes de fichiers

### EX08-C21 — Accéder à un export NFS (8 pts)

Monter 10.200.20.10:/srv/ex200-nfs/ex08 sur /mnt/ex200-ex08-nfs en NFSv4.2, hard,nodev,nosuid. Lire le témoin « EX08 export ». Observer le démontage, puis restaurer la vue pour la correction.

### EX08-C22 — Automonter l’export (8 pts)

Rendre l’export 10.200.20.10:/srv/ex200-nfs/ex08 disponible par une carte indirecte sous /mnt/ex200-ex08-auto/share, en NFSv4.2, hard,nodev,nosuid. Observer le déclenchement et l’expiration, puis un nouvel accès au témoin. Rejouer après reboot. Configurer le délai d’expiration de la carte à 30 secondes.

### EX08-C23 — Rétablir l’accès d’équipe (8 pts)

Sous /var/lib/ex200-work/EX08, obtenir shared comme répertoire de groupe atelier08 (GID 46108) avec mode 2770. Un membre doit pouvoir écrire, un compte étranger doit être refusé.

### EX08-C24 — Confirmer l’accès effectif (8 pts)

Un membre doit pouvoir écrire dans shared et un compte étranger doit être refusé.

## EX08-T07 — Maintenance

### EX08-C25 — Unité de contrôle automatique (8 pts)

Activer ex200-ex08-check.service au démarrage. Son exécution réussie produit /var/lib/ex200-work/EX08/ready.txt contenant « EX08 ready ». Arrêter et démarrer l’unité en séance puis confirmer l’effet après reboot.

### EX08-C26 — Synchroniser en réseau isolé (8 pts)

Configurer Chrony pour sélectionner 10.200.20.10, référence de lab de stratum 10. Le client doit être synchronisé en stratum 11 et l’échantillon récent après reboot.

### EX08-C27 — Transaction depuis fichiers (8 pts)

Installer localement ex200-alpha-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après.

### EX08-C28 — Mise à jour signée (7 pts)

Mettre à jour ex200-alpha-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. Relever l’identifiant DNF et l’origine ex200-ex08-updates.

### EX08-C29 — Atelier CDN distinct (7 pts)

Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée.

### EX08-C30 — Modifier un argument de boot (7 pts)

Faire apparaître ex200.intent=ex08 dans l’entrée persistante du noyau de démarrage et dans la ligne noyau réellement utilisée après reboot. Conserver le défaut et le retour arrière approuvé.

## EX08-T08 — Réseau

### EX08-C31 — Résolution du nom (7 pts)

Configurer le nom statique ex08.lab.test. Le DNS d’infra01, le résolveur configuré et NSS doivent renvoyer les adresses de l’examen. Aucune entrée locale ne doit masquer ce nom. Observer après reboot.

### EX08-C32 — Activation durable de SSH (7 pts)

Rendre sshd.service actif et activé au boot d’exam01.

### EX08-C33 — Disponibilité SSH du pair (7 pts)

Depuis server02, vérifier l’arrivée d’une bannière SSH d’exam01 sur IPv4 et IPv6, y compris au nouveau boot.

## EX08-T09 — Utilisateurs et groupes

### EX08-C34 — Vieillissement de mot de passe (7 pts)

Sous le compte operator08, configurer un mot de passe de séance actif, minimum 1 jour, maximum 60 et avertissement 7. Le secret reste privé.

### EX08-C35 — Groupe d’équipe (7 pts)

Livrer atelier08 de GID 46108, avec operator08 comme seul membre supplémentaire déclaré de ce groupe local. Préserver les autres groupes.

## EX08-T10 — Sécurité

### EX08-C36 — Ouverture Web dédiée (7 pts)

Dans la zone ex200-ex08 de la seule carte interne, rendre le port TCP 18208 autorisé en runtime et permanent. Conserver le filtrage SSH du jeu s’il est évalué et préserver les autres zones.

### EX08-C37 — Enforcing et permissive (4 pts)

Observer le passage contrôlé au mode permissif et le retour immédiat à enforcing sur le snapshot autorisé. Le mode courant et la configuration pour le prochain boot doivent être enforcing.

### EX08-C38 — Restaurer le contexte de chemin (7 pts)

Rétablir le contexte httpd_sys_content_t attendu de /srv/ex200-ex08-web/probe.txt. La politique effective de chemin et le type réel doivent coïncider aussi après reboot.

### EX08-C39 — Port Apache confiné (7 pts)

Publier /probe.txt sur le port TCP 18208 d’exam01 avec le vrai Apache en enforcing. Associer localement ce port à http_port_t. La réponse attendue est « EX08 web » suivie d’un saut de ligne et doit survivre au reboot.

### EX08-C40 — Observer le mode permissif transitoire (3 pts)

En console sur la VM isolée et avec l’évaluateur, observer brièvement le mode permissif puis rétablir enforcing dans le même boot. Conserver les deux lectures avec leur heure et le boot ID. Achever les tests Web en enforcing.
