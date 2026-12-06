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
# shellcheck source=/dev/null
source "$project/scripts/observations.sh"
export LC_ALL=C

[[ $# == 4 || ($# == 5 && $5 == --stopped) ||
    ($# == 8 && $2 == server01 && $4 == challenge && $5 == --restart-proof) ]] || {
    lab_usage "$0 LAB_ID server01|server02 UUID_DMI SCENARIO [--stopped|--restart-proof PID COMPTEUR BOOT_ID]"
    exit 2
}
case $2 in server01 | server02) ;; *) exit 2 ;; esac
lab_require_target "$1" "$2" "$3" || exit "$?"
lab_ops_scenario "$4" || exit "$?"
scenario=$4
case $scenario in
    guided) port=18081 ;;
    autonomous) port=18082 ;;
    challenge) port=18083 ;;
esac
net=ex200-p12-http@$scenario.service
prep=ex200-p12-ready@$scenario.service
health() {
    local response
    response=$(curl --noproxy '*' --fail --silent --show-error --max-time 4 --max-filesize 256 \
        "http://10.200.10.11:$port/health") || return 1
    [[ $response == "EX200 $scenario user=ex200p12" ]]
}
server_state() {
    local pid uid expected
    pid=$(systemctl show -p MainPID --value "$net") || return 1
    [[ $pid =~ ^[1-9][0-9]*$ ]] || return 1
    uid=$(stat -c '%u' -- "/proc/$pid") || return 1
    expected=$(id -u ex200p12) || return 1
    [[ $expected != 0 && $uid == "$expected" && $(systemctl show -p SubState --value "$net") == running ]]
}
oneshot_state() {
    [[ $(systemctl show -p SubState --value "$prep") == exited &&
    $(systemctl show -p Result --value "$prep") == success ]]
}
dependencies() {
    local requires order
    requires=$(systemctl show -p Requires --value "$net") || return 1
    order=$(systemctl show -p After --value "$net") || return 1
    [[ " $requires " == *" $prep "* && " $order " == *" $prep "* ]]
}
returned() {
    local pid count
    [[ $3 == "$(</proc/sys/kernel/random/boot_id)" ]] || return 1
    pid=$(systemctl show -p MainPID --value "$net") || return 1
    count=$(systemctl show -p NRestarts --value "$net") || return 1
    p12_restart_matches "$1" "$2" "$pid" "$count"
}
lab_report_start
lab_expect P12-A01 'SELinux enforcing' lab_ops_enforcing
if [[ $# == 5 ]]; then
    if [[ $2 == server01 ]]; then
        lab_expect P12-A07 'Démon arrêté' test "$(systemctl show -p ActiveState --value "$net")" = inactive
    fi
    lab_expect P12-A08 'Connexion refusée lorsque le service est arrêté' p12_connection_refused "$project/scripts/tcp-check.py" 10.200.10.11 "$port"
elif [[ $2 == server01 ]]; then
    lab_expect P12-A02 'Oneshot achevé avec succès' oneshot_state
    lab_expect P12-A03 'Démon sous UID non privilégié' server_state
    lab_expect P12-A04 'Unité activée de manière persistante' test "$(systemctl is-enabled "$net")" = enabled
    lab_expect P12-A05 'Réponse de santé sur le serveur' health
    lab_expect P12-A09 'Dépendance Requires et ordre After réellement chargés' dependencies
    if [[ $scenario == challenge ]]; then
        lab_expect P12-A10 'RestartSec effectif de cinq secondes et politique on-failure' test "$(systemctl show -p RestartUSec -p Restart --value "$net" | sort)" = $'5s\non-failure'
        if [[ $# == 8 ]]; then
            lab_expect P12-A11 'Autre MainPID et redémarrage automatique comptabilisé dans ce boot' returned "$6" "$7" "$8"
        else
            lab_not_tested P12-A11 'Reprise après échec à attester avec le relevé antérieur'
        fi
    fi
else
    lab_expect P12-A06 'Réponse de santé reçue depuis le pair' health
fi
lab_report_end
