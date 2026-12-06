#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
lib=$course/infrastructure/scripts/lib
if ((EUID == 0)); then
    [[ $course == /usr/local/libexec/ex200/course ]] || exit 3
    # shellcheck source=/dev/null
    source "$lib/trusted-root.sh"
    lab_require_trusted_code "$course" || exit 3
fi
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C
[[ ($# == 6 && $6 == persistent) || ($# == 7 && $6 == autofs) ]] || {
    lab_usage "$0 PREUVE_AVANT PREUVE_APRES LAB_ID UUID_DMI SCENARIO persistent|autofs [MARQUEUR]"
    exit 2
}
lab_ops_after "$1" "$2" server01 "$3" "$4" || exit "$?"
shift 2
exec bash "$project/scripts/validate.sh" "$@"
