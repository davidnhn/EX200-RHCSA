# Flux, expressions régulières et locale

Les descripteurs 0, 1 et 2 désignent stdin, stdout et stderr. Le pipe relie la sortie standard d’un processus à l’entrée du suivant. Les redirections sont appliquées de gauche à droite. `>out 2>&1` duplique stdout après réorientation. `2>&1 >out` duplique son ancienne destination.

Le glob de Bash sélectionne des noms de chemin avant exécution. BRE et ERE servent à chercher un motif dans du texte. Dans une ERE, `|` exprime une alternative, les parenthèses groupent, `+` répète un élément une ou plusieurs fois, `^` ancre au début et `$` à la fin. Dans ces journaux, le séparateur vertical est littéral via `[|]`. Protéger les motifs du shell, puis vérifier les ambiguïtés de locale avec `LC_ALL=C`.

`grep` retourne 0 pour au moins une correspondance, 1 pour aucune et un code supérieur en cas d’erreur. Le statut d’un pipe est normalement celui de son dernier processus. `set -o pipefail` propage l’échec du dernier maillon ayant échoué. `PIPESTATUS` doit être lu immédiatement car une autre commande l’écrase.
