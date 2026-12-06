# État initial réservé · EX02

Une équipe de veille vous remet un dépôt interne, un flux et une fenêtre de travaux récurrents. Remettez la collecte en service. Préparer sur des snapshots distincts, depuis les consoles et la [copie revue](../../docs/trusted-lab-code.md). L’état se rapproche du contrat suivant avant remise du sujet.

| Composant | Base contrôlée |
| --- | --- |
| Réseau | Seul rhcsa-exam, routes, MAC et DMI attestés. Amorçage P00 hors ligne sur les adresses de la topologie. Conserver le profil d’amorçage. Préparer la résolution seulement lorsqu’elle sert à un prérequis. |
| Comptes | Compte ordinaire exam-candidate indépendant du correcteur. Si le sujet implique operator02, préparer cette identité avec UID 46012 et la laisser verrouillée jusqu’à son activité. Préserver les groupes du snapshot. |
| Services | Rendre SSH disponible pour la préparation en console; n’installer aucun état final évalué. Les unités status, check, report appartiennent à l’examen. Préparer l’archive ou le script uniquement sous forme de données : aucun livrable évalué pré-écrit. |
| Dépôts et pairs | Sur infra01, reprendre les constructeurs originaux P06/P08. Vérifier leurs signatures et publier uniquement les contenus approuvés aux URL du projet. Conserver les empreintes avec l’inventaire. Offrir le témoin /lab/welcome.txt. Le paquet ex200-bravo-agent est absent. Installer l’ancien témoin obsolete seulement si l’exercice demande son retrait. |
| Stockage | Aucun changement des médias. |
| NFS | Garder l’état nominal, non évalué. |
| Apache | N’ouvrir aucun port d’atelier hors besoin. |

Si le sujet note la zone ex200-ex02, sélectionner cette zone du profil interne et préparer les règles SSH seulement lorsqu’elles constituent un prérequis et ne sont pas évaluées pour ce jeu. Le pair autorisé pour SSH est toujours server02 si le filtrage est évalué; infra01 reste source DNS/NFS/HTTP, sans accès SSH à exam01.

## Prérequis particuliers
émettre sur exam01 un événement via logger -t EX02-diag avec « EX02 diagnostic » au boot de tentative. Le témoin de persistance est produit pendant la tentative.

Exécuter setup.sh sans option pour lire le plan, puis avec --apply pour copier les seules fixtures. Vérifier preflight.sh, les deux preuves de pair et le rapport baseline.sh, qui refuse les résultats finals déjà satisfaits hors exceptions du manifeste. Le préparateur atteste les points manuels et restaure le snapshot si une compétence évaluée est déjà accomplie à tort. Garder hors dépôt les versions des paquets, artefacts signés, empreintes et éventuelles différences approuvées. Après la séance, reset.sh affiche les références de restauration à froid.

Mettre à disposition ex200-charlie-agent et son paquet common en version 1.0-1 comme fichiers signés. Publier leurs versions 2.0-1 sous /lab/rpm/updates/ et remettre au candidat les références de cet atelier. Pour la provenance D07.05, recueillir la transaction de mise à jour en plus de l’état RPM.

Pour Flatpak, préinstaller le seul témoin à retirer et vérifier que la portée utilisateur ne contient aucune copie de l’application. L’application finale est Checklist, disponible dans le remote signé de génération v1. Dans EX02, installer le témoin Relay au moyen d’un remote provisoire puis retirer ce remote de préparation.

## Contrôles de départ du lot 8

Comparer empreintes des fixtures originales, liste des fichiers d’entrée et propriétaire du workspace. Saisir le commit, la version, les heures et les boots dans les fichiers de la séance. Les seules exceptions de départ se trouvent dans le manifeste. La baseline ne doit valider aucune compétence accidentellement préparée.

Récupérer les identités DMI/MAC et les snapshots depuis chaque console, montrer le bon rôle du service, puis déposer les témoins et recueillir l’attestation de disponibilité avant la remise à l’apprenant.

Préparer /etc/yum.repos.d/EX02-updates.repo avec la section ex200-ex02-updates, l’URL http://10.200.20.10/lab/rpm/updates, enabled=1, gpgcheck=1, repo_gpgcheck=1 et gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-ex200. Fournir l’empreinte publique approuvée. Le paquet final 2.0-1 reste absent au départ.
