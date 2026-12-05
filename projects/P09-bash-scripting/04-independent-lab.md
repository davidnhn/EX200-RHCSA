# Autonome P09 · Seuil de stock

## P09-E01

Jeu `autonomous`, 35 minutes. Écrire `deliver/inventory.sh` depuis zéro. L’état vaut LOW si la quantité est sous le seuil et OK sinon. Comparer avec seuil 5 sur la fixture des plaques. Les entrées invalides doivent être détectées même dans une ligne qu’un filtre écarterait.

Interface : le premier argument est un seuil décimal de 0 à 999999 (1 à 6 chiffres), le deuxième un fichier lisible, les arguments restants des labels exacts facultatifs. Le TSV est sans en-tête : label non vide, tabulation unique, entier de 1 à 6 chiffres. Les lignes vides sont ignorées et une dernière ligne sans LF est lue. Préserver les espaces et les doublons d’entrée. Si aucun filtre n’est donné, rendre toutes les lignes. Si des filtres sont donnés, rendre les lignes correspondantes dans l’ordre du fichier, sans duplication ajoutée par un filtre répété.

Émettre les trois champs ÉTAT, label et entier décimal normalisé séparés par des tabulations. En cas d’arguments invalides, fichier absent ou donnée invalide, rendre respectivement 64, 66 ou 65 et débuter stderr par USAGE, INPUT ou DATA. Conserver stdout vide en cas d’erreur. Un fichier vide ou un filtre sans résultat réussit avec une sortie vide.

[Indices facultatifs](hints.md)
