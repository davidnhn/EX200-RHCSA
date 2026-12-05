# Lire une alerte sans mélanger les flux

Après préparation, inspecter les champs avec `head -n 3 logs/events.log`, `tail -n 3 logs/events.log` et `wc -l logs/events.log`. Dans le workspace, exécuter :

```bash
mkdir scratch
grep -nE '^[^|]+[|][^|]+[|][^|]+[|](WARNING|ERROR)[|]' logs/events.log logs/missing.log \
    > scratch/matches.txt 2> scratch/diagnostic.txt
printf 'statut=%s\n' "$?"
```

La commande produit des correspondances à partir du fichier présent et signale une erreur pour le fichier volontairement absent. Comparer `grep 'status=[0-9][0-9][0-9]'` en BRE au motif ERE `status=[0-9]{3}`. Dans le filtre final, l’ancrage et les séparateurs empêchent de sélectionner une phrase contenant ERROR dans son champ détails. Tester un motif sans résultat et observer 1. Pour visualiser le comportement d’un pipe, comparer `grep -F 'jamais présent' logs/events.log | wc -l` avant/après activation de `pipefail` dans un sous-shell.
