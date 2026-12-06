# État initial réservé · EX01

L’équipe transfère le registre du bureau Atlas. Vous devez livrer un dossier contrôlé aux responsables des archives. Préparer sur des snapshots distincts, depuis les consoles et la [copie revue](../../docs/trusted-lab-code.md). L’état se rapproche du contrat suivant avant remise du sujet.

| Composant | Base contrôlée |
| --- | --- |
| Réseau | Seul rhcsa-exam, routes, MAC et DMI attestés. Amorçage P00 hors ligne sur les adresses de la topologie. Conserver le profil d’amorçage. Préparer la résolution seulement lorsqu’elle sert à un prérequis. |
| Comptes | Compte ordinaire exam-candidate indépendant du correcteur. Créer seulement obsolete-01 avec un UID dédié et sans usage, réserver 46011 à operator01. Réserver le groupe atelier01 sans l’ajouter. |
| Services | Rendre SSH disponible pour la préparation en console; n’installer aucun état final évalué. Les unités status, check, report appartiennent à l’examen. Préparer l’archive ou le script uniquement sous forme de données : aucun livrable évalué pré-écrit. |
| Dépôts et pairs | Sur infra01, reprendre les constructeurs originaux P06/P08. Vérifier leurs signatures et publier uniquement les contenus approuvés aux URL du projet. Conserver les empreintes avec l’inventaire. Offrir le témoin /lab/welcome.txt. Préparer seulement les paquets dont le sujet dépend. |
| Stockage | Aucun changement des médias. |
| NFS | Garder l’état nominal, non évalué. |
| Apache | N’ouvrir aucun port d’atelier hors besoin. |

Si le sujet note la zone ex200-ex01, sélectionner cette zone du profil interne et préparer les règles SSH seulement lorsqu’elles constituent un prérequis et ne sont pas évaluées pour ce jeu. Le pair autorisé pour SSH est toujours server02 si le filtrage est évalué; infra01 reste source DNS/NFS/HTTP, sans accès SSH à exam01.

## Prérequis particuliers


Exécuter setup.sh sans option pour lire le plan, puis avec --apply pour copier les seules fixtures. Vérifier preflight.sh, les deux preuves de pair et le rapport baseline.sh, qui refuse les résultats finals déjà satisfaits hors exceptions du manifeste. Le préparateur atteste les points manuels et restaure le snapshot si une compétence évaluée est déjà accomplie à tort. Garder hors dépôt les versions des paquets, artefacts signés, empreintes et éventuelles différences approuvées. Après la séance, reset.sh affiche les références de restauration à froid.

Pour le compte opérateur, créer uniquement obsolete-01 avant la remise. Observer le changement d’identité après création du compte par le candidat. Installer un répertoire de travail accessible au groupe et s’assurer que l’identité étrangère ne peut pas atteindre shared.

## Contrôles de départ du lot 8

Comparer empreintes des fixtures originales, liste des fichiers d’entrée et propriétaire du workspace. Saisir le commit, la version, les heures et les boots dans les fichiers de la séance. Les seules exceptions de départ se trouvent dans le manifeste. La baseline ne doit valider aucune compétence accidentellement préparée.

Récupérer les identités DMI/MAC et les snapshots depuis chaque console, montrer le bon rôle du service, puis déposer les témoins et recueillir l’attestation de disponibilité avant la remise à l’apprenant.
