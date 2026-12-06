# EX02 — Relève du service de collecte

Une équipe de veille vous remet un dépôt interne, un flux et une fenêtre de travaux récurrents. Remettez la collecte en service.

**75 minutes · 300 points.** Exécuter manuellement sur la cible attribuée. [Topologie du candidat](topology.md)

Entrées /srv/ex200-exam-input/EX02, travaux /var/lib/ex200-work/EX02. Utiliser la documentation locale. Remettre le sujet avant le redémarrage de contrôle, sauf gestes de démarrage demandés pendant l’épreuve. Les observations intermédiaires sont relevées avec l’évaluateur. Les accès explicites depuis les pairs sont réalisés dans les VM assignées. Les résultats persistants doivent être observables sans réparation après reboot.

## EX02-T02 — Logiciels

### EX02-C01 — Activer le dépôt RPM (17 pts)

Configurer ex200-ex02-base dans /etc/yum.repos.d/EX02.repo, activé, URI http://10.200.20.10/lab/rpm/base, clé /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 vérifiée. Le paquet et les métadonnées doivent rester soumis aux signatures.

### EX02-C02 — Gérer le paquet d’exercice (17 pts)

Installer le paquet ex200-bravo-agent en version 1.0-1 depuis les sources signées de la séance et retirer l’ancien composant ex200-bravo-obsolete s’il est présent. Conserver les dépendances requises.

### EX02-C03 — Configurer la source Flatpak (17 pts)

Rendre le remote système ex200-ex02 accessible sur http://10.200.20.10/lab/flatpak/v1. Il doit utiliser uniquement la clé approuvée de l’exercice et garder la vérification des signatures.

### EX02-C04 — Déployer une application Flatpak (17 pts)

Rendre org.example.Ex200.Checklist et son runtime disponibles dans la portée système. Retirer org.example.Ex200.Relay de cette portée et observer un lancement de l’application conservée.

## EX02-T03 — Scripts

### EX02-C05 — Comparer un seuil (17 pts)

Écrire /var/lib/ex200-work/EX02/check.sh. Deux arguments décimaux non négatifs, mesure puis seuil. Écrire OK si la mesure atteint le seuil, LOW sinon, sur une ligne. Pour un appel invalide, code 64 et aucune sortie standard.

### EX02-C06 — Parcourir des valeurs (17 pts)

Écrire /var/lib/ex200-work/EX02/sum.sh. Un argument désigne un fichier d’entiers décimaux non négatifs, un par ligne. Écrire la somme sur une ligne, y compris si la dernière ligne est sans saut final. Entrée invalide ou absente : code 64, aucune sortie standard.

### EX02-C07 — Préserver les arguments (17 pts)

Écrire /var/lib/ex200-work/EX02/enumerate.sh. Pour au moins un argument, écrire chaque argument sans changer ses espaces, sous la forme numéro:valeur, un par ligne à partir de 1. Sans argument, code 64 et aucune sortie standard.

### EX02-C08 — Réutiliser une sortie système (17 pts)

Écrire /var/lib/ex200-work/EX02/lines.sh. Un argument désigne un fichier texte. Consommer le compte produit par une commande système et écrire seulement le nombre de caractères de nouvelle ligne suivi d’un saut de ligne. Pour un appel invalide, un fichier absent ou une erreur de commande : code 64, stdout vide.

## EX02-T04 — Exploitation

### EX02-C09 — Retrouver un événement (17 pts)

Retrouver le message « EX02 diagnostic » de l’identifiant EX02-diag dans le boot courant. Montrer la priorité et l’horodatage au correcteur.

### EX02-C10 — Conserver un journal (17 pts)

Rendre le journal persistant, enregistrer le témoin « EX02 cycle » sous EX02-cycle avant de remettre le sujet. Le même événement doit rester visible dans le boot précédent après redémarrage, sans le réémettre.

### EX02-C11 — Service de statut (17 pts)

Rendre ex200-ex02-status.service actif et joignable sur le port TCP 18402 d’exam01. GET /status.txt renvoie « EX02 status » suivi d’un saut de ligne. Démontrer un arrêt puis un démarrage observables.

## EX02-T07 — Maintenance

### EX02-C12 — Travail ponctuel (17 pts)

Planifier sous exam-candidate une seule écriture dans /var/lib/ex200-work/EX02/at.txt avec la ligne « EX02 at ». Présenter l’ID dans la file avant l’échéance puis l’événement réel après consommation.

### EX02-C13 — Cron récurrent (16 pts)

Mettre en place sous exam-candidate une tâche cron toutes les minutes écrivant « EX02 cron » dans /var/lib/ex200-work/EX02/cron.txt. Corréler crontab, journal du lanceur et deux occurrences. Observer au boot suivant.

### EX02-C14 — Timer systemd (16 pts)

Rendre ex200-ex02-report.timer actif et activé au boot, avec un service homonyme qui produit « EX02 timer » dans le journal. Prévoir une occurrence chaque minute UTC à la seconde 16.

### EX02-C15 — Unité de contrôle automatique (16 pts)

Activer ex200-ex02-check.service au démarrage. Son exécution réussie produit /run/ex200-ex02-ready contenant « EX02 ready ». Arrêter et démarrer l’unité en séance puis confirmer l’effet après reboot.

### EX02-C16 — Transaction depuis fichiers (16 pts)

Installer localement ex200-charlie-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après.

### EX02-C17 — Mise à jour signée (16 pts)

Mettre à jour ex200-charlie-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. Relever l’identifiant DNF et l’origine ex200-ex02-updates.

### EX02-C18 — Atelier CDN distinct (16 pts)

Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée.
