#!/usr/bin/env bash
# Prévol conservateur pour disques d’exercice. Ce module lit l’état bloc.
# Les valeurs observées (UUID du support et port SATA) viennent de l'inventaire
# corrélé à la console. L'invité compare le lien bloc et le chemin udev.
lab_disk_set() {
    local role=$1 first second
    shift
    case "$role" in
        infra01 | server02)
            [[ $# == 0 ]]
            return
            ;;
        server01 | exam01) [[ $# == 6 ]] || return 1 ;;
        *) return 1 ;;
    esac
    [[ $1 =~ ^/dev/disk/by-id/[^/]+$ && $4 =~ ^/dev/disk/by-id/[^/]+$ &&
        $1 != "$4" && $2 == 8589934592 && $5 == 8589934592 &&
        -n $3 && -n $6 && $3 != "$6" ]] || return 1
    first=$(readlink -e -- "$1") && second=$(readlink -e -- "$4") || return 1
    [[ $first == /dev/* && $second == /dev/* && $first != "$second" ]]
}

lab_blank_disk_matches() {
    local expected_path=$1 expected_size=$2 expected_udev=$3 type=$4 size=$5 records=$6 udev_path=$7 signatures=$8 root_ancestry=$9 block=${10}
    [[ $expected_path == /dev/disk/by-id/* && $type == disk &&
        $expected_size =~ ^[1-9][0-9]*$ && $size == "$expected_size" &&
        -n $expected_udev && $expected_udev == "$udev_path" &&
        $records == "$block" && -z $signatures && -n $root_ancestry &&
        $'\n'$root_ancestry$'\n' != *$'\n'"$block"$'\n'* ]]
}

lab_require_blank_disk() {
    [[ $# == 3 && $1 =~ ^/dev/disk/by-id/[^/]+$ && -L $1 ]] || return 3
    local block type size records udev_path signatures source root_ancestry
    block=$(readlink -e -- "$1") || return 3
    [[ -b $block ]] || return 3
    type=$(lsblk -dnro TYPE -- "$block") || return 3
    size=$(lsblk -bdnro SIZE -- "$block") || return 3
    records=$(lsblk -nrpo NAME -- "$block") || return 3
    udev_path=$(udevadm info --query=property --name="$block" | sed -n 's/^ID_PATH=//p') || return 3
    signatures=$(wipefs --no-act --noheadings --output TYPE -- "$block") || return 3
    source=$(findmnt -nro SOURCE /) || return 3
    [[ -b $source ]] || return 3
    root_ancestry=$(lsblk -snrpo NAME -- "$source") || return 3
    # Une lecture incapable de prouver l'absence d'usage fait échouer le contrôle.
    local uses swap_devices physical_volumes holder mountpoints
    swap_devices=$(swapon --noheadings --raw --output NAME) || return 3
    physical_volumes=$(pvs --readonly --nohints --noheadings --options pv_name) || return 3
    mountpoints=$(lsblk -dnro MOUNTPOINTS -- "$block") || return 3
    for holder in "/sys/class/block/${block##*/}/holders/"*; do
        [[ ! -e $holder ]] || return 3
    done
    uses=$(printf '%s\n%s\n' "$swap_devices" "$physical_volumes" | awk 'NF { print $1 }') || return 3
    [[ -z $mountpoints && $'\n'$uses$'\n' != *$'\n'"$block"$'\n'* ]] || return 3
    lab_blank_disk_matches "$@" "$type" "$size" "$records" "$udev_path" "$signatures" "$root_ancestry" "$block"
}

# LOT 5. Comparaison en lecture seule d'un état approuvé avec les périphériques
# et leurs dépendances. Les anciens points d'entrée P00 gardent leur contrat.
lab_storage_read() {
    local directory
    directory=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P) || return 3
    python3 "$directory/storage_probe.py" "$@"
}
