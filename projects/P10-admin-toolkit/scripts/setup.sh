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
work=$(lab_create_workspace "$project" "$1" "${2:-guided}")
# Le mode du fichier est une entrée du contrôle, jamais un résultat produit
# par le programme de l'apprenant.
chmod 640 -- "$work/inspect/audit.conf"
printf '%s\n' "$work"
