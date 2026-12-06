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

[[ $# == 3 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" || exit "$?"
address=10.200.10.10
[[ $3 != autonomous ]] || address=fd52:4853:4100:10::10

source_selected() {
    timeout 8s chronyc -n -c sources |
        python3 "$project/scripts/chrony-match.py" source "$address"
}
synchronized() {
    timeout 8s chronyc -n -c tracking |
        python3 "$project/scripts/chrony-match.py" tracking
}
lab_report_start
lab_expect P16-A01 'chronyd actif' systemctl is-active --quiet chronyd.service
lab_expect P16-A02 'chronyd activé au démarrage' test "$(systemctl is-enabled chronyd.service)" = enabled
lab_expect P16-A03 'Source de lab NTP sélectionnée et réponses récentes' source_selected
lab_expect P16-A04 'Stratum client, état du saut et correction observés' synchronized
lab_report_end
