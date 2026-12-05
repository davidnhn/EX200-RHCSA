# Incidents P07

## P07-I01

Le serveur répond mais DNF indique que `repomd.xml` est introuvable. Vérifier la résolution et tester successivement le serveur, le préfixe et le fichier précis. Reproduire sur la copie jetable du fichier de dépôt par un mauvais chemin.

## P07-I02

Le dépôt publie une version valide, mais la confiance GPG ou la résolution échoue. À cache vierge, comparer l’empreinte, la signature des métadonnées et l’existence du paquet commun requis. L’encadrant fournit une copie du dépôt avec une clé discordante ou le canal `missing-dependency`. Maintenir les contrôles de signature.
