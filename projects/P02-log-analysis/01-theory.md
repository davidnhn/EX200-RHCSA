# Flux, expressions régulières et locale

Les descripteurs 0, 1 et 2 désignent stdin, stdout et stderr. Le pipe relie la sortie standard d’un processus à l’entrée du suivant. Les redirections sont appliquées de gauche à droite. `>out 2>&1` duplique stdout après réorientation. `2>&1 >out` duplique son ancienne destination.

Le glob de Bash sélectionne des noms de chemin avant exécution. BRE et ERE servent à chercher un motif dans du texte. Dans une ERE, `|` exprime une alternative, les parenthèses groupent, `+` répète un élément une ou plusieurs fois, `^` ancre au début et `$` à la fin. Dans ces journaux, le séparateur vertical est littéral via `[|]`. Protéger les motifs du shell, puis vérifier les ambiguïtés de locale avec `LC_ALL=C`.

`grep` retourne 0 pour au moins une correspondance, 1 pour aucune et un code supérieur en cas d’erreur. Le statut d’un pipe est normalement celui de son dernier processus. `set -o pipefail` propage l’échec du dernier maillon ayant échoué. `PIPESTATUS` doit être lu immédiatement car une autre commande l’écrase.

## Descripteurs, pipes et motifs

Un descripteur est un indice dans la table des fichiers ouverts du processus. Bash pose les extrémités d’un pipe avant les redirections de chaque commande. Après `>rapport 2>&1`, les deux descripteurs pointent vers le rapport. Avec `2>&1 >rapport`, le descripteur 2 copie l’ancienne destination de 1. Une affectation ultérieure du descripteur 1 laisse la copie de 2 intacte.

```mermaid
flowchart LR
    A["grep : fd 1"] --> P["Pipe vers awk : fd 0"]
    A2["grep : fd 2"] --> E["raw-stderr.txt"]
    P --> O["awk : fd 1 vers alerts.tsv"]
```

BRE et ERE partagent les ancres et classes, mais la répétition bornée s’écrit `\{m,n\}` en BRE portable et `{m,n}` en ERE. En ERE, l’alternative est une barre verticale sans antislash. Dans `[^|]+[|]`, la classe négative reconnaît un caractère différent du séparateur, `+` demande au moins un caractère et `[|]` consomme la barre. Trois répétitions amènent au niveau. Le bloc `(WARNING|ERROR)[|]` exclut `WARNING2`. L’ancre initiale impose le premier champ. Le filtre suppose un format sans séparateurs échappés.
