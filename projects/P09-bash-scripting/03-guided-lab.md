# Observer le contrat d’un script

## P09-G01

Dans le workspace guidé, copier le brouillon `complete-me.sh.txt` dans votre dossier de travail. Corriger d’abord l’extrait `repair-me.sh.txt`. Exécuter les expériences ci-dessous sur des données de lab.

```bash
#!/usr/bin/env bash
# set -- simule les paramètres d'une invocation. Le quoting maintient trois positions.
set -- "prise étanche" "" "rack B"
printf 'positions=%s\n' "$#"
# "$@" passe les positions une à une. "$*" les joint en une seule chaîne.
printf 'argument=<%s>\n' "$@"
printf 'joint=<%s>\n' "$*"
shift 1
printf 'premier restant=<%s>\n' "$1"
```

```bash
# L'option -r conserve les antislashs, IFS vide préserve les espaces.
# Le second test traite la dernière ligne renseignée sans LF.
while IFS= read -r line || [[ -n $line ]]; do
    printf '<%s>\n' "$line"
done <stock.tsv
# On garde séparément la sortie et le code d'une requête qui peut échouer.
code=0
value=$(grep -F 'jamais présent' stock.tsv) || code=$?
printf 'code=%s sortie=<%s>\n' "$code" "$value"
```

Pour une boucle bornée, partir de trois et utiliser `until ((remaining == 0))`. Décrémenter avec `remaining=$((remaining - 1))`. Observer pourquoi `((remaining--))` peut produire un code 1 quand l’ancienne valeur est 0. Essayer aussi une fonction qui déclare `local label=$1` après avoir vérifié `$#` et utilise `case "$label" in ... esac` pour séparer des catégories.

Compléter `deliver/inventory.sh` pour le jeu guidé selon le [contrat autonome](04-independent-lab.md). Le seuil témoin est 4. Utiliser `bash -n` puis ShellCheck et le validateur. Poser les phrases de diagnostic sur stderr et les données complètes sur stdout.
