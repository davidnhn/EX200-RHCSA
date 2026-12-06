# Recette P06

Pour chaque transaction, relever le NEVRA et le témoin avant et après. Corréler le plan de résolution, l’ID d’historique et le code retour avec l’inventaire de fichiers. Le paquet pédagogique est un paquet de données. Le code de transaction et la lecture du témoin versionné établissent deux faits distincts. [Recette à caches vierges](../../../infrastructure/repositories/README.md)

Les cas automatisés sont identifiés dans le [manifeste](../objectives.yaml). Appliquer le [protocole de validation](../../../docs/vm-validation.md) sur RHEL 10 à part.

## P06-M01

Observer les transactions initiales de chaque jeu. Consigner version, historique, provenance des fichiers locaux et plan du retrait. Le validateur lit l’état final et les fichiers réels.

## P06-M02

Rejouer les deux incidents dans un snapshot. Introduire un seul fichier modifié, puis une dépendance absente dans un installroot neuf. Comparer les erreurs et la recette rétablie après redémarrage.
