# Entrées, arguments et prédicats Bash

Le shebang indique l’interpréteur d’un fichier exécutable. `#!/usr/bin/env bash` recherche Bash dans PATH. `#!/bin/bash` fixe un chemin. Appeler explicitement `sh SCRIPT` choisit le shell POSIX de l’environnement et ignore ce choix. En mode POSIX, écrire `[ ... ]` et `$(...)` pour les usages portables. Bash offre en plus tableaux, `[[ ... ]]`, `(( ... ))`, `mapfile`, `PIPESTATUS` et substitution de processus.

Une affectation comme `name='prise B'` conserve le texte, sans espace autour du signe égal. La forme `"$name"` développe le paramètre et maintient l’argument. Une variable non définie diffère d’une variable définie et vide. `${name-default}` choisit la valeur par défaut seulement si absente, `${name:-default}` traite aussi le vide. `${name+x}` permet de tester l’existence. `$(COMMANDE)` capte stdout et retire ses LF finaux. Le code de retour est séparé du texte capté. Séparer `local value` et `value=$(...)` pour contrôler le code du second appel. Un calcul `$((...))` retourne du texte décimal en expansion. `((...))` est une commande et son code dépend du résultat numérique.

| Paramètre | Signification et opération |
| --- | --- |
| `$0` | Nom d’invocation du script, utile pour l’usage. |
| `$1` et `$2` | Premier et deuxième argument. Tester `$#` avant accès avec nounset. |
| `"$@"` | Un argument par position, y compris les espaces et les arguments vides. |
| `"$*"` | Un seul argument joint par le premier caractère d’IFS. |
| `$?` | Code du dernier appel ou pipeline. L’affectation ou un affichage ultérieur le remplace. |
| `shift 2` | Supprime deux positions après contrôle de l’arité. `$#` et `"$@"` décrivent alors le reste. |

`test` et `[ ... ]` sont des commandes (le dernier `]` est un argument). Préserver les guillemets. `[[ ... ]]` est une construction Bash qui évite le découpage et offre la comparaison de motifs et la regex `=~`. Un motif Bash cité est traité littéralement lors d’un test de chaîne. `=` compare du texte, `-eq` compare des entiers. Valider la forme et la plage avant l’arithmétique. `case` sélectionne la première branche de motifs applicable. `&&` exécute la seconde commande si le statut est 0, `||` si le statut est non nul. Pour une branche complexe, écrire `if ...; then ...; elif ...; else ...; fi`, où les tests sont les codes des commandes.

`for value in "$@"` traite les arguments distincts. `while IFS= read -r line` conserve les espaces et antislashs. Si la dernière ligne est sans LF, read la renseigne mais rend un statut non nul. La condition complémentaire `[[ -n $line ]]` permet de la traiter. `until CONDITION` répète tant que la condition échoue. Une fonction s’exécute dans le même shell sauf sous-shell explicite. Déclarer ses variables avec `local` et employer `return` pour son statut.

`set -e` a des exceptions dans les listes conditionnelles, les tests et les pipelines. Un échec attendu se traite par une branche explicite. `set -u` détecte des expansions de variables absentes. `set -o pipefail` rend l’échec du dernier maillon en échec visible, avec le cas particulier d’un maillon qui s’arrête tôt et provoque SIGPIPE. Décider du traitement à chaque frontière de programme. Les [exemples](03-guided-lab.md) isolent ces mécanismes.
