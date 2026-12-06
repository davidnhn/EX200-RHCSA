#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(/usr/bin/dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
lib=$course/infrastructure/scripts/lib
if ((EUID == 0)); then
    [[ $course == /usr/local/libexec/ex200/course ]] || {
        printf 'REFUS copie de cours privilégiée non approuvée\n' >&2
        exit 3
    }
    # shellcheck source=/dev/null
    source "$lib/trusted-root.sh"
    lab_require_trusted_code "$course" || exit 3
fi
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C

[[ $# == 6 || $# == 9 || $# == 12 || $# == 13 ]] || {
    lab_usage "$0 PREUVE_AVANT PREUVE_APRES ARGUMENTS_DU_VALIDATEUR"
    exit 2
}
lab_ops_after "$1" "$2" "$4" "$3" "$5" || exit "$?"
export EX200_PREVIOUS_BOOT=${1##*$'\t'}
shift 2
exec bash "$project/scripts/validate.sh" "$@"
