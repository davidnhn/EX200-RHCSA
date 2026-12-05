#!/usr/bin/env bash
# Même contrat que l'inventaire, mais le seuil maximal déclenche OVER.
set -u
if (($# < 2)) || [[ ! $1 =~ ^[0-9]{1,6}$ ]]; then
    printf 'USAGE seuil décimal, fichier, labels facultatifs\n' >&2
    exit 64
fi
threshold=$((10#$1))
file=$2
shift 2
if [[ ! -f $file || ! -r $file ]]; then
    printf 'INPUT fichier illisible ou absent\n' >&2
    exit 66
fi
tab=$'\t'
rows=()
while IFS= read -r line || [[ -n $line ]]; do
    [[ -z $line ]] && continue
    name=${line%%"$tab"*}
    quantity=${line#*"$tab"}
    if [[ $line != *"$tab"* || -z $name || ! $quantity =~ ^[0-9]{1,6}$ ]]; then
        printf 'DATA ligne TSV invalide\n' >&2
        exit 65
    fi
    keep=$#
    for label in "$@"; do
        [[ $label == "$name" ]] && {
            keep=0
            break
        }
    done
    if ((keep)); then continue; fi
    value=$((10#$quantity))
    state=OK
    if ((value > threshold)); then state=OVER; fi
    rows+=("$state$tab$name$tab$value")
done <"$file"
if ((${#rows[@]})); then printf '%s\n' "${rows[@]}"; fi
