# Correction P02

Pour l’autonome, le nom absent vaut `staging.log`. Employer `relay.log` dans le challenge et `missing.log` dans le guidé.

```bash
mkdir deliver
# Trois champs non vides et leur séparateur précèdent le niveau exactement reconnu.
# Awk conserve l'ordre et OFS définit les tabulations de la livraison.
grep -E '^[^|]+[|][^|]+[|][^|]+[|](WARNING|ERROR)[|]' logs/events.log |
  awk -F '[|]' 'BEGIN { OFS="\t" } { print $1,$2,$3,$4 }' > deliver/alerts.tsv

missing=staging.log
# -F traite ERROR comme une chaîne. Le fichier manquant produit un code 2.
code=0
grep -F 'ERROR' logs/events.log "logs/$missing" >/dev/null 2>deliver/raw-stderr.txt || code=$?
printf '%s\n' "$code" >deliver/exit-code.txt
grep -Fq -- "logs/$missing" deliver/raw-stderr.txt && printf '%s\n' "$missing" >deliver/errors.txt

# -f 3 choisit le service ; trier avant de compter des répétitions contiguës.
cut -f 3 deliver/alerts.tsv | LC_ALL=C sort | uniq -c |
  awk 'BEGIN { OFS="\t" } { print $2,$1 }' > deliver/summary.tsv
# $3 est le service et $5 l'événement. Sed imprime uniquement le groupe capturé.
awk -F '[|]' '$3 == "sshd" && $5 == "deny" { print $6 }' logs/events.log |
  sed -nE 's/^.*acct=([a-z0-9_-]+).*$/\1/p' | LC_ALL=C sort -u > deliver/ssh-denied.txt
```

P02-I01. Comparer le niveau et les détails de la même ligne. Conserver le motif ancré ou traiter le champ directement. P02-I02. Relever `PIPESTATUS` avant une autre commande et diagnostiquer stderr. Une lecture impossible et une recherche sans résultat demandent deux traitements distincts.
