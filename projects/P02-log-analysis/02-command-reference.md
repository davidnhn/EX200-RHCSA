# Référence d’analyse

| Commande | Fonctionnement, usage et vérification |
| --- | --- |
| `grep -nE '^[^|]+[|][^|]+[|][^|]+[|](WARNING\|ERROR)[|]' logs/events.log` | `-n` numérote, `-E` active ERE. Les trois groupes `[^|]+[|]` consomment chacun un champ non vide et le séparateur. L’alternative exige ensuite le niveau en entier. Dans la commande Bash, saisir la barre d’alternative sans antislash. Comparer avec `grep -F` pour une chaîne littérale. `man grep`. |
| `awk -F '[|]' 'BEGIN { OFS="\t" } { print $1,$3,$4 }'` | `-F` définit le séparateur d’entrée. `BEGIN` initialise le séparateur de sortie, les trois variables désignent les champs 1, 3 et 4. Lire directement un fichier si le pipe est inutile. `man awk`. |
| `sed -nE 's/^.*acct=([a-z0-9_-]+).*$/\1/p'` | `-n` évite l’affichage implicite, `-E` active ERE, `s` remplace la ligne par le groupe capturé et `p` imprime seulement après remplacement. Le jeu de caractères inclut le tiret en dernier. Appliquer seulement aux enregistrements filtrés. `man sed`. |
| `cut -f 3` | Extrait le troisième champ tabulé. `-d` remplace le séparateur, par exemple `cut -d '|' -f 3` avec une barre littérale. `cat -T` rend visibles les tabulations. `man cut`. |
| `LC_ALL=C sort` puis `uniq -c` | Ordre reproductible, puis comptage des lignes adjacentes égales. `sort -u` convient sans comptage. Vérifier la somme des groupes. `man sort`, `man uniq`. |
| `head -n 3 FICHIER`, `tail -n 3 FICHIER`, `wc -l FICHIER` | Échantillonnent les premières ou dernières lignes et comptent les fins de ligne. Aucune modification. Attention à la dernière ligne sans LF. `man head`, `man tail`, `man wc`. |
| `COMMANDE > sortie 2> diagnostic` | Les deux fichiers sont créés ou tronqués par Bash avant exécution. `>>` ajoute, `<` change l’entrée. Éviter la redirection vers le journal source, utiliser une sortie dédiée. `man bash`, rubrique Redirections. |

## Comparer les erreurs courantes

- `grep ERROR` sélectionne aussi la note d’une ligne INFO. Ancrer les séparateurs ou choisir `awk -F '[|]' '$4 == "ERROR"'` pour comparer un champ entier.
- `uniq -c` compte les répétitions contiguës. Trier d’abord les noms en locale C et vérifier que la somme des groupes correspond au nombre de lignes d’alerte.
- Un compteur en fin de pipe peut réussir malgré une lecture impossible. Conserver stderr et lire `PIPESTATUS` pendant la prochaine expansion. Sur GNU grep, 1 signifie aucune correspondance et 2 une erreur. Voir `man grep` et `man bash`.
