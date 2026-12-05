# Lire une alerte sans mélanger les flux

## P02-G01

Examiner les lignes du jeu `guided` avec `head -n 3`, `tail -n 3` et `wc -l` appliqués à `logs/events.log`. `-n` fixe le nombre de lignes échantillonnées, `-l` compte les fins de ligne.

```bash
mkdir scratch
# ^ ancre le début et les trois champs [^|]+[|] précèdent le niveau.
# -n numérote les lignes, -E choisit ERE. > et 2> capturent deux descripteurs.
grep -nE '^[^|]+[|][^|]+[|][^|]+[|](WARNING|ERROR)[|]' logs/events.log logs/missing.log \
    > scratch/matches.txt 2> scratch/diagnostic.txt
printf 'statut=%s\n' "$?"
```

Le code attendu est 2 car une seconde entrée est introuvable. Comparer une ligne INFO contenant ERROR dans son dernier champ et une ligne ERROR au quatrième. Tester en BRE `status=[0-9][0-9][0-9]` et en ERE `status=[0-9]{3}`. Comparer `grep -F 'jamais présent' logs/events.log | wc -l` avec et sans `set -o pipefail` dans un sous-shell. `-F` demande une recherche littérale. Les rendus autonomes utilisent leur propre jeu.
