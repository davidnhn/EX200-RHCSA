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

[[ $# == 3 || $# == 7 || ($# == 4 && $4 == --tuned-only) ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO [COMPTE PID TICK MARQUEUR|--tuned-only]"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" || exit "$?"
scenario=$3
case $scenario in
    guided)
        profile=balanced
        nice_value=7
        ;;
    autonomous)
        profile=virtual-guest
        nice_value=11
        ;;
    challenge)
        profile=virtual-guest
        nice_value=15
        ;;
esac
tuned_profile() {
    [[ $(timeout 10s tuned-adm active) == "Current active profile: $profile" ]]
}
nice_matches() {
    local uid value
    uid=$(id -u -- "$1") && [[ $uid != 0 ]] || return 1
    value=$(python3 "$project/scripts/workload.py" inspect "$scenario" cpu "$4" "$2" "$3" --uid "$uid") || return 1
    [[ $value == "$nice_value" ]]
}
lab_report_start
if [[ $# == 7 ]]; then
    lab_expect P11-A01 'Identité et priorité effective du worker CPU' nice_matches "$4" "$5" "$6" "$7"
elif [[ $# == 3 ]]; then
    lab_not_tested P11-A01 'Priorité du worker à relever avant le reboot'
fi
lab_expect P11-A02 'TuneD actif' systemctl is-active --quiet tuned.service
lab_expect P11-A03 'Profil actif attendu' tuned_profile
lab_expect P11-A04 'Réglages TuneD effectifs' timeout 15s tuned-adm verify
lab_expect P11-A05 'Activation persistante de TuneD' systemctl is-enabled --quiet tuned.service
lab_report_end
