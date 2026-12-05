#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)

# La copie alimente exclusivement les entrées. mkdir sans -p refuse un dossier
# existant, ce qui empêche d'écraser les résultats d'une séance précédente.
if [[ $# != 1 || -z $1 ]]; then
    printf 'Usage : %s NOUVEAU_DOSSIER\n' "$0" >&2
    exit 2
fi
umask 077
mkdir -- "$1"
cp -R -- "$project/fixtures/input/." "$1/"
ln -s -- 'sprint final.txt' "$1/incoming/current"
