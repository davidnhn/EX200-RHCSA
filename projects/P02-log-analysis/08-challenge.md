# Challenge P02 · Incident nocturne

## P02-C01

Temps conseillé **18 minutes**, jeu `challenge`. NOM_ABSENT vaut `relay.log`. Plusieurs lignes contiennent des mots d’alerte dans les détails et des comptes apparaissent plusieurs fois.

Livrer `deliver/alerts.tsv` avec timestamp, hôte, service et niveau dans l’ordre d’origine. Conserver seulement WARNING ou ERROR au quatrième champ. Les champs sont séparés par des tabulations, sans en-tête. Livrer `deliver/summary.tsv` avec service et nombre d’alertes en ordre C, et `deliver/ssh-denied.txt` avec les comptes uniques triés des seuls événements exacts `deny` de `sshd`.

Traiter aussi la requête comprenant le journal présent et `logs/NOM_ABSENT`. Conserver stderr dans `deliver/raw-stderr.txt`, le code numérique dans `deliver/exit-code.txt` et le nom de fichier absent seul dans `deliver/errors.txt`.

[Indices facultatifs](hints.md)
