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

[[ $# == 5 || $# == 6 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO MARQUEUR EPOCH_DEBUT [after-reboot]"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" && lab_ops_token "$4" || exit 2
[[ $5 =~ ^[1-9][0-9]{0,10}$ && ($# == 5 || $6 == after-reboot) ]] || exit 2
now=$(date +%s)
((now >= $5 && now - $5 <= 360)) || {
    lab_log REFUS 'Fenêtre de six minutes dépassée ou horloge incohérente'
    exit 2
}
current=$(</proc/sys/kernel/random/boot_id)
timer="ex200-p15-$3.timer"
# Passer les paramètres explicitement : chaque fonction possède son propre $@.
observe_mark() {
    python3 "$project/scripts/window.py" "/var/lib/ex200-p15/$scenario/$1.tsv" "$1" "$token" "$current" "$lower" "$now"
}
scenario=$3
token=$4
lower=$5
timer_properties() {
    local service unit next
    service=$(systemctl show -p Unit --value "$timer") || return 1
    [[ $service == "ex200-p15-$scenario.service" ]] || return 1
    if [[ $scenario == autonomous ]]; then
        unit=$(systemctl show -p TimersMonotonic --value "$timer") || return 1
        [[ $unit == *OnBootUSec* && $unit == *OnUnitActiveUSec* ]]
    else
        unit=$(systemctl show -p Persistent --value "$timer") || return 1
        next=$(systemctl show -p NextElapseUSecRealtime --value "$timer") || return 1
        [[ $unit == yes && -n $next && $next != n/a ]]
    fi
}
lab_report_start
if [[ $# == 5 ]]; then
    lab_expect P15-A01 'Service atd actif' systemctl is-active --quiet atd.service
    lab_expect P15-A02 'Une occurrence at dans la fenêtre et le boot attendus' observe_mark at
fi
lab_expect P15-A03 'Service crond actif' systemctl is-active --quiet crond.service
lab_expect P15-A04 'Deux occurrences cron dans ce boot et cette fenêtre' observe_mark cron
lab_expect P15-A05 'Timer actif' systemctl is-active --quiet "$timer"
lab_expect P15-A06 'Timer installé pour le boot' test "$(systemctl is-enabled "$timer")" = enabled
lab_expect P15-A07 'Deux occurrences du service timer' observe_mark timer
lab_expect P15-A08 'Service lié et propriétés effectives du timer' timer_properties
lab_report_end
