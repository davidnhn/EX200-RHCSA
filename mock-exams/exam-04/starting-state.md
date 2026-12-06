# État initial réservé · EX04

Le portail d’atelier est réservé aux rôles sur un réseau interne. Établissez deux familles de connectivité et conservez les refus attendus. Préparer sur des snapshots distincts, depuis les consoles et la [copie revue](../../docs/trusted-lab-code.md). L’état se rapproche du contrat suivant avant remise du sujet.

| Composant | Base contrôlée |
| --- | --- |
| Réseau | Seul rhcsa-exam, routes, MAC et DMI attestés. Amorçage P00 hors ligne sur les adresses de la topologie. Le profil final n’est pas encore créé. Le DNS d’infra01 connaît le FQDN du sujet; le client reste à régler. |
| Comptes | Compte ordinaire exam-candidate indépendant du correcteur. Si le sujet implique operator04, préparer cette identité avec UID 46014 et la laisser verrouillée jusqu’à son activité. Préserver les groupes du snapshot. |
| Services | Rendre SSH disponible pour la préparation en console; n’installer aucun état final évalué. Les unités status, check, report appartiennent à l’examen. Préparer l’archive ou le script uniquement sous forme de données. |
| Dépôts et pairs | Sur infra01, reprendre les constructeurs originaux P06/P08. Vérifier leurs signatures et publier uniquement les contenus approuvés aux URL du projet. Conserver les empreintes avec l’inventaire. Offrir le témoin /lab/welcome.txt. Préparer seulement les paquets dont le sujet dépend. |
| Stockage | Aucun changement des médias. |
| NFS | Garder l’état nominal, non évalué. |
| Apache | L’Apache RHEL est installé. Le port 18204 reste libre et non associé localement. Fichier de référence « EX04 web » sous /srv/ex200-ex04-web/probe.txt. Backend « EX04 backend » sur infra01 et témoin holdback distinct; compléter un ProxyPass de destination locale fixe, sans proxy direct. |

Si la zone ex200-ex04 est demandée, sélectionner cette zone du profil interne. Le pair autorisé pour SSH est toujours server02 si le filtrage est évalué; infra01 reste source DNS/NFS/HTTP, sans accès SSH à exam01.

## Prérequis particuliers


Exécuter setup.sh sans option pour lire le plan, puis avec --apply pour copier les seules fixtures. Vérifier preflight.sh, les deux preuves de pair et le rapport baseline.sh, qui refuse les résultats finals déjà satisfaits hors exceptions du manifeste. Le préparateur atteste les points manuels et restaure le snapshot si une compétence évaluée est déjà accomplie à tort. Garder hors dépôt les versions des paquets, artefacts signés, empreintes et éventuelles différences approuvées. Après la séance, reset.sh affiche les références de restauration à froid.

Pour SSH, terminer la préparation depuis la console, puis laisser sshd.service installé, arrêté et désactivé sur exam01. Prévoir la session candidate et la sonde de pair après l’activation demandée. Conserver les clés publiques approuvées hors des résultats évalués.

## Contrôles de départ du lot 8

Comparer empreintes des fixtures originales, liste des fichiers d’entrée et propriétaire du workspace. Saisir le commit, la version, les heures et les boots dans les fichiers de la séance. Les seules exceptions de départ se trouvent dans le manifeste. La baseline ne doit valider aucune compétence accidentellement préparée.

Récupérer les identités DMI/MAC et les snapshots depuis chaque console, montrer le bon rôle du service, puis déposer les témoins et recueillir l’attestation de disponibilité avant la remise à l’apprenant.

Publier le témoin EX04 backend à /ex200-ex04-backend/probe.txt sur infra01. Garder httpd_can_network_relay et la permission générale éteints sur exam01 au départ. Le témoin holdback se constate en 403 avec le vrai Apache.
