# Challenge P09 · Capacité de file

## P09-C01

Temps conseillé **20 minutes**, jeu `challenge`. Écrire `deliver/queue.sh`. Le scénario du rack fixe un maximum. L’état vaut OVER quand la quantité le dépasse, et OK sinon. Tester le seuil 6, le zéro initial et le dernier enregistrement sans LF.

Interface : le premier argument est un seuil décimal de 0 à 999999 (1 à 6 chiffres), le deuxième un fichier lisible, les arguments restants des labels exacts facultatifs. Le TSV est sans en-tête : label non vide, tabulation unique, entier de 1 à 6 chiffres. Les lignes vides sont ignorées et une dernière ligne sans LF est lue. Préserver les espaces et les doublons d’entrée. Si aucun filtre n’est donné, rendre toutes les lignes. Si des filtres sont donnés, rendre les lignes correspondantes dans l’ordre du fichier, sans duplication ajoutée par un filtre répété.

Émettre les trois champs ÉTAT, label et entier décimal normalisé séparés par des tabulations. En cas d’arguments invalides, fichier absent ou donnée invalide, rendre respectivement 64, 66 ou 65 et débuter stderr par USAGE, INPUT ou DATA. Conserver stdout vide en cas d’erreur. Un fichier vide ou un filtre sans résultat réussit avec une sortie vide.

[Indices facultatifs](hints.md)
