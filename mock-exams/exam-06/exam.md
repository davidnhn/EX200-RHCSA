# EX06 — Extension de l’entrepôt Brume

Le serveur Brume collecte déjà des relevés. Agrandir la capacité, adapter les services et préserver les relevés sans interruption superflue.

**180 minutes · 300 points.** Travailler manuellement sur la cible attribuée. [Topologie du candidat](topology.md)

Entrées /srv/ex200-exam-input/EX06, travaux /var/lib/ex200-work/EX06. Utiliser la documentation locale. Remettre le sujet avant le reboot de contrôle, hormis les gestes de démarrage demandés pendant l’épreuve. Préparer les observations intermédiaires avec l’évaluateur. La persistance est vérifiée sans intervention.

## Plan de stockage approuvé

Les deux VDI de 8 Gio sont reconnus par rôle, média, port et by-id. Attendre la confirmation avant toute écriture. Modifier uniquement les partitions concernées par les tâches. La partition temporaire B3, si demandée, fait 512 Mio. A1 est en ext4, exchange en VFAT, data en XFS. Le témoin A1 s’appelle witness.txt et le LV work initial, si présent, fait 512 Mio avec witness.txt.

| Partition | Mio | Rôle |
| --- | ---: | --- |
| A1 | 896 | keep |
| A2 | 384 | exchange |
| A3 | 1088 | data |
| A4 | 448 | swap |
| B1 | 4096 | pv1 |
| B2 | 1024 | pv2 |

## EX06-T01 — Outils essentiels

### EX06-C01 — Capturer un flux (9 pts)

Enregistrer la sortie standard correspondant au contenu intégral de /srv/ex200-exam-input/EX06/source.txt dans /var/lib/ex200-work/EX06/redirected.txt. Préserver les octets et laisser la source en place.

### EX06-C02 — Extraire les incidents (9 pts)

Écrire dans /var/lib/ex200-work/EX06/errors.txt les lignes de /srv/ex200-exam-input/EX06/events.log dont le niveau est ERROR, dans l’ordre et sans modification. Les champs sont séparés par un espace.

### EX06-C03 — Changer de compte (9 pts)

Depuis la console multi-utilisateur, passer au compte operator06 dans une session de ce compte et montrer l’UID, le groupe principal et le dossier personnel utilisés. L’observateur consigne le passage.

### EX06-C04 — Éditer un fichier (9 pts)

Créer /var/lib/ex200-work/EX06/notice.txt avec la ligne « EX06 admissible » et un saut de ligne final.

### EX06-C05 — Créer les liens (9 pts)

Dans /var/lib/ex200-work/EX06, conserver links-source.txt. Créer links-hard comme lien physique vers ce fichier et links-symbolic comme lien symbolique relatif ciblant exactement links-source.txt.

### EX06-C06 — Consulter la documentation locale (9 pts)

Retrouver hors ligne une référence pertinente dans man, info et /usr/share/doc. Expliquer une option de vérification de fichier et démontrer son effet dans la séance.

## EX06-T02 — Logiciels

### EX06-C07 — Gérer le paquet d’exercice (9 pts)

Installer le paquet ex200-bravo-agent en version 1.0-1 depuis les sources signées de la séance et retirer l’ancien composant ex200-bravo-obsolete s’il est présent. Conserver les dépendances requises.

### EX06-C08 — Déployer une application Flatpak (9 pts)

Rendre org.example.Ex200.Checklist et son runtime disponibles dans la portée système. Retirer org.example.Ex200.Inventory de cette portée et observer un lancement de l’application conservée.

## EX06-T03 — Scripts

### EX06-C09 — Parcourir des valeurs (9 pts)

Écrire /var/lib/ex200-work/EX06/sum.sh. Un argument désigne un fichier d’entiers décimaux non négatifs, un par ligne. Écrire la somme sur une ligne, y compris si la dernière ligne est sans saut final. Entrée invalide ou absente : code 64, aucune sortie standard.

### EX06-C10 — Réutiliser une sortie système (9 pts)

Écrire /var/lib/ex200-work/EX06/lines.sh. Un argument désigne un fichier texte. Consommer le compte produit par une commande système et écrire seulement le nombre de caractères de nouvelle ligne suivi d’un saut de ligne. Pour un appel invalide, un fichier absent ou une erreur de commande : code 64, stdout vide.

## EX06-T04 — Exploitation

### EX06-C11 — Cible de démarrage ponctuelle (9 pts)

Depuis la console, démontrer un démarrage ponctuel en rescue.target puis un retour à la cible normale. Conserver le défaut déclaré avant et après. Utiliser uniquement le snapshot dédié.

### EX06-C12 — Modifier la priorité (9 pts)

Porter le NI du worker CPU de la séance à 12 avant de l’arrêter. Relever l’identité du worker et la valeur effective pendant son exécution.

### EX06-C13 — Retrouver un événement (9 pts)

Retrouver le message « EX06 diagnostic » de l’identifiant EX06-diag dans le boot courant. Montrer la priorité et l’horodatage au correcteur.

### EX06-C14 — Service de statut (9 pts)

Rendre ex200-ex06-status.service actif et joignable sur le port TCP 18406 d’exam01. GET /status.txt renvoie « EX06 status » suivi d’un saut de ligne. Démontrer un arrêt puis un démarrage observables.

## EX06-T05 — Stockage local

### EX06-C15 — Gérer les PV (9 pts)

Les partitions B1 et B2 désignées sont deux PV avec identités distinctes.

### EX06-C16 — Créer et retirer un PV temporaire (9 pts)

Lors d’un essai séparé du snapshot, créer et retirer le PV temporaire B3 vide hors VG, puis démontrer l’absence de signature du PV retiré.

### EX06-C17 — Gérer les LV (9 pts)

Dans ex200-ex06, livrer le LV linéaire work de 1792 Mio.

### EX06-C18 — Créer et retirer un LV temporaire (9 pts)

Démontrer la création et la suppression d’un LV temporaire vide du même groupe sans toucher aux volumes utilisés.

### EX06-C19 — Ajout non destructif et swap (9 pts)

Ajouter la swap sur A4 et la retrouver active après redémarrage. Vérifier le témoin de A1 sous /mnt/ex200-ex06-keep. L’état de référence du témoin doit rester inchangé au fil des ajouts.

## EX06-T06 — Systèmes de fichiers

### EX06-C20 — Accéder à un export NFS (9 pts)

Monter 10.200.20.10:/srv/ex200-nfs/ex06 sur /mnt/ex200-ex06-nfs en NFSv4.2, hard,nodev,nosuid. Lire le témoin « EX06 export ». Observer le démontage, puis restaurer la vue pour la correction.

### EX06-C21 — Agrandir le LV et ext4 (9 pts)

Agrandir le LV work de ex200-ex06 à 1792 Mio et le FS ext4 jusqu’à sa capacité disponible. Conserver le témoin initial à /mnt/ex200-ex06-lv/witness.txt, monter avec nodev,nosuid et vérifier intégrité, taille et disponibilité après reboot. Faire relever les identités, la taille et l’empreinte du témoin avant extension.

## EX06-T07 — Maintenance

### EX06-C22 — Unité de contrôle automatique (9 pts)

Activer ex200-ex06-check.service au démarrage. Son exécution réussie produit /var/lib/ex200-work/EX06/ready.txt contenant « EX06 ready ». Arrêter et démarrer l’unité en séance puis confirmer l’effet après reboot.

### EX06-C23 — Synchroniser en réseau isolé (9 pts)

Configurer Chrony pour sélectionner 10.200.20.10, référence de lab de stratum 10. Le client doit être synchronisé en stratum 11 et l’échantillon récent après reboot.

### EX06-C24 — Transaction depuis fichiers (9 pts)

Installer localement ex200-charlie-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après.

### EX06-C25 — Mise à jour signée (9 pts)

Mettre à jour ex200-charlie-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. Relever l’identifiant DNF et l’origine ex200-ex06-updates.

### EX06-C26 — Atelier CDN distinct (9 pts)

Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée.

## EX06-T08 — Réseau

### EX06-C27 — Résolution du nom (9 pts)

Configurer le nom statique ex06.lab.test. Le DNS d’infra01, le résolveur configuré et NSS doivent renvoyer les adresses de l’examen. Aucune entrée locale ne doit masquer ce nom. Observer après reboot.

### EX06-C28 — Filtrage des deux sources (9 pts)

Le port SSH 22 d’exam01 accepte server02 et refuse infra01 en IPv4 et IPv6. Confronter les décisions à la route source, au vrai service et à la règle effective de firewalld. Rejouer après reboot.

## EX06-T09 — Utilisateurs et groupes

### EX06-C29 — Vieillissement de mot de passe (8 pts)

Sous le compte operator06, configurer un mot de passe de séance actif, minimum 1 jour, maximum 60 et avertissement 7. Le secret reste privé.

### EX06-C30 — Délégation ciblée (8 pts)

Permettre à operator06 de consulter avec sudo « /usr/bin/systemctl --no-pager status sshd.service ». L’exécution de /usr/bin/id sous sudo doit être refusée. Préserver les délégations existantes. Limiter cette identité aux groupes operator06 et à cette seule règle sudo.

## EX06-T10 — Sécurité

### EX06-C31 — Masque de création (8 pts)

Dans une nouvelle session de connexion exam-candidate, le masque par défaut est 0027. Vérifier l’effet sur un nouveau fichier et un nouveau répertoire sans toucher aux modes existants.

### EX06-C32 — Enforcing et permissive (4 pts)

Observer le passage contrôlé au mode permissif et le retour immédiat à enforcing sur le snapshot autorisé. Le mode courant et la configuration pour le prochain boot doivent être enforcing.

### EX06-C33 — Restaurer le contexte de chemin (8 pts)

Rétablir le contexte httpd_sys_content_t attendu de /srv/ex200-ex06-web/probe.txt. La politique effective de chemin et le type réel doivent coïncider aussi après reboot.

### EX06-C34 — Relais inverse restreint (8 pts)

Le chemin /relay/probe.txt du port 18206 doit relayer exclusivement le témoin « EX06 backend » d’infra01. Rendre persistant le booléen de relais ciblé. Garder la permission générale de connexion à off et /holdback.txt inaccessible (HTTP 403).

### EX06-C35 — Observer le mode permissif transitoire (4 pts)

En console sur la VM isolée et avec l’évaluateur, observer brièvement le mode permissif puis rétablir enforcing dans le même boot. Conserver les deux lectures avec leur heure et le boot ID. Achever les tests Web en enforcing.
