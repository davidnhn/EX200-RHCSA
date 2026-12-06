#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C

[[ $# == 4 || ($# == 5 && $5 == --stopped) ]] || {
    lab_usage "$0 LAB_ID server01|server02 UUID_DMI SCENARIO [--stopped]"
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
connection_refused() {
    local status=0
    curl --noproxy '*' --silent --max-time 4 --output /dev/null + "http://10.200.10.11:$port/health" || status=$?
    [[ $status == 7 ]]
}
lab_report_start
lab_expect P12-A01 'SELinux enforcing' lab_ops_enforcing
if [[ $# == 5 ]]; then
    if [[ $2 == server01 ]]; then
        lab_expect P12-A07 'Démon arrêté' test "$(systemctl show -p ActiveState --value "$net")" = inactive
    fi
    lab_expect P12-A08 'Connexion refusée lorsque le service est arrêté' connection_refused
elif [[ $2 == server01 ]]; then
    lab_expect P12-A02 'Oneshot achevé avec succès' oneshot_state
    lab_expect P12-A03 'Démon sous UID non privilégié' server_state
    lab_expect P12-A04 'Unité activée de manière persistante' test "$(systemctl is-enabled "$net")" = enabled
    lab_expect P12-A05 'Réponse de santé sur le serveur' health
else
    lab_expect P12-A06 'Réponse de santé reçue depuis le pair' health
fi
lab_report_end
