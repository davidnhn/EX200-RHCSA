#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
# shellcheck source=/dev/null
source "$lib/network.sh"
# shellcheck source=/dev/null
source "$lib/storage.sh"

if (($# < 7 || ($# - 7) % 3 != 0)); then
    lab_usage "$0 LAB_ID ROLE UUID_DMI INTERFACE MAC IPV4_CIDR IPV6_CIDR [BY_ID OCTETS ID_PATH ...]"
    exit 2
fi
lab_require_target "$1" "$2" "$3" || exit "$?"
interface=$4
mac=$5
ipv4=$6
ipv6=$7
shift 7

address_present() {
    ip -o "$1" address show dev "$interface" scope global | awk '{ print $4 }' | grep -Fxq -- "$2"
}

lab_report_start
lab_expect 'SELinux enforcing' test "$(getenforce)" = Enforcing
lab_expect 'Interface attendue et aucune route par défaut IPv4 ou IPv6' lab_require_isolated_interface "$interface" "$mac"
lab_expect 'Adresse IPv4 du profil' address_present -4 "$ipv4"
lab_expect 'Adresse IPv6 du profil' address_present -6 "$ipv6"
while (($#)); do
    lab_expect "Disque vierge confirmé : $1" lab_require_blank_disk "$1" "$2" "$3"
    shift 3
done
lab_report_end
