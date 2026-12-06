# État initial réservé · EX03

Mercure ajoute des capacités au serveur qui héberge ses relevés. Conserver les données de départ et rendre visibles les nouvelles capacités et l’export. Préparer sur des snapshots distincts, depuis les consoles et la [copie revue](../../docs/trusted-lab-code.md). L’état se rapproche du contrat suivant avant remise du sujet.

| Composant | Base contrôlée |
| --- | --- |
| Réseau | Seul rhcsa-exam, routes, MAC et DMI attestés. Amorçage P00 hors ligne sur les adresses de la topologie. Conserver le profil d’amorçage. Préparer la résolution seulement lorsqu’elle sert à un prérequis. |
| Comptes | Compte ordinaire exam-candidate indépendant du correcteur. Préparer atelier03 GID 46103 et des identités distinctes pour le test de collaboration. Le jeu ne dépend d’aucun opérateur numéroté. |
| Services | Rendre SSH disponible pour la préparation en console; n’installer aucun état final évalué. Les unités status, check, report appartiennent à l’examen. Préparer l’archive ou le script uniquement sous forme de données. |
| Dépôts et pairs | Sur infra01, reprendre les constructeurs originaux P06/P08. Vérifier leurs signatures et publier uniquement les contenus approuvés aux URL du projet. Conserver les empreintes avec l’inventaire. Offrir le témoin /lab/welcome.txt. Préparer seulement les paquets dont le sujet dépend. |
| Stockage | A1 ext4 existe avec witness.txt. Les autres partitions ou PV à livrer partent d’un état vierge; l’évaluateur scelle l’état de départ. |
| NFS | Sur infra01 publier /srv/ex200-nfs/ex03 uniquement à 10.200.20.21 en NFSv4, root_squash. Le témoin est « EX03 export ». Aucune vue finale montée sur exam01. |
| Apache | N’ouvrir aucun port d’atelier hors besoin. |

Si la zone ex200-ex03 est demandée, sélectionner cette zone du profil interne. Le pair autorisé pour SSH est toujours server02 si le filtrage est évalué; infra01 reste source DNS/NFS/HTTP, sans accès SSH à exam01.

## Prérequis particuliers


Exécuter setup.sh sans option pour lire le plan, puis avec --apply pour copier les seules fixtures. Vérifier preflight.sh, les deux preuves de pair et le rapport baseline.sh, qui refuse les résultats finals déjà satisfaits hors exceptions du manifeste. Le préparateur atteste les points manuels et restaure le snapshot si une compétence évaluée est déjà accomplie à tort. Garder hors dépôt les versions des paquets, artefacts signés, empreintes et éventuelles différences approuvées. Après la séance, reset.sh affiche les références de restauration à froid.

## Contrôles de départ du lot 8

Comparer empreintes des fixtures originales, liste des fichiers d’entrée et propriétaire du workspace. Saisir le commit, la version, les heures et les boots dans les fichiers de la séance. Les seules exceptions de départ se trouvent dans le manifeste. La baseline ne doit valider aucune compétence accidentellement préparée.

Récupérer les identités DMI/MAC et les snapshots depuis chaque console, montrer le bon rôle du service, puis déposer les témoins et recueillir l’attestation de disponibilité avant la remise à l’apprenant.

Le relevé initial exige uniquement les partitions keep. A1 est lisible en ext4 sous le point de recette ou /mnt/ex200-initial-keep. Le LV work n’existe pas à la remise. Si le sujet demande de le croître, relever le témoin dès sa création à 512 Mio.

Laisser l’automontage du chemin final absent. Le nom de carte et son option de timeout peuvent être vérifiés au moment du cycle. Réserver une phase assez longue pour l’expiration et le deuxième accès.
