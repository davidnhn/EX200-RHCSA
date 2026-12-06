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
lab_id=$1
role=$2
dmi=$3
interface=$4
mac=$5
ipv4=$6
ipv6=$7
shift 7

address_present() {
    ip -o "$1" address show dev "$interface" scope global | awk '{ print $4 }' | grep -Fxq -- "$2"
}

public_identity() {
    local marker=/etc/rhcsa-lab-public-id
    [[ ! -L $marker && -f $marker && $(stat -c '%u:%a' -- "$marker") == 0:644 &&
    $(cat -- "$marker") == "$lab_id"$'\n'"$role"$'\n'"${dmi,,}" ]]
}

lab_report_start
lab_expect P00-A01 'SELinux enforcing' test "$(getenforce)" = Enforcing
lab_expect P00-A02 'Interface unique, règles et routes de référence' lab_require_isolated_interface "$interface" "$mac" "$ipv4" "$ipv6"
lab_expect P00-A03 'Adresse IPv4 du profil' address_present -4 "$ipv4"
lab_expect P00-A04 'Adresse IPv6 du profil' address_present -6 "$ipv6"
lab_expect P00-A07 'Marque publique concordante avec le DMI' public_identity
if lab_disk_set "$role" "$@"; then
    lab_expect P00-A05 'Inventaire des disques attendu et distinct' true
    while (($#)); do
        lab_expect P00-A06 "Disque vierge confirmé : $1" lab_require_blank_disk "$1" "$2" "$3"
        shift 3
    done
else
    lab_expect P00-A05 'Inventaire des disques attendu et distinct' false
fi
lab_report_end
