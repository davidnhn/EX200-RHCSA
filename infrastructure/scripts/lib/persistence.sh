#!/usr/bin/env bash
# Compare des boot IDs issus du même inventaire. Le rapport retient aussi le UUID
# de VM afin de distinguer un redémarrage d'un changement d'instance.
lab_boot_changed() {
    local pattern='^[[:xdigit:]]{8}(-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}$'
    [[ $# == 2 && $1 =~ $pattern && $2 =~ $pattern && ${1,,} != "${2,,}" ]]
}

lab_require_new_boot() {
    local current
    [[ $# == 1 ]] || return 2
    current=$(cat /proc/sys/kernel/random/boot_id) || return 3
    if ! lab_boot_changed "$1" "$current"; then
        lab_log REFUS 'Identifiant mal formé ou démarrage inchangé'
        return 3
    fi
}
