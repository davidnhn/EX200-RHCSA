# Corrigé raisonné · EX02

Relève du service de collecte. Réserver 8 minutes au plan, 49 à l’exécution et le reste aux preuves et vérifications.
Repérer dès la lecture les gestes manuels et les dépendances. Confirmer les états courants à la remise, puis vérifier les résultats persistants au reboot de contrôle.

[Méthodes, options, vérifications et diagnostics](../../solution-reference.md)

## EX02-C01 · Activer le dépôt RPM

Déclarer un identifiant unique dans /etc/yum.repos.d avec baseurl, enabled=1, gpgcheck=1, repo_gpgcheck=1 et clé approuvée. Vérifier le manifeste, le passage par cache vierge et l’historique de transaction.

Contrôle · Configurer ex200-ex02-base dans /etc/yum.repos.d/EX02.repo, activé, URI http://10.200.20.10/lab/rpm/base, clé /etc/pki/rpm-gpg/RPM-GPG-KEY-ex200 vérifiée. Le paquet et les métadonnées doivent rester soumis aux signatures. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX02-C02 · Gérer le paquet d’exercice

Interroger RPM pour comparer Name, Version et Release. Vérifier la clé et effectuer la transaction complète avec DNF depuis les seules sources approuvées. Relire les dépendances, la valeur finale et dnf history.

Contrôle · Installer le paquet ex200-bravo-agent en version 1.0-1 depuis les sources signées de la séance et retirer l’ancien composant ex200-bravo-obsolete s’il est présent. Conserver les dépendances requises. [Projet P06](../../../projects/P06-rpm-package-administration/README.md)

## EX02-C03 · Configurer la source Flatpak

Ajouter le remote à la portée système avec la clé publique contrôlée. Vérifier l’URL, le trousseau OSTree et les références disponibles, sans élargir la confiance.

Contrôle · Rendre le remote système ex200-ex02 accessible sur http://10.200.20.10/lab/flatpak/v1. Il doit utiliser uniquement la clé approuvée de l’exercice et garder la vérification des signatures. [Projet P08](../../../projects/P08-flatpak/README.md)

## EX02-C04 · Déployer une application Flatpak

Interroger l’ID et la portée. Installer depuis le remote approuvé, vérifier le runtime, lancer la CLI d’exercice puis retirer seulement l’application de contrôle.

Contrôle · Rendre org.example.Ex200.Checklist et son runtime disponibles dans la portée système. Retirer org.example.Ex200.Relay de cette portée et observer un lancement de l’application conservée. [Projet P08](../../../projects/P08-flatpak/README.md)

## EX02-C05 · Comparer un seuil

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX02/check.sh. Deux arguments décimaux non négatifs, mesure puis seuil. Écrire OK si la mesure atteint le seuil, LOW sinon, sur une ligne. Pour un appel invalide, code 64 et aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX02-C06 · Parcourir des valeurs

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX02/sum.sh. Un argument désigne un fichier d’entiers décimaux non négatifs, un par ligne. Écrire la somme sur une ligne, y compris si la dernière ligne est sans saut final. Entrée invalide ou absente : code 64, aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX02-C07 · Préserver les arguments

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX02/enumerate.sh. Pour au moins un argument, écrire chaque argument sans changer ses espaces, sous la forme numéro:valeur, un par ligne à partir de 1. Sans argument, code 64 et aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX02-C08 · Réutiliser une sortie système

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX02/lines.sh. Un argument désigne un fichier texte. Consommer le compte produit par une commande système et écrire seulement le nombre de caractères de nouvelle ligne suivi d’un saut de ligne. Pour un appel invalide, un fichier absent ou une erreur de commande : code 64, stdout vide. [Projet P10](../../../projects/P10-admin-toolkit/README.md)

## EX02-C09 · Retrouver un événement

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retrouver le message « EX02 diagnostic » de l’identifiant EX02-diag dans le boot courant. Montrer la priorité et l’horodatage au correcteur. [Projet P13](../../../projects/P13-system-logging/README.md)

## EX02-C10 · Conserver un journal

Filtrer sur boot et identifiant précis. logger -t identifie le témoin. Pour la persistance, reconnaître le mode journald, régler uniquement le drop-in du jeu, puis vérifier le marqueur de l’ancien boot après un vrai reboot.

Contrôle · Rendre le journal persistant, enregistrer le témoin « EX02 cycle » sous EX02-cycle avant de remettre le sujet. Le même événement doit rester visible dans le boot précédent après redémarrage, sans le réémettre. [Projet P13](../../../projects/P13-system-logging/README.md)

## EX02-C11 · Service de statut

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Rendre ex200-ex02-status.service actif et joignable sur le port TCP 18402 d’exam01. GET /status.txt renvoie « EX02 status » suivi d’un saut de ligne. Démontrer un arrêt puis un démarrage observables. [Projet P12](../../../projects/P12-systemd-services/README.md)

## EX02-C12 · Travail ponctuel

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Planifier sous exam-candidate une seule écriture dans /var/lib/ex200-work/EX02/at.txt avec la ligne « EX02 at ». Présenter l’ID dans la file avant l’échéance puis l’événement réel après consommation. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX02-C13 · Cron récurrent

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Mettre en place sous exam-candidate une tâche cron toutes les minutes écrivant « EX02 cron » dans /var/lib/ex200-work/EX02/cron.txt. Corréler crontab, journal du lanceur et deux occurrences. Observer au boot suivant. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX02-C14 · Timer systemd

Associer timer et service du même nom. OnCalendar fixe les échéances et une unité .timer activée persiste. Comparer la prochaine occurrence et le journal du service, puis répéter après reboot.

Contrôle · Rendre ex200-ex02-report.timer actif et activé au boot, avec un service homonyme qui produit « EX02 timer » dans le journal. Prévoir une occurrence chaque minute UTC à la seconde 16. [Projet P15](../../../projects/P15-scheduled-maintenance/README.md)

## EX02-C15 · Unité de contrôle automatique

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Activer ex200-ex02-check.service au démarrage. Son exécution réussie produit /run/ex200-ex02-ready contenant « EX02 ready ». Arrêter et démarrer l’unité en séance puis confirmer l’effet après reboot. [Projet P12](../../../projects/P12-systemd-services/README.md)

## EX02-C16 · Transaction depuis fichiers

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Installer localement ex200-charlie-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX02-C17 · Mise à jour signée

Interroger RPM pour comparer Name, Version et Release. Vérifier la clé et effectuer la transaction complète avec DNF depuis les seules sources approuvées. Relire les dépendances, la valeur finale et dnf history.

Contrôle · Mettre à jour ex200-charlie-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. Relever l’identifiant DNF et l’origine ex200-ex02-updates. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX02-C18 · Atelier CDN distinct

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## Grille de révision

| Critère | Objectif | Projet |
| --- | --- | --- |
| EX02-C01 | D02.01 | P07 |
| EX02-C02 | D02.02 | P06 |
| EX02-C03 | D02.03 | P08 |
| EX02-C04 | D02.04 | P08 |
| EX02-C05 | D03.01 | P09 |
| EX02-C06 | D03.02 | P09 |
| EX02-C07 | D03.03 | P09 |
| EX02-C08 | D03.04 | P10 |
| EX02-C09 | D04.07 | P13 |
| EX02-C10 | D04.08 | P13 |
| EX02-C11 | D04.09 | P12 |
| EX02-C12 | D07.01 | P15 |
| EX02-C13 | D07.01 | P15 |
| EX02-C14 | D07.01 | P15 |
| EX02-C15 | D07.02 | P12 |
| EX02-C16 | D07.05 | P07 |
| EX02-C17 | D07.05 | P07 |
| EX02-C18 | D07.05 | P07 |

## Mise en œuvre et contrôles

Les exemples partent de la VM et du snapshot du sujet. Exécuter les tâches utilisateur sous le compte ordinaire. Le prévol de stockage précède toute mutation. Renseigner les variables du sujet depuis les données et consoles approuvées.

[Programmes Bash, unités et opérations de stockage détaillés](../../solution-reference.md)

### Recette EX02-C01 · Activer le dépôt RPM

Écrire le fragment en root après avoir comparé la clé publique. Valider le dépôt isolément et conserver les deux contrôles GPG.

~~~bash
# /etc/yum.repos.d/EX02.repo
# [ex200-ex02-base]
# name=EX02 base
# baseurl=http://10.200.20.10/lab/rpm/base
# enabled=1
# gpgcheck=1
# repo_gpgcheck=1
# gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-ex200
sudo dnf --disablerepo='*' --enablerepo=ex200-ex02-base --refresh makecache
~~~

### Recette EX02-C02 · Gérer le paquet d’exercice

Définir rpm_dir pour les fichiers originaux. Relire l’historique pour associer source, version et identifiant à la transaction.

~~~bash
rpm -K "$rpm_dir/ex200-bravo-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-bravo-common-1.0-1.noarch.rpm"
sudo dnf --disablerepo='*' install "$rpm_dir/ex200-bravo-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-bravo-common-1.0-1.noarch.rpm"
sudo dnf remove ex200-bravo-obsolete
rpm -q ex200-bravo-agent ex200-bravo-common
rpm -V ex200-bravo-agent ex200-bravo-common
sudo dnf history list
test -n "$transaction_id" && sudo dnf history info "$transaction_id"
~~~

### Recette EX02-C03 · Configurer la source Flatpak

Définir ostree_key comme chemin de la clé publique approuvée. --system choisit la portée globale.

~~~bash
sudo flatpak remote-add --system --gpg-import="$ostree_key" ex200-ex02 http://10.200.20.10/lab/flatpak/v1
ostree --repo=/var/lib/flatpak/repo remote gpg-list-keys ex200-ex02
~~~

### Recette EX02-C04 · Déployer une application Flatpak

Vérifier la portée et l’origine. Désinstaller seulement le témoin et lancer l’application en compte ordinaire.

~~~bash
sudo flatpak install --system ex200-ex02 org.example.Ex200.Checklist//stable
sudo flatpak uninstall --system org.example.Ex200.Relay
flatpak info --system --show-origin --show-runtime org.example.Ex200.Checklist
flatpak run --system org.example.Ex200.Checklist
~~~

### Recette EX02-C05 · Comparer un seuil

Écrire sous le compte ordinaire à partir du programme complet D03.01 de la référence commune. Rejouer syntaxe, arité, cas limites et espaces.

~~~bash
bash -n -- /var/lib/ex200-work/EX02/check.sh
test -r /var/lib/ex200-work/EX02/check.sh
~~~

### Recette EX02-C06 · Parcourir des valeurs

Écrire sous le compte ordinaire à partir du programme complet D03.02 de la référence commune. Rejouer syntaxe, arité, cas limites et espaces.

~~~bash
bash -n -- /var/lib/ex200-work/EX02/sum.sh
test -r /var/lib/ex200-work/EX02/sum.sh
~~~

### Recette EX02-C07 · Préserver les arguments

Écrire sous le compte ordinaire à partir du programme complet D03.03 de la référence commune. Rejouer syntaxe, arité, cas limites et espaces.

~~~bash
bash -n -- /var/lib/ex200-work/EX02/enumerate.sh
test -r /var/lib/ex200-work/EX02/enumerate.sh
~~~

### Recette EX02-C08 · Réutiliser une sortie système

Écrire sous le compte ordinaire à partir du programme complet D03.04 de la référence commune. Rejouer syntaxe, arité, cas limites et espaces.

~~~bash
bash -n -- /var/lib/ex200-work/EX02/lines.sh
test -r /var/lib/ex200-work/EX02/lines.sh
~~~

### Recette EX02-C09 · Retrouver un événement

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX02-C10 · Conserver un journal

Émettre le marqueur du boot initial une fois. Au second boot, relire la référence précisée par l’énoncé.

~~~bash
logger -t EX02-cycle -- 'EX02 cycle'
journalctl --list-boots
journalctl -b -1 -t EX02-cycle --no-pager
~~~

### Recette EX02-C11 · Service de statut

Installer l’unité du modèle commun, adapter son nom et vérifier sa syntaxe. Un oneshot sans RemainAfterExit peut revenir à inactive après succès.

~~~bash
sudo systemd-analyze verify /etc/systemd/system/ex200-ex02-status.service
sudo systemctl daemon-reload
sudo systemctl enable --now ex200-ex02-status.service
sudo journalctl -b -u ex200-ex02-status.service --no-pager
~~~

### Recette EX02-C12 · Travail ponctuel

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX02-C13 · Cron récurrent

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX02-C14 · Timer systemd

Installer l’unité du modèle commun, adapter son nom et vérifier sa syntaxe. Un oneshot sans RemainAfterExit peut revenir à inactive après succès.

~~~bash
sudo systemd-analyze verify /etc/systemd/system/ex200-ex02-report.timer
sudo systemctl daemon-reload
sudo systemctl enable --now ex200-ex02-report.timer
sudo journalctl -b -u ex200-ex02-report.timer --no-pager
~~~

### Recette EX02-C15 · Unité de contrôle automatique

Installer l’unité du modèle commun, adapter son nom et vérifier sa syntaxe. Un oneshot sans RemainAfterExit peut revenir à inactive après succès.

~~~bash
sudo systemd-analyze verify /etc/systemd/system/ex200-ex02-check.service
sudo systemctl daemon-reload
sudo systemctl enable --now ex200-ex02-check.service
sudo journalctl -b -u ex200-ex02-check.service --no-pager
~~~

### Recette EX02-C16 · Transaction depuis fichiers

Définir rpm_dir pour les fichiers originaux. Relire l’historique pour associer source, version et identifiant à la transaction.

~~~bash
rpm -K "$rpm_dir/ex200-charlie-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-charlie-common-1.0-1.noarch.rpm"
sudo dnf --disablerepo='*' install "$rpm_dir/ex200-charlie-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-charlie-common-1.0-1.noarch.rpm"
rpm -q ex200-charlie-agent ex200-charlie-common
rpm -V ex200-charlie-agent ex200-charlie-common
sudo dnf history list
test -n "$transaction_id" && sudo dnf history info "$transaction_id"
~~~

### Recette EX02-C17 · Mise à jour signée

Définir rpm_dir pour les fichiers originaux. Relire l’historique pour associer source, version et identifiant à la transaction.

~~~bash
sudo dnf --disablerepo='*' --enablerepo=ex200-ex02-updates upgrade ex200-charlie-agent
rpm -q ex200-charlie-agent ex200-charlie-common
rpm -V ex200-charlie-agent ex200-charlie-common
sudo dnf history list
test -n "$transaction_id" && sudo dnf history info "$transaction_id"
~~~

### Recette EX02-C18 · Atelier CDN distinct

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.
