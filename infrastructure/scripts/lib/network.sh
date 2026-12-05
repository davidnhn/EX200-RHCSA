#!/usr/bin/env bash
# Refuse les interfaces non inventoriées, un MAC inattendu et une route par défaut.
# La vérification ne prouve pas l'absence de NAT côté hyperviseur.
lab_network_matches() {
    local expected_interface=$1 expected_mac=$2 interface=$3 mac=$4 defaults=$5
    [[ $interface =~ ^[[:alnum:]_.-]{1,15}$ && $interface != lo &&
        $expected_interface == "$interface" && $mac =~ ^([[:xdigit:]]{2}:){5}[[:xdigit:]]{2}$ &&
        ${expected_mac,,} == "${mac,,}" && -z $defaults ]]
}

lab_require_isolated_interface() {
    [[ $# == 2 && $1 =~ ^[[:alnum:]_.-]{1,15}$ && -r /sys/class/net/$1/address ]] || return 3
    local mac ipv4 ipv6
    mac=$(cat -- "/sys/class/net/$1/address") || return 3
    ipv4=$(ip -4 route show default) || return 3
    ipv6=$(ip -6 route show default) || return 3
    lab_network_matches "$1" "$2" "$1" "$mac" "$ipv4$ipv6"
}
