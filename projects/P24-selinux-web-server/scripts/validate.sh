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

[[ $# == 4 ]] || {
    lab_usage "$0 LAB_ID server01|server02 UUID_DMI SCENARIO"
    exit 2
}
case $2 in server01 | server02) ;; *) exit 2 ;; esac
lab_require_target "$1" "$2" "$3" || exit "$?"
lab_ops_scenario "$4" || exit "$?"
# shellcheck source=/dev/null
source "$lib/selinux-observation.sh"
scenario=$4
role=$2
case $scenario in guided) port=18181 ;; autonomous) port=18182 ;; challenge) port=18183 ;; esac
webroot=/srv/ex200-p24-$scenario
example="/ex200-p24-$scenario"
relay="/ex200-relay-$scenario/probe.txt"
policy_port() {
    semanage port -l -C | python3 "$lib/selinux-state.py" port http_port_t tcp "$port"
}
relay_enabled() {
    [[ $(getsebool httpd_can_network_relay) == 'httpd_can_network_relay --> on' &&
    $(getsebool httpd_can_network_connect) == 'httpd_can_network_connect --> off' ]] &&
        semanage boolean -l -C | grep -Eq '^httpd_can_network_relay[[:space:]]+\([[:space:]]*on[[:space:]]*,[[:space:]]*on[[:space:]]*\)'
}
blocked_content() {
    [[ -f $webroot/holdback.txt && ! -L $webroot/holdback.txt ]] &&
        lab_selinux_type default_t stat -c '%C' -- "$webroot/holdback.txt" &&
        matchpathcon -V "$webroot/holdback.txt"
}
web_response() {
    python3 "$lib/network-observation.py" http server01 "$1" "$port" "$example/probe.txt" 200 "EX200 P24 $scenario"
}
relay_response() {
    python3 "$lib/network-observation.py" http server01 "$1" "$port" "$relay" 200 "EX200 P24 backend $scenario"
}
refusal() {
    python3 "$lib/network-observation.py" http server01 "$1" "$port" "$example/holdback.txt" 403
}
lab_report_start
if [[ $role == server01 ]]; then
    lab_expect P24-A01 'SELinux enforcing actuellement' lab_ops_enforcing
    lab_expect P24-A02 'Mode déclaré pour un démarrage ordinaire' lab_selinux_boot
    lab_expect P24-A03 'Apache réel en domaine httpd_t' lab_httpd_domain
    lab_expect P24-A04 'Association locale permanente du port http_port_t/tcp' policy_port
    lab_expect P24-A05 'Fichier web correct et règle fcontext effective' lab_httpd_content "$webroot/probe.txt"
    lab_expect P24-A06 'Relais actif et persistant, permission réseau générale éteinte' relay_enabled
    lab_expect P24-A07 'Témoin de refus étiqueté selon sa règle persistante' blocked_content
    lab_expect P24-A08 'Apache activé au démarrage' test "$(systemctl is-enabled httpd.service)" = enabled
    lab_expect P24-A09 'Configuration Apache analysable' httpd -t
else
    lab_expect P24-A10 'Contenu statique lu par le pair IPv4' web_response 4
    lab_expect P24-A11 'Contenu statique lu par le pair IPv6' web_response 6
    lab_expect P24-A12 'Relais Apache depuis le pair IPv4' relay_response 4
    lab_expect P24-A13 'Relais Apache depuis le pair IPv6' relay_response 6
    lab_expect P24-A14 'Autre accès toujours refusé en IPv4' refusal 4
    lab_expect P24-A15 'Autre accès toujours refusé en IPv6' refusal 6
fi
lab_report_end
