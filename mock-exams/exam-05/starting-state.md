# État initial réservé · EX05

Un nouveau serveur doit accueillir les équipes Amarante. Mettre en service les accès, les volumes et le portail sur la nouvelle machine. Préparer sur des snapshots distincts, depuis les consoles et la [copie revue](../../docs/trusted-lab-code.md). L’état se rapproche du contrat suivant avant remise du sujet.

| Composant | Base contrôlée |
| --- | --- |
| Réseau | Seul rhcsa-exam, routes, MAC et DMI attestés. Amorçage P00 hors ligne sur les adresses de la topologie. Conserver le profil d’amorçage et laisser absent le profil final demandé. Préparer la résolution seulement lorsqu’elle sert à un prérequis. |
| Comptes | Compte ordinaire exam-candidate exclu du compte correcteur. Préparer obsolete-05 avec un UID dédié. Réserver UID 46015 et GID 46105. Garder operator05 absent au départ. |
| Services | Rendre SSH disponible pour la préparation en console; n’installer aucun état final évalué. Les unités status, check, report appartiennent à l’examen. Préparer l’archive ou le script uniquement sous forme de données. |
| Dépôts et pairs | Sur infra01, reprendre les constructeurs originaux P06/P08. Vérifier leurs signatures et publier uniquement les contenus approuvés aux URL du projet. Conserver les empreintes avec l’inventaire. Offrir le témoin /lab/welcome.txt. Préparer seulement les paquets dont le sujet dépend. |
| Stockage | A1 ext4 et témoin en place. A2, A3, A4, B1 et B2 sont réservés au plan. Aucun PV, VG ni point de montage final. Préparer à part l’export autofs et un noyau de secours testé. Le serveur démarre initialement vers graphical.target. |
| NFS | Sur infra01 publier /srv/ex200-nfs/ex05 à la seule source 10.200.20.21 en NFSv4.2, root_squash. Le témoin est « EX05 export ». Aucune vue finale montée sur exam01. |
| Apache | Apache RHEL installé. Le témoin probe.txt sous /srv/ex200-ex05-web contient « EX05 web ». Le port 18205 reste libre si son affectation est évaluée. Quand seul le relais est évalué, préparer un écouteur confiné fonctionnel avec le mapping local. Préparer le backend « EX05 backend » sur infra01, à http://10.200.20.10/ex200-ex05-backend/. Le chemin /holdback.txt reste bloqué par SELinux et les droits Unix autorisent la lecture du témoin. |

Si la zone ex200-ex05 est demandée, sélectionner cette zone du profil interne. Le pair autorisé pour SSH est toujours server02 si le filtrage est évalué; infra01 reste source DNS/NFS/HTTP, sans accès SSH à exam01.

Prérequis de la mise en situation

- Laisser operator05 absent, préparer seulement obsolete-05. Créer le groupe de test uniquement après la remise si sa création est évaluée.
- Pour les gestes de démarrage, garder la console et le snapshot restaurable. Préparer un témoin de session distinct par tentative.
- Installer le certificat de confiance SSH du banc et une clé de contrôle différente de la clé demandée uniquement pour les exercices de témoins. Conserver les clés privées hors dépôt.
- Pour la transaction D07.05, préparer ex200-charlie-agent 1.0-1 et la dépendance signée comme fichiers. Le dépôt HTTP signé fournit la version 2.0-1. Le complément CDN relève d’une séance connectée distincte.

Exécuter setup.sh sans option pour lire le plan, puis avec --apply pour copier les seules fixtures. Vérifier preflight.sh, les deux preuves de pair et le rapport baseline.sh, qui refuse les résultats finals déjà satisfaits hors exceptions du manifeste. Le préparateur atteste les points manuels et restaure le snapshot si une compétence évaluée est déjà accomplie à tort. Garder hors dépôt les versions des paquets, artefacts signés, empreintes et éventuelles différences approuvées. Après la séance, reset.sh affiche les références de restauration à froid.

Pour le journal persistant, fournir un service journal fonctionnel. Le candidat crée lui-même l’événement cycle et choisit la persistance.

Mettre à disposition ex200-charlie-agent et son paquet common en version 1.0-1 comme fichiers signés. Publier leurs versions 2.0-1 sous /lab/rpm/updates/ et remettre au candidat les références de cet atelier. Pour la provenance D07.05, recueillir la transaction de mise à jour en plus de l’état RPM.

Pour SSH, terminer la préparation depuis la console, puis laisser sshd.service installé, arrêté et désactivé sur exam01. Prévoir la session candidate et la sonde de pair après l’activation demandée. Conserver les clés publiques approuvées hors des résultats évalués.

Pour la charge, lancer les deux workers fictifs bornés de P11 sous l’identité de lab ordinaire à l’appel du candidat. Capturer PID, UID et instant de départ. Le worker évalué et le témoin ont des identifiants distincts et expirent sans intervention.

## Contrôles de départ du lot 8

Comparer empreintes des fixtures originales, liste des fichiers d’entrée et propriétaire du workspace. Saisir le commit, la version, les heures et les boots dans les fichiers de la séance. Les seules exceptions de départ se trouvent dans le manifeste. La baseline ne doit valider aucune compétence accidentellement préparée.

Récupérer les identités DMI/MAC et les snapshots depuis chaque console, montrer le bon rôle du service, puis déposer les témoins et recueillir l’attestation de disponibilité avant la remise à l’apprenant.

Le relevé initial exige uniquement les partitions keep. A1 est lisible en ext4 sous le point de recette ou /mnt/ex200-initial-keep. Le LV work n’existe pas à la remise. Si le sujet demande de le croître, relever le témoin dès sa création à 512 Mio.

Préparer /etc/yum.repos.d/EX05-updates.repo avec la section ex200-ex05-updates, l’URL http://10.200.20.10/lab/rpm/updates, enabled=1, gpgcheck=1, repo_gpgcheck=1 et gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-ex200. Fournir l’empreinte publique approuvée. Le paquet final 2.0-1 reste absent au départ.

Laisser l’automontage du chemin final absent. Le nom de carte et son option de timeout peuvent être vérifiés au moment du cycle. Réserver une phase assez longue pour l’expiration et le deuxième accès.
