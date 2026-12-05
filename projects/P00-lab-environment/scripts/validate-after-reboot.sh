#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
# shellcheck source=/dev/null
source "$lib/persistence.sh"

[[ $# -ge 5 ]] || {
    lab_usage "$0 PREUVE_AVANT PREUVE_APRES ARGUMENTS_DU_VALIDATEUR"
    exit 2
}
lab_require_new_boot "$1" "$2" "$4" || exit "$?"
lab_evidence_identity_matches "$2" "$3" "$4" "$5" || exit 3
shift 2
exec bash "$project/scripts/validate.sh" "$@"
