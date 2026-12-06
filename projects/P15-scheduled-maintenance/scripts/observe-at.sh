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
source "$lib/operations.sh"
export LC_ALL=C

[[ $# == 5 && $5 =~ ^[1-9][0-9]{0,8}$ ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO MARQUEUR ID_AT"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" && lab_ops_token "$4" || exit 2
# Ne restituer ni l'environnement du job ni sa commande complète.
if timeout 6s runuser -u ex200schedule -- atq | awk -v id="$5" '$1==id { rows++ } END { exit !(rows==1) }' &&
    timeout 6s runuser -u ex200schedule -- at -c "$5" |
    grep -Fx -- "/usr/bin/bash /usr/local/libexec/ex200-p15-mark.sh $3 at $4" >/dev/null; then
    printf 'PASS P15-M01 at_id=%s token=%s boot_id=%s ts=%s\n' "$5" "$4" "$(</proc/sys/kernel/random/boot_id)" "$(date +%s)"
else
    printf 'FAIL P15-M01 file ou commande at inattendue\n'
    exit 1
fi
