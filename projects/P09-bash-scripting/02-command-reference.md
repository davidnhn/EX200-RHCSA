# Les mécanismes de contrôle

| Besoin | Syntaxe et résultat |
| --- | --- |
| Arity | `(($# >= 2))` vérifie avant lecture. `shift 2` rend les filtres à `"$@"`. `printf '%s\n' "$@"` conserve la distinction des arguments séparés. |
| Test portable | `[ -f "$file" ] && [ -r "$file" ]` vérifie fichier ordinaire et lisible. Les tests ne modifient pas le fichier. `help test` et `man bash`. |
| Comparaison | `[[ $mode == check ]]` compare une chaîne. `[[ $n =~ ^[0-9]{1,6}$ ]]` borne la forme, puis `((10#$n >= limit))` compare en base 10. |
| Boucle de fichier | `while IFS= read -r line; do ...; done <"$path"` déplace le descripteur 0 vers le fichier. Tester l’ouverture avant la boucle et gérer l’absence de LF. |
| Contrôle d’échec | `output=$(commande)` rend le code de la commande assignée. `if ...; then ...; else code=$?; fi` permet de distinguer deux échecs. Éviter de lire `$?` après un autre affichage. |
| Lint | `bash -n FICHIER` vérifie la syntaxe. `shellcheck -x -s bash FICHIER` analyse la sémantique et autorise les sources. `shfmt -i 4 -ci -d FICHIER` vérifie quatre espaces, indentation des clauses case et diff de format. Les trois contrôles sont distincts. |

Comparer `for a in $@`, qui scinde et développe les motifs, et `for a in "$@"`, qui préserve les positions. Comparer `[ "09" = "9" ]` (faux) et un calcul décimal contrôlé (égalité). Une sortie vide de `grep` n’est pas un diagnostic valable sans le statut. Lire `man bash` et `help read`.
