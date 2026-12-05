# Recette P06

Les cas automatisés sont identifiés dans le [manifeste](../objectives.yaml). Appliquer le [protocole de validation](../../../docs/vm-validation.md) sur RHEL 10 à part.

## P06-M01

Observer les transactions initiales de chaque jeu. Consigner version, historique, provenance des fichiers locaux et plan du retrait. Le validateur lit l’état final et les fichiers réels.

## P06-M02

Rejouer les deux incidents dans un snapshot. Introduire un seul fichier modifié, puis une dépendance absente dans un installroot neuf. Comparer les erreurs et la recette rétablie après redémarrage.
