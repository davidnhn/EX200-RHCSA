# Recette P04

Les tests versionnés emploient des fixtures ou un espace jetable. La [procédure de persistance](../../../docs/vm-validation.md) lie les observations aux deux démarrages de la même VM.

## P04-M01

Consigner successivement les noms et identifiants absents avant création, les UID/GID et champs non sensibles après création, l’ancien et le nouveau nom ou commentaire après modification et la sortie code 2 après retrait. L’auditeur atteste la suite sous le même instantané. Relever les fichiers ou sorties de groupe sans lire ni publier les empreintes des mots de passe. L’assertion P04-A23 reste NOT_TESTED dans le script.

## P04-M02

Vérifier une connexion et un changement d’identité en cible multi-utilisateur, puis comparer UID/GID réels, effectifs et groupes de session.

## P04-M03

Vérifier avec chage et passwd -S les dates attendues, le dernier changement et l’état du compte. Préserver la confidentialité de la saisie et de shadow.

## P04-M04

Depuis la console isolée, tester liste et invocation sudo sous le compte cible. Rejouer après ajout d’une commande de lecture hors contrat sur un snapshot temporaire, puis restaurer. Le test de fixture vérifie la comparaison de la liste sans installer de règle.
