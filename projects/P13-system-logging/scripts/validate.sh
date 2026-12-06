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

[[ $# == 4 || $# == 5 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO MARQUEUR [BOOT_ANTERIEUR]"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" && lab_ops_token "$4" || exit 2
scenario=$3
token=$4
unit="ex200-p13-$scenario-$token.service"
marker="EX200 P13 $scenario $token"
current=$(</proc/sys/kernel/random/boot_id)
boot=${5:-$current}
[[ $boot =~ ^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$ ]] || exit 2
case $scenario in guided) priority=5 ;; autonomous) priority=4 ;; challenge) priority=3 ;; esac

journal_has_event() {
    timeout 15s journalctl --no-pager -o json -n 40 -b "$boot" "_SYSTEMD_UNIT=$unit" \
        "MESSAGE=$marker" "PRIORITY=$priority" |
        python3 "$project/scripts/journal-match.py" "$boot" "$unit" "$marker" "$priority"
}
lab_report_start
lab_expect P13-A01 'Collecteur journald actif' systemctl is-active --quiet systemd-journald.service
lab_expect P13-A02 'Événement du boot précis, unité, message et priorité' journal_has_event
if [[ $boot == "$current" ]]; then
    lab_not_tested P13-A03 'Persistance : retrouver ce marqueur depuis un nouveau démarrage'
else
    lab_expect P13-A03 'Événement du boot antérieur toujours consultable' journal_has_event
fi
lab_report_end
