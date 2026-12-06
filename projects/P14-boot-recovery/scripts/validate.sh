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

# shellcheck source=/dev/null
source "$project/scripts/observations.sh"
[[ $# == 3 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" || exit "$?"
target=multi-user.target
case $3 in guided) parameter=printk.time=1 ;; autonomous) parameter=loglevel=5 ;; challenge) parameter=loglevel=4 ;; esac
boot_entry() {
    local entry output args
    entry=$(grubby --default-kernel) || return 1
    [[ $entry == "/boot/vmlinuz-$(uname -r)" ]] || return 1
    output=$(grubby --info "$entry") || return 1
    args=$(sed -n 's/^args="\(.*\)"$/\1/p' <<<"$output") || return 1
    p14_has_parameter "$args" "$parameter"
}
lab_report_start
lab_expect P14-A01 'Démarrage UEFI observé' test -d /sys/firmware/efi
lab_expect P14-A02 'Cible de démarrage déclarée' test "$(systemctl get-default)" = "$target"
lab_expect P14-A03 'Cible multi-utilisateur atteinte' systemctl is-active --quiet "$target"
lab_expect P14-A04 'Noyau en cours et argument de son entrée persistante' boot_entry
lab_expect P14-A05 'Argument unique et actif dans la ligne noyau' p14_has_parameter "$(</proc/cmdline)" "$parameter"
lab_expect P14-A06 'SELinux enforcing en démarrage nominal' lab_ops_enforcing
lab_not_tested P14-M01 'Arrêt, mode ponctuel et récupération à attester depuis la console'
lab_report_end
