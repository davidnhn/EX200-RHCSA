#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/workspace.sh"

[[ $# == 1 || $# == 2 ]] || {
    lab_usage "$0 NOM [guided|autonomous|challenge]"
    exit 2
}
work=$(lab_create_workspace "$project" "$1" "${2:-guided}") || {
    lab_log REFUS 'Vérifier le compte, le périmètre et le nom unique du workspace'
    exit 3
}
# Le lien d'entrée appartient à la fixture guidée seulement.
if [[ ${2:-guided} == guided ]]; then
    ln -s -- 'sprint final.txt' "$work/incoming/current"
fi
printf '%s\n' "$work"
