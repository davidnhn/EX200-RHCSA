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

[[ $# == 3 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO"
    exit 2
}
lab_require_target "$1" infra01 "$2" || exit "$?"
lab_ops_scenario "$3" || exit "$?"
lab_ops_enforcing &&
    [[ $(id -u ex200-nfs-writer) == 45120 && $(id -g ex200-nfs-writer) == 45120 ]] &&
    [[ $(stat -c '%u:%g:%a' -- "/srv/ex200-nfs/$3/shared/probe") == 45120:45120:770 ]] &&
    { exportfs -v | python3 "$project/scripts/session.py" exports "$3"; } &&
    printf 'PASS P20-M01 Export effectif et identité côté serveur\n'
