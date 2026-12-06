#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C

[[ $# == 6 ]] || {
    lab_usage "$0 PREUVE_AVANT PREUVE_APRES ARGUMENTS_DU_VALIDATEUR"
    exit 2
}
lab_ops_after "$1" "$2" server01 "$3" "$4" || exit "$?"
prior=${1##*$'\t'}
shift 2
exec bash "$project/scripts/validate.sh" "$@" "$prior"
