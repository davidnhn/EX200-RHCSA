# Correction P02

Dans le workspace, imposer l’ordre C pour les restitutions triées.

```bash
mkdir deliver
grep -E '^[^|]+[|][^|]+[|][^|]+[|](WARNING|ERROR)[|]' logs/events.log |
    awk -F '[|]' 'BEGIN { OFS="\t" } { print $1,$2,$3,$4 }' > deliver/alerts.tsv

# Le code 2 est attendu pour la lecture du fichier manquant.
grep -F 'ERROR' logs/events.log logs/missing.log > scratch-match.txt 2> scratch-stderr.txt
grep -F 'logs/missing.log' scratch-stderr.txt | sed -E 's/.*logs\/missing\.log.*/missing.log/' > deliver/errors.txt

cut -f 3 deliver/alerts.tsv | LC_ALL=C sort | uniq -c |
    awk 'BEGIN { OFS="\t" } { print $2,$1 }' > deliver/summary.tsv
awk -F '[|]' '$3 == "sshd" && $5 == "deny" { print $6 }' logs/events.log |
    sed -nE 's/^.*acct=([a-z0-9_-]+).*$/\1/p' | LC_ALL=C sort -u > deliver/ssh-denied.txt
```

Vérifier le code de grep immédiatement après l’appel mixte. Les comptes d’un service différent et les mots en minuscules piégeux sont exclus par les comparaisons de champs. Pour le diagnostic d’un pipe, relever `PIPESTATUS` devant toute autre commande, isoler stderr et ajouter un traitement explicite pour les cas 1 et 2. Garder le diagnostic brut pour l’analyse de l’apprenant.
