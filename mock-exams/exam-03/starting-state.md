# État initial réservé · EX03

Mercure ajoute des capacités au serveur qui héberge ses relevés. Conserver les données de départ et rendre visibles les nouvelles capacités et l’export. Préparer sur des snapshots distincts, depuis les consoles et la [copie revue](../../docs/trusted-lab-code.md). L’état se rapproche du contrat suivant avant remise du sujet.

| Composant | Base contrôlée |
| --- | --- |
| Réseau | Seul rhcsa-exam, routes, MAC et DMI attestés. Amorçage P00 hors ligne sur les adresses de la topologie. Conserver le profil d’amorçage. Préparer la résolution seulement lorsqu’elle sert à un prérequis. |
| Comptes | Compte ordinaire exam-candidate indépendant du correcteur. Si le sujet implique operator03, préparer cette identité avec UID 46013 et la laisser verrouillée jusqu’à son activité. Préparer atelier03 GID 46103 et les deux identités de test. |
| Services | Rendre SSH disponible pour la préparation en console; n’installer aucun état final évalué. Les unités status, check, report appartiennent à l’examen. Préparer l’archive ou le script uniquement sous forme de données. |
| Dépôts et pairs | Sur infra01, reprendre les constructeurs originaux P06/P08. Vérifier leurs signatures et publier uniquement les contenus approuvés aux URL du projet. Conserver les empreintes avec l’inventaire. Offrir le témoin /lab/welcome.txt. Préparer seulement les paquets dont le sujet dépend. |
| Stockage | A1 ext4 existe avec witness.txt. Les autres partitions ou PV à livrer partent d’un état vierge; l’évaluateur scelle l’état de départ. |
| NFS | Sur infra01 publier /srv/ex200-nfs/ex03 uniquement à 10.200.20.21 en NFSv4, root_squash. Le témoin est « EX03 export ». Aucune vue finale montée sur exam01. |
| Apache | N’ouvrir aucun port d’atelier hors besoin. |

Si la zone ex200-ex03 est demandée, sélectionner cette zone du profil interne. Le pair autorisé pour SSH est toujours server02 si le filtrage est évalué; infra01 reste source DNS/NFS/HTTP, sans accès SSH à exam01.

## Prérequis particuliers


Exécuter setup.sh sans option pour lire le plan, puis avec --apply pour copier les seules fixtures. Vérifier preflight.sh, les deux preuves de pair et le rapport baseline.sh, qui liste les résultats déjà satisfaits. Le préparateur atteste les points manuels et restaure le snapshot si une compétence évaluée est déjà accomplie à tort. Garder hors dépôt les versions des paquets, artefacts signés, empreintes et éventuelles différences approuvées. Après la séance, reset.sh affiche les références de restauration à froid.
