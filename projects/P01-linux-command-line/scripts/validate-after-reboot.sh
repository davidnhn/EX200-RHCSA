#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/persistence.sh"

[[ $# -ge 2 ]] || {
    lab_usage "$0 ANCIEN_BOOT_ID ARGUMENTS_DU_VALIDATEUR"
    exit 2
}
lab_require_new_boot "$1" || exit "$?"
shift
exec bash "$project/scripts/validate.sh" "$@"
