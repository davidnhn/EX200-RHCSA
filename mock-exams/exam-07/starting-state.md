# État initial réservé · EX07

Une série de symptômes affecte la plateforme Cuivre. Relever les constats intermédiaires, rétablir les fonctions attendues et préserver les données. Préparer sur des snapshots distincts, depuis les consoles et la [copie revue](../../docs/trusted-lab-code.md). L’état se rapproche du contrat suivant avant remise du sujet.

| Composant | Base contrôlée |
| --- | --- |
| Réseau | Seul rhcsa-exam, routes, MAC et DMI attestés. Amorçage P00 hors ligne sur les adresses de la topologie. Conserver le profil d’amorçage et laisser absent le profil final demandé. Préparer la résolution seulement lorsqu’elle sert à un prérequis. |
| Comptes | Compte ordinaire exam-candidate exclu du compte correcteur. Préparer obsolete-07 avec un UID dédié. Réserver UID 46017 et GID 46107. Garder operator07 absent au départ. |
| Services | Rendre SSH disponible pour la préparation en console; n’installer aucun état final évalué. Les unités status, check, report appartiennent à l’examen. Préparer l’archive ou le script uniquement sous forme de données. |
| Dépôts et pairs | Sur infra01, reprendre les constructeurs originaux P06/P08. Vérifier leurs signatures et publier uniquement les contenus approuvés aux URL du projet. Conserver les empreintes avec l’inventaire. Offrir le témoin /lab/welcome.txt. Préparer seulement les paquets dont le sujet dépend. |
| Stockage | A1 ext4 et son témoin restent intacts. Préparer B1 et le VG work initial avec le LV linéaire de 512 Mio et le témoin. B2 est réservée à l’ajout au groupe. Au moment du prévol, conserver l’adresse d’amorçage malgré le futur profil absent. Préparer depuis la console le scénario de récupération GRUB sans injecter de panne de stockage. |
| NFS | Sur infra01 publier /srv/ex200-nfs/ex07 uniquement à 10.200.20.21 en NFSv4, root_squash. Le témoin est « EX07 export ». Aucune vue finale montée sur exam01. |
| Apache | Apache RHEL installé. Le témoin probe.txt sous /srv/ex200-ex07-web contient « EX07 web ». Le port 18207 reste libre si son affectation est évaluée. Quand seul le relais est évalué, préparer un écouteur confiné fonctionnel avec le mapping local. Préparer le backend « EX07 backend » sur infra01, à http://10.200.20.10/ex200-ex07-backend/. Le chemin /holdback.txt reste bloqué par SELinux et les droits Unix autorisent la lecture du témoin. |

Si la zone ex200-ex07 est demandée, sélectionner cette zone du profil interne. Le pair autorisé pour SSH est toujours server02 si le filtrage est évalué; infra01 reste source DNS/NFS/HTTP, sans accès SSH à exam01.

Prérequis de la mise en situation

- Laisser operator07 absent, préparer seulement obsolete-07.
- Pour les gestes de démarrage, garder la console et le snapshot restaurable. Préparer un témoin de session distinct par tentative.
- Installer le certificat de confiance SSH du banc et une clé de contrôle différente de la clé demandée uniquement pour les exercices de témoins. Conserver les clés privées hors dépôt.
- Pour la transaction D07.05, préparer ex200-charlie-agent 1.0-1 et la dépendance signée comme fichiers. Le dépôt HTTP signé fournit la version 2.0-1. Le complément CDN relève d’une séance connectée distincte.
- Émettre « EX07 diagnostic » avec l’identifiant EX07-diag dans le boot de l’évaluation initiale. La collecte est à la charge de l’apprenant.

Exécuter setup.sh sans option pour lire le plan, puis avec --apply pour copier les seules fixtures. Vérifier preflight.sh, les deux preuves de pair et le rapport baseline.sh, qui refuse les résultats finals déjà satisfaits hors exceptions du manifeste. Le préparateur atteste les points manuels et restaure le snapshot si une compétence évaluée est déjà accomplie à tort. Garder hors dépôt les versions des paquets, artefacts signés, empreintes et éventuelles différences approuvées. Après la séance, reset.sh affiche les références de restauration à froid.

Mettre à disposition ex200-charlie-agent et son paquet common en version 1.0-1 comme fichiers signés. Publier leurs versions 2.0-1 sous /lab/rpm/updates/ et remettre au candidat les références de cet atelier. Pour la provenance D07.05, recueillir la transaction de mise à jour en plus de l’état RPM.

Pour la charge, lancer les deux workers fictifs bornés de P11 sous l’identité de lab ordinaire à l’appel du candidat. Capturer PID, UID et instant de départ. Le worker évalué et le témoin ont des identifiants distincts et expirent sans intervention.

## Contrôles de départ du lot 8

Comparer empreintes des fixtures originales, liste des fichiers d’entrée et propriétaire du workspace. Saisir le commit, la version, les heures et les boots dans les fichiers de la séance. Les seules exceptions de départ se trouvent dans le manifeste. La baseline ne doit valider aucune compétence accidentellement préparée.

Récupérer les identités DMI/MAC et les snapshots depuis chaque console, montrer le bon rôle du service, puis déposer les témoins et recueillir l’attestation de disponibilité avant la remise à l’apprenant.

Le relevé initial exige uniquement les partitions keep, pv1. A1 est lisible en ext4 sous le point de recette ou /mnt/ex200-initial-keep. Le LV work de 512 Mio, l’ext4 et le témoin sont en place sur B1. Conserver leurs trois identités.

Préparer /etc/yum.repos.d/EX07-updates.repo avec la section ex200-ex07-updates, l’URL http://10.200.20.10/lab/rpm/updates, enabled=1, gpgcheck=1, repo_gpgcheck=1 et gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-ex200. Fournir l’empreinte publique approuvée. Le paquet final 2.0-1 reste absent au départ.

Publier le témoin EX07 backend à /ex200-ex07-backend/probe.txt sur infra01. Garder httpd_can_network_relay et la permission générale éteints sur exam01 au départ. Le témoin holdback se constate en 403 avec le vrai Apache.
