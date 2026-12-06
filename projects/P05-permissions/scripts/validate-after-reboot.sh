#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(/usr/bin/dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
lib=$course/infrastructure/scripts/lib
if ((EUID == 0)); then
    [[ $course == /usr/local/libexec/ex200/course ]] || exit 3
    # shellcheck source=/dev/null
    source "$lib/trusted-root.sh"
    lab_require_trusted_code "$course" || exit 3
fi
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
# shellcheck source=/dev/null
source "$lib/persistence.sh"

[[ $# -ge 4 ]] || {
    lab_usage "$0 PREUVE_AVANT PREUVE_APRES ARGUMENTS_DU_VALIDATEUR"
    exit 2
}
lab_require_new_boot "$1" "$2" "server01" || exit "$?"
lab_evidence_identity_matches "$2" "$3" "server01" "$4" || exit 3
shift 2
exec bash "$project/scripts/validate.sh" "$@"
