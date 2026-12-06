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

[[ $# == 7 || ($# == 4 && $2 == server02) ]] || {
    lab_usage "$0 LAB_ID server01|server02 UUID_DMI SCENARIO [INTERFACE MAC UUID_PROFIL]"
    exit 2
}
case $2 in server01 | server02) ;; *) exit 2 ;; esac
lab_require_target "$1" "$2" "$3" || exit "$?"
lab_ops_scenario "$4" || exit "$?"
scenario=$4
role=$2
dns_name="p21-$scenario.lab.test"
# shellcheck source=/dev/null
source "$lib/network.sh"
active() {
    local rows
    rows=$(nmcli -t --escape no -f UUID,DEVICE connection show --active) || return 1
    grep -Fxq -- "$1:$2" <<<"$rows"
}
pair_ssh() {
    timeout -k 2s 8s python3 "$lib/network-observation.py" ssh server01 "$1"
}
lab_report_start
if [[ $role == server01 && $# == 7 ]]; then
    lab_expect P21-A01 'Identité, adresses, routes et isolation P00' lab_require_isolated_interface "$5" "$6" 10.200.10.11/24 fd52:4853:4100:10::11/64
    lab_expect P21-A02 'Paramètres persistants du profil affecté' python3 "$project/scripts/network-state.py" profile "$scenario" "$5" "$6" "$7"
    lab_expect P21-A03 "UUID actif sur l'interface inventoriée" active "$7" "$5"
    lab_expect P21-A04 'NSS, DNS direct IPv4/IPv6 et DNS par défaut concordants' python3 "$project/scripts/network-state.py" dns "$dns_name"
    lab_expect P21-A05 'Nom statique du scénario' test "$(hostnamectl --static)" = "$dns_name"
    lab_expect P21-A06 'sshd activé au démarrage' test "$(systemctl is-enabled sshd.service)" = enabled
elif [[ $role == server02 && $# == 4 ]]; then
    lab_expect P21-A07 'Bannière SSH reçue par le pair IPv4' pair_ssh 4
    lab_expect P21-A08 'Bannière SSH reçue par le pair IPv6' pair_ssh 6
else
    exit 2
fi
lab_report_end
