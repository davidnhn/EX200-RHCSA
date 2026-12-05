#!/usr/bin/env bash
set -u

# Le mode du scénario fixe le sens de la comparaison. Les fichiers ne sont
# ouverts qu'après validation du nombre et de la forme des arguments.
if (($# < 2)) || [[ ! $1 =~ ^[0-9]{1,6}$ ]]; then
    printf 'USAGE seuil décimal, chemin puis labels facultatifs\n' >&2
    exit 64
fi
# Le préfixe 10# force la base décimale, même pour 09 ou 0012.
threshold=$((10#$1))
source_file=$2
shift 2
if [[ ! -f $source_file || ! -r $source_file ]]; then
    printf 'INPUT fichier naturel illisible ou absent\n' >&2
    exit 66
fi

declare -a rows=()
tab=$'\t'
while IFS= read -r line || [[ -n $line ]]; do
    [[ -z $line ]] && continue
    # Décomposer une seule tabulation. IFS=$'\t' read écraserait certains
    # champs vides puisque la tabulation est traitée comme espace IFS.
    label=${line%%"$tab"*}
    quantity=${line#*"$tab"}
    if [[ $line != *"$tab"* || -z $label || ! $quantity =~ ^[0-9]{1,6}$ ]]; then
        printf 'DATA ligne TSV invalide\n' >&2
        exit 65
    fi
    numeric=$((10#$quantity))
    selected=false
    if (($# == 0)); then selected=true; fi
    for filter in "$@"; do
        if [[ $filter == "$label" ]]; then
            selected=true
            break
        fi
    done
    [[ $selected == true ]] || continue
    state=OK
    if ((numeric < threshold)); then state=LOW; fi
    # Attendre la validation de toutes les lignes avant d'écrire le résultat.
    rows+=("$state$tab$label$tab$numeric")
done <"$source_file"
if ((${#rows[@]})); then printf '%s\n' "${rows[@]}"; fi
