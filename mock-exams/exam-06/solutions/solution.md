# Corrigé raisonné · EX06

Extension de l’entrepôt Brume. Réserver 18 minutes au plan, 117 à l’exécution et le reste aux preuves et vérifications.
Repérer dès la lecture les gestes manuels et les dépendances. Confirmer les états courants à la remise, puis vérifier les résultats persistants au reboot de contrôle.

[Méthodes, options, vérifications et diagnostics](../../solution-reference.md)

## EX06-C01 · Capturer un flux

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Enregistrer la sortie standard correspondant au contenu intégral de /srv/ex200-exam-input/EX06/source.txt dans /var/lib/ex200-work/EX06/redirected.txt. Préserver les octets et laisser la source en place. [Projet P02](../../../projects/P02-log-analysis/README.md)

## EX06-C02 · Extraire les incidents

Avec grep, la chaîne citée « ERROR » doit désigner le champ voulu, pas une sous-chaîne d’un message. Préserver ordre et octets, puis comparer le résultat à une lecture indépendante de la source.

Contrôle · Écrire dans /var/lib/ex200-work/EX06/errors.txt les lignes de /srv/ex200-exam-input/EX06/events.log dont le niveau est ERROR, dans l’ordre et sans modification. Les champs sont séparés par un espace. [Projet P02](../../../projects/P02-log-analysis/README.md)

## EX06-C03 · Changer de compte

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Depuis la console multi-utilisateur, passer au compte operator06 dans une session de ce compte et montrer l’UID, le groupe principal et le dossier personnel utilisés. L’observateur consigne le passage. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX06-C04 · Éditer un fichier

Préparer la ligne dans un shell ordinaire. Une redirection > crée ou tronque la destination; la comparer à la source ou à la ligne demandée avec cmp ou diff. La redirection est appliquée par le shell.

Contrôle · Créer /var/lib/ex200-work/EX06/notice.txt avec la ligne « EX06 admissible » et un saut de ligne final. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX06-C05 · Créer les liens

ln crée un autre nom du même inode. ln -s crée une référence textuelle, ici relative au dossier. Comparer stat et readlink séparément.

Contrôle · Dans /var/lib/ex200-work/EX06, conserver links-source.txt. Créer links-hard comme lien physique vers ce fichier et links-symbolic comme lien symbolique relatif ciblant exactement links-source.txt. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX06-C06 · Consulter la documentation locale

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retrouver hors ligne une référence pertinente dans man, info et /usr/share/doc. Expliquer une option de vérification de fichier et démontrer son effet dans la séance. [Projet P01](../../../projects/P01-linux-command-line/README.md)

## EX06-C07 · Gérer le paquet d’exercice

Interroger RPM pour comparer Name, Version et Release. Vérifier la clé et effectuer la transaction complète avec DNF depuis les seules sources approuvées. Relire les dépendances, la valeur finale et dnf history.

Contrôle · Installer le paquet ex200-bravo-agent en version 1.0-1 depuis les sources signées de la séance et retirer l’ancien composant ex200-bravo-obsolete s’il est présent. Conserver les dépendances requises. [Projet P06](../../../projects/P06-rpm-package-administration/README.md)

## EX06-C08 · Déployer une application Flatpak

Interroger l’ID et la portée. Installer depuis le remote approuvé, vérifier le runtime, lancer la CLI d’exercice puis retirer seulement l’application de contrôle.

Contrôle · Rendre org.example.Ex200.Checklist et son runtime disponibles dans la portée système. Retirer org.example.Ex200.Inventory de cette portée et observer un lancement de l’application conservée. [Projet P08](../../../projects/P08-flatpak/README.md)

## EX06-C09 · Parcourir des valeurs

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX06/sum.sh. Un argument désigne un fichier d’entiers décimaux non négatifs, un par ligne. Écrire la somme sur une ligne, y compris si la dernière ligne est sans saut final. Entrée invalide ou absente : code 64, aucune sortie standard. [Projet P09](../../../projects/P09-bash-scripting/README.md)

## EX06-C10 · Réutiliser une sortie système

Lire le contrat avant d’écrire. Valider le nombre d’arguments, citer les chemins et les expansions et restituer un code 64 quand la donnée ne permet pas de répondre. Tester fichiers sans LF, doublons, espaces, égalité au seuil et erreur indépendamment du correcteur.

Contrôle · Écrire /var/lib/ex200-work/EX06/lines.sh. Un argument désigne un fichier texte. Consommer le compte produit par une commande système et écrire seulement le nombre de caractères de nouvelle ligne suivi d’un saut de ligne. Pour un appel invalide, un fichier absent ou une erreur de commande : code 64, stdout vide. [Projet P10](../../../projects/P10-admin-toolkit/README.md)

## EX06-C11 · Cible de démarrage ponctuelle

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Depuis la console, démontrer un démarrage ponctuel en rescue.target puis un retour à la cible normale. Conserver le défaut déclaré avant et après. Utiliser uniquement le snapshot dédié. [Projet P14](../../../projects/P14-boot-recovery/README.md)

## EX06-C12 · Modifier la priorité

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Porter le NI du worker CPU de la séance à 12 avant de l’arrêter. Relever l’identité du worker et la valeur effective pendant son exécution. [Projet P11](../../../projects/P11-process-performance/README.md)

## EX06-C13 · Retrouver un événement

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Retrouver le message « EX06 diagnostic » de l’identifiant EX06-diag dans le boot courant. Montrer la priorité et l’horodatage au correcteur. [Projet P13](../../../projects/P13-system-logging/README.md)

## EX06-C14 · Service de statut

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Rendre ex200-ex06-status.service actif et joignable sur le port TCP 18406 d’exam01. GET /status.txt renvoie « EX06 status » suivi d’un saut de ligne. Démontrer un arrêt puis un démarrage observables. [Projet P12](../../../projects/P12-systemd-services/README.md)

## EX06-C15 · Gérer les PV

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Les partitions B1 et B2 désignées sont deux PV avec identités distinctes. [Projet P18](../../../projects/P18-lvm/README.md)

## EX06-C16 · Créer et retirer un PV temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Lors d’un essai séparé du snapshot, créer et retirer le PV temporaire B3 vide hors VG, puis démontrer l’absence de signature du PV retiré. [Projet P18](../../../projects/P18-lvm/README.md)

## EX06-C17 · Gérer les LV

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Dans ex200-ex06, livrer le LV linéaire work de 1792 Mio. [Projet P18](../../../projects/P18-lvm/README.md)

## EX06-C18 · Créer et retirer un LV temporaire

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Démontrer la création et la suppression d’un LV temporaire vide du même groupe sans toucher aux volumes utilisés. [Projet P18](../../../projects/P18-lvm/README.md)

## EX06-C19 · Ajout non destructif et swap

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Ajouter la swap sur A4 et la retrouver active après redémarrage. Vérifier le témoin de A1 sous /mnt/ex200-ex06-keep. L’état de référence du témoin doit rester inchangé au fil des ajouts. [Projet P19](../../../projects/P19-mounts-swap/README.md)

## EX06-C20 · Accéder à un export NFS

Comparer la source réelle et la version de protocole. Pour une carte indirecte, vérifier master, racine et clé, puis déclencher depuis l’identité autorisée. Un montage hard peut rester bloqué au noyau, utiliser la console et rétablir la source.

Contrôle · Monter 10.200.20.10:/srv/ex200-nfs/ex06 sur /mnt/ex200-ex06-nfs en NFSv4.2, hard,nodev,nosuid. Lire le témoin « EX06 export ». Observer le démontage, puis restaurer la vue pour la correction. [Projet P20](../../../projects/P20-nfs-autofs/README.md)

## EX06-C21 · Agrandir le LV et ext4

Distinguer média, ascendance, signature et état monté. Corréler UUID, port, by-id et capacité, puis vérifier restauration et état initial. Demander une confirmation séparée avant toute mutation. Après changement, lire les capacités des deux couches et relire le témoin.

Contrôle · Agrandir le LV work de ex200-ex06 à 1792 Mio et le FS ext4 jusqu’à sa capacité disponible. Conserver le témoin initial à /mnt/ex200-ex06-lv/witness.txt, monter avec nodev,nosuid et vérifier intégrité, taille et disponibilité après reboot. Faire relever les identités, la taille et l’empreinte du témoin avant extension. [Projet P18](../../../projects/P18-lvm/README.md)

## EX06-C22 · Unité de contrôle automatique

Vérifier la définition et ses dépendances, puis la relire dans systemd. start agit maintenant, enable crée la liaison durable. Tester le véritable effet et, après le nouveau boot, sans geste de correction.

Contrôle · Activer ex200-ex06-check.service au démarrage. Son exécution réussie produit /var/lib/ex200-work/EX06/ready.txt contenant « EX06 ready ». Arrêter et démarrer l’unité en séance puis confirmer l’effet après reboot. [Projet P12](../../../projects/P12-systemd-services/README.md)

## EX06-C23 · Synchroniser en réseau isolé

Configurer une seule source persistante vers infra01 avec iburst. Vérifier chronyc sources, l’état de sélection, tracking et le stratum avant et après reboot. La référence de lab est indépendante d’UTC.

Contrôle · Configurer Chrony pour sélectionner 10.200.20.10, référence de lab de stratum 10. Le client doit être synchronisé en stratum 11 et l’échantillon récent après reboot. [Projet P16](../../../projects/P16-time-synchronization/README.md)

## EX06-C24 · Transaction depuis fichiers

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Installer localement ex200-charlie-agent 1.0-1 et la dépendance signée depuis les fichiers fournis. Conserver le plan et l’identifiant d’historique avant et après. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX06-C25 · Mise à jour signée

Interroger RPM pour comparer Name, Version et Release. Vérifier la clé et effectuer la transaction complète avec DNF depuis les seules sources approuvées. Relire les dépendances, la valeur finale et dnf history.

Contrôle · Mettre à jour ex200-charlie-agent en 2.0-1 depuis le dépôt HTTP signé de la séance et conserver l’origine de la transaction. La base RPM doit conserver cette version. Relever l’identifiant DNF et l’origine ex200-ex06-updates. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX06-C26 · Atelier CDN distinct

Suivre la recette correspondant au projet lié. Enregistrer identité, horodatage et effet réel de l’action, puis le rapprocher du boot de la tentative. Observer les étapes intermédiaires avec l’évaluateur.

Contrôle · Hors chronomètre et hors segment d’examen, exécuter le complément CDN sur la seule VM autorisée par la souscription. L’observateur vérifie version et provenance. En absence de souscription, cette partie reste non évaluée. [Projet P07](../../../projects/P07-rpm-repository/README.md)

## EX06-C27 · Résolution du nom

Distinguer hostnamectl, accès NSS et réponse du DNS. Tester A et AAAA via le résolveur configuré et explicitement sur infra01. Une ligne /etc/hosts peut masquer un défaut. Conserver l’autorité du profil NetworkManager.

Contrôle · Configurer le nom statique ex06.lab.test. Le DNS d’infra01, le résolveur configuré et NSS doivent renvoyer les adresses de l’examen. Aucune entrée locale ne doit masquer ce nom. Observer après reboot. [Projet P21](../../../projects/P21-network-configuration/README.md)

## EX06-C28 · Filtrage des deux sources

Vérifier réseau, rôle et preuve du pair. Faire le test depuis la source prévue et relever la décision et sa raison. Pour SSH, vérifier le pin en console, sélectionner la clé attendue et interdire tout repli. Distinguer identité, refus réseau et refus d’authentification.

Contrôle · Le port SSH 22 d’exam01 accepte server02 et refuse infra01 en IPv4 et IPv6. Confronter les décisions à la route source, au vrai service et à la règle effective de firewalld. Rejouer après reboot. [Projet P22](../../../projects/P22-ssh-firewall/README.md)

## EX06-C29 · Vieillissement de mot de passe

Configurer le mot de passe par saisie interactive. chage -m 1 -M 60 -W 7 fixe minimum, maximum et avertissement. Vérifier par chage -l sans afficher /etc/shadow ni hash.

Contrôle · Sous le compte operator06, configurer un mot de passe de séance actif, minimum 1 jour, maximum 60 et avertissement 7. Le secret reste privé. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX06-C30 · Délégation ciblée

Éditer une règle dédiée via visudo -f. Désigner commande absolue et arguments exacts. Vérifier visudo -c et sudo -l -U COMPTE sur commande positive et négative.

Contrôle · Permettre à operator06 de consulter avec sudo « /usr/bin/systemctl --no-pager status sshd.service ». L’exécution de /usr/bin/id sous sudo doit être refusée. Préserver les délégations existantes. Limiter cette identité aux groupes operator06 et à cette seule règle sudo. [Projet P04](../../../projects/P04-users-groups/README.md)

## EX06-C31 · Masque de création

Configurer umask 027 pour l’identité prévue lors d’une vraie session de connexion. Comparer un fichier et un répertoire nouvellement créés. Les objets préexistants gardent leur mode.

Contrôle · Dans une nouvelle session de connexion exam-candidate, le masque par défaut est 0027. Vérifier l’effet sur un nouveau fichier et un nouveau répertoire sans toucher aux modes existants. [Projet P05](../../../projects/P05-permissions/README.md)

## EX06-C32 · Enforcing et permissive

Sur l’invité de lab identifié et isolé, vérifier le mode déclaré et le mode réel. Toute observation permissive est brève, en console et avec retour immédiat à enforcing.

Contrôle · Observer le passage contrôlé au mode permissif et le retour immédiat à enforcing sur le snapshot autorisé. Le mode courant et la configuration pour le prochain boot doivent être enforcing. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX06-C33 · Restaurer le contexte de chemin

Comparer le domaine du processus avec ps -eZ et le type du fichier avec ls -Z. Rechercher la règle de chemin, définir l’exception persistante de ce dossier si nécessaire, puis appliquer restorecon. Rejouer matchpathcon et la vraie requête.

Contrôle · Rétablir le contexte httpd_sys_content_t attendu de /srv/ex200-ex06-web/probe.txt. La politique effective de chemin et le type réel doivent coïncider aussi après reboot. [Projet P23](../../../projects/P23-selinux-fundamentals/README.md)

## EX06-C34 · Relais inverse restreint

Confronter le backend direct et le relais. Après le refus name_connect attribué au vrai processus et à l’instant, tester httpd_can_network_relay puis sa persistance. Contrôler la portée, la réponse et le maintien de l’autre refus.

Contrôle · Le chemin /relay/probe.txt du port 18206 doit relayer exclusivement le témoin « EX06 backend » d’infra01. Rendre persistant le booléen de relais ciblé. Garder la permission générale de connexion à off et /holdback.txt inaccessible (HTTP 403). [Projet P24](../../../projects/P24-selinux-web-server/README.md)

## EX06-C35 · Observer le mode permissif transitoire

Identifier le snapshot et garder la console. Lire getenforce, puis effectuer le passage temporaire sous le regard de l’évaluateur. Utiliser setenforce 0 pour le mode courant permissif et setenforce 1 pour reprendre enforcing. Le fichier /etc/selinux/config fixe le défaut du prochain boot. Observer le résultat du service seulement après le retour à enforcing. [Recette P23](../../../projects/P23-selinux-fundamentals/03-guided-lab.md)

## Grille de révision

| Critère | Objectif | Projet |
| --- | --- | --- |
| EX06-C01 | D01.02 | P02 |
| EX06-C02 | D01.03 | P02 |
| EX06-C03 | D01.05 | P04 |
| EX06-C04 | D01.07 | P01 |
| EX06-C05 | D01.09 | P01 |
| EX06-C06 | D01.11 | P01 |
| EX06-C07 | D02.02 | P06 |
| EX06-C08 | D02.04 | P08 |
| EX06-C09 | D03.02 | P09 |
| EX06-C10 | D03.04 | P10 |
| EX06-C11 | D04.02 | P14 |
| EX06-C12 | D04.05 | P11 |
| EX06-C13 | D04.07 | P13 |
| EX06-C14 | D04.09 | P12 |
| EX06-C15 | D05.02 | P18 |
| EX06-C16 | D05.02 | P18 |
| EX06-C17 | D05.04 | P18 |
| EX06-C18 | D05.04 | P18 |
| EX06-C19 | D05.06 | P19 |
| EX06-C20 | D06.02 | P20 |
| EX06-C21 | D06.04 | P18 |
| EX06-C22 | D07.02 | P12 |
| EX06-C23 | D07.04 | P16 |
| EX06-C24 | D07.05 | P07 |
| EX06-C25 | D07.05 | P07 |
| EX06-C26 | D07.05 | P07 |
| EX06-C27 | D08.02 | P21 |
| EX06-C28 | D08.04 | P22 |
| EX06-C29 | D09.02 | P04 |
| EX06-C30 | D09.04 | P04 |
| EX06-C31 | D10.02 | P05 |
| EX06-C32 | D10.04 | P23 |
| EX06-C33 | D10.06 | P23 |
| EX06-C34 | D10.08 | P24 |
| EX06-C35 | D10.04 | P23 |

## Mise en œuvre et contrôles

Les exemples partent de la VM et du snapshot du sujet. Exécuter les tâches utilisateur sous le compte ordinaire. Le prévol de stockage précède toute mutation. Renseigner les variables du sujet depuis les données et consoles approuvées.

[Programmes Bash, unités et opérations de stockage détaillés](../../solution-reference.md)

### Recette EX06-C01 · Capturer un flux

La redirection du shell écrit le fichier. Relire les octets et le saut final.

~~~bash
cat -- /srv/ex200-exam-input/EX06/source.txt > /var/lib/ex200-work/EX06/redirected.txt
cmp -- /srv/ex200-exam-input/EX06/source.txt /var/lib/ex200-work/EX06/redirected.txt
~~~

### Recette EX06-C02 · Extraire les incidents

Comparer le champ du niveau. Le message peut lui-même contenir ERROR.

~~~bash
awk '$2 == "ERROR"' /srv/ex200-exam-input/EX06/events.log > /var/lib/ex200-work/EX06/errors.txt
nl -ba /var/lib/ex200-work/EX06/errors.txt
~~~

### Recette EX06-C03 · Changer de compte

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX06-C04 · Éditer un fichier

La redirection du shell écrit le fichier. Relire les octets et le saut final.

~~~bash
printf '%s\n' 'EX06 admissible' > /var/lib/ex200-work/EX06/notice.txt
cat -- /var/lib/ex200-work/EX06/notice.txt
~~~

### Recette EX06-C05 · Créer les liens

L’inode est partagé par le lien dur. La cible du lien symbolique est relative à son propre répertoire.

~~~bash
cd -- /var/lib/ex200-work/EX06
ln -- links-source.txt links-hard
ln -s -- links-source.txt links-symbolic
stat -c '%d:%i %h' -- links-source.txt links-hard
readlink -- links-symbolic
~~~

### Recette EX06-C06 · Consulter la documentation locale

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX06-C07 · Gérer le paquet d’exercice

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

### Recette EX06-C08 · Déployer une application Flatpak

Vérifier la portée et l’origine. Désinstaller seulement le témoin et lancer l’application en compte ordinaire.

~~~bash
sudo flatpak install --system ex200-ex06 org.example.Ex200.Checklist//stable
sudo flatpak uninstall --system org.example.Ex200.Inventory
flatpak info --system --show-origin --show-runtime org.example.Ex200.Checklist
flatpak run --system org.example.Ex200.Checklist
~~~

### Recette EX06-C09 · Parcourir des valeurs

Écrire sous le compte ordinaire à partir du programme complet D03.02 de la référence commune. Rejouer syntaxe, arité, cas limites et espaces.

~~~bash
bash -n -- /var/lib/ex200-work/EX06/sum.sh
test -r /var/lib/ex200-work/EX06/sum.sh
~~~

### Recette EX06-C10 · Réutiliser une sortie système

Écrire sous le compte ordinaire à partir du programme complet D03.04 de la référence commune. Rejouer syntaxe, arité, cas limites et espaces.

~~~bash
bash -n -- /var/lib/ex200-work/EX06/lines.sh
test -r /var/lib/ex200-work/EX06/lines.sh
~~~

### Recette EX06-C11 · Cible de démarrage ponctuelle

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX06-C12 · Modifier la priorité

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX06-C13 · Retrouver un événement

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX06-C14 · Service de statut

Installer l’unité du modèle commun, adapter son nom et vérifier sa syntaxe. Un oneshot sans RemainAfterExit peut revenir à inactive après succès.

~~~bash
sudo systemd-analyze verify /etc/systemd/system/ex200-ex06-status.service
sudo systemctl daemon-reload
sudo systemctl enable --now ex200-ex06-status.service
sudo journalctl -b -u ex200-ex06-status.service --no-pager
~~~

### Recette EX06-C15 · Gérer les PV

Pour pv, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX06-C16 · Créer et retirer un PV temporaire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX06-C17 · Gérer les LV

Pour lv, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
sudo lvs -o lv_name,lv_uuid,lv_size,devices ex200-ex06
~~~

### Recette EX06-C18 · Créer et retirer un LV temporaire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX06-C19 · Ajout non destructif et swap

Pour swap, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
findmnt --verify
~~~

### Recette EX06-C20 · Accéder à un export NFS

Ajouter la ligne à fstab. _netdev ordonne le montage après le réseau. Confirmer le point précis avant et après reboot.

~~~bash
# 10.200.20.10:/srv/ex200-nfs/ex06 /mnt/ex200-ex06-nfs nfs vers=4.2,hard,nodev,nosuid,_netdev 0 0
sudo findmnt --verify
sudo systemctl daemon-reload
sudo mount -- /mnt/ex200-ex06-nfs
cat -- /mnt/ex200-ex06-nfs/witness.txt
~~~

### Recette EX06-C21 · Agrandir le LV et ext4

Pour grow, appliquer le plan du sujet et la recette stockage de la référence. Définir A, B et les partitions depuis les seuls chemins approuvés. Relire identités et témoins avant la mutation.

~~~bash
sudo lsblk -o NAME,TYPE,SIZE,FSTYPE,PARTUUID,UUID,MOUNTPOINTS -- "$A" "$B"
sudo pvs -o pv_name,pv_uuid,vg_name,vg_uuid
sudo vgs -o vg_name,vg_uuid,pv_count,vg_free
sudo lvs -o lv_name,lv_uuid,lv_size,devices ex200-ex06
~~~

### Recette EX06-C22 · Unité de contrôle automatique

Installer l’unité du modèle commun, adapter son nom et vérifier sa syntaxe. Un oneshot sans RemainAfterExit peut revenir à inactive après succès.

~~~bash
sudo systemd-analyze verify /etc/systemd/system/ex200-ex06-check.service
sudo systemctl daemon-reload
sudo systemctl enable --now ex200-ex06-check.service
sudo journalctl -b -u ex200-ex06-check.service --no-pager
~~~

### Recette EX06-C23 · Synchroniser en réseau isolé

Déclarer server 10.200.20.10 iburst dans chrony.conf. Vérifier la sélection et la convergence.

~~~bash
sudo chronyd -p
sudo systemctl restart chronyd.service
chronyc -n sources -v
chronyc tracking
~~~

### Recette EX06-C24 · Transaction depuis fichiers

Définir rpm_dir pour les fichiers originaux. Relire l’historique pour associer source, version et identifiant à la transaction.

~~~bash
rpm -K "$rpm_dir/ex200-charlie-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-charlie-common-1.0-1.noarch.rpm"
sudo dnf --disablerepo='*' install "$rpm_dir/ex200-charlie-agent-1.0-1.noarch.rpm" "$rpm_dir/ex200-charlie-common-1.0-1.noarch.rpm"
rpm -q ex200-charlie-agent ex200-charlie-common
rpm -V ex200-charlie-agent ex200-charlie-common
sudo dnf history list
test -n "$transaction_id" && sudo dnf history info "$transaction_id"
~~~

### Recette EX06-C25 · Mise à jour signée

Définir rpm_dir pour les fichiers originaux. Relire l’historique pour associer source, version et identifiant à la transaction.

~~~bash
sudo dnf --disablerepo='*' --enablerepo=ex200-ex06-updates upgrade ex200-charlie-agent
rpm -q ex200-charlie-agent ex200-charlie-common
rpm -V ex200-charlie-agent ex200-charlie-common
sudo dnf history list
test -n "$transaction_id" && sudo dnf history info "$transaction_id"
~~~

### Recette EX06-C26 · Atelier CDN distinct

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.

### Recette EX06-C27 · Résolution du nom

Définir profile avec le nom du profil actif. Vérifier NSS et chaque réponse directe du DNS d’infra01.

~~~bash
sudo hostnamectl set-hostname ex06.lab.test
nmcli con mod "$profile" ipv4.dns 10.200.20.10 ipv6.dns fd52:4853:4100:20::10
nmcli con up "$profile"
getent ahostsv4 ex06.lab.test
dig @10.200.20.10 ex06.lab.test A +short
dig @fd52:4853:4100:20::10 ex06.lab.test AAAA +short
~~~

### Recette EX06-C28 · Filtrage des deux sources

Travailler depuis le pair indiqué. Vérifier la clé d’hôte ou la source de l’accès, puis consigner résultat nominal et contrôle négatif dans deux familles.

~~~bash
ip -br address
cat /proc/sys/kernel/random/boot_id
# Pour un transfert, comparer sha256sum sur les deux rôles.
~~~

### Recette EX06-C29 · Vieillissement de mot de passe

Saisir le mot de passe de lab interactivement. Observer uniquement l’âge et la politique.

~~~bash
sudo passwd operator06
sudo chage -m 1 -M 60 -W 7 operator06
sudo chage -l operator06
~~~

### Recette EX06-C30 · Délégation ciblée

Éditer seulement le fragment de séance. Vérifier toute la politique et les groupes. L’option --no-pager écarte les fonctions interactives du pager.

~~~bash
sudo visudo -f /etc/sudoers.d/ex06-operator
# operator06 ALL=(root) /usr/bin/systemctl --no-pager status sshd.service
sudo visudo -c
sudo -l -U operator06
id -Gn -- operator06
~~~

### Recette EX06-C31 · Masque de création

Placer umask 027 dans la configuration de connexion qui s’applique au compte. Vérifier uniquement dans une nouvelle session.

~~~bash
umask
probe=$(mktemp -d)
: >"$probe/file"
mkdir "$probe/dir"
stat -c "%a %F" "$probe/file" "$probe/dir"
rmdir "$probe/dir"
rm -- "$probe/file"
rmdir "$probe"
~~~

### Recette EX06-C32 · Enforcing et permissive

Relever le mode courant et la valeur déclarée. Le passage permissif est réservé à la console isolée en présence de l’évaluateur.

~~~bash
getenforce
grep -E '^SELINUX=' /etc/selinux/config
sudo setenforce 1
sestatus
~~~

### Recette EX06-C33 · Restaurer le contexte de chemin

Comparer règle de chemin, processus et type réel. Corriger le type durable si la règle n’existe pas et appliquer restorecon.

~~~bash
ls -Zd -- /srv/ex200-ex06-web/probe.txt
matchpathcon /srv/ex200-ex06-web/probe.txt
ps -eZ | grep httpd_t
sudo restorecon -v -- /srv/ex200-ex06-web/probe.txt
~~~

### Recette EX06-C34 · Relais inverse restreint

Vérifier les associations existantes avant d’ajouter une politique et garder le mode enforcing. Comparer les requêtes positives et le refus témoin.

~~~bash
sudo setsebool -P httpd_can_network_relay on
sudo httpd -t
sudo systemctl reload httpd.service
getenforce
curl --noproxy '*' -i http://10.200.20.21:18206/relay/probe.txt
~~~

### Recette EX06-C35 · Observer le mode permissif transitoire

Consigner le geste en cours d’exercice avec le rôle, l’heure, le boot et le témoin. Rejouer le contre-exemple du scénario.
