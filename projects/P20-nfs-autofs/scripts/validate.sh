#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C

[[ $# == 4 || ($# == 5 && $5 == --io && $4 == manual) ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO manual|persistent|autofs|expiry [--io]"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" || exit "$?"
scenario=$3
phase=$4
prefix="10.200.10.10:/srv/ex200-nfs/$scenario"
static=/mnt/ex200-p20-static
key="/mnt/ex200-p20-auto/$scenario"
direct=/mnt/ex200-p20-direct
options=rw,vers=4.2,proto=tcp,hard,nodev,nosuid
[[ $(id -u ex200-nfs-writer) == 45120 && $(id -g ex200-nfs-writer) == 45120 &&
$(id -u ex200-nfs-denied) == 45121 && " $(id -G ex200-nfs-denied) " != *' 45120 '* ]] || {
    lab_log REFUS 'Correspondance des comptes NFS de lab absente'
    exit 3
}
check_mount() {
    findmnt --json --list --output TARGET,SOURCE,FSTYPE,OPTIONS |
        python3 "$project/scripts/mounts.py" "$@"
}
static_fstab() {
    findmnt --fstab --json --list --output TARGET,SOURCE,FSTYPE,OPTIONS |
        python3 "$project/scripts/mounts.py" fstab "$static" "$prefix/shared"
}
check_read() {
    local output
    output=$(timeout -k 2s 8s runuser -u ex200-nfs-writer -- cat -- "$1/witness.txt") || return 1
    [[ $output == "EX200 $scenario $2" ]]
}
read_static() {
    check_mount mounted "$static" "$prefix/shared" && check_read "$static" shared
}
probe_allowed() {
    check_mount mounted "$static" "$prefix/shared" &&
        timeout -k 2s 8s runuser -u ex200-nfs-writer -- python3 "$project/scripts/io-probe.py" "$static/probe"
}
probe_denied() {
    local status=0
    check_mount mounted "$static" "$prefix/shared" || return 1
    timeout -k 2s 8s runuser -u "$1" -- python3 "$project/scripts/io-probe.py" "$static/probe" || status=$?
    [[ $status == 13 ]]
}
idle_mounts() {
    check_mount unmounted "$key" && check_mount unmounted "$direct"
}
approved_maps() {
    local file
    for file in /etc/auto.master.d/ex200-p20.autofs /etc/auto.ex200-p20-indirect /etc/auto.ex200-p20-direct; do
        [[ -f $file && ! -L $file && $(stat -c '%u:%a' -- "$file") == 0:644 ]] || return 1
    done
    [[ $(</etc/auto.ex200-p20-indirect) == "$scenario -fstype=nfs,$options $prefix/shared" &&
    $(</etc/auto.ex200-p20-direct) == "$direct -fstype=nfs,$options $prefix/direct" ]] &&
        grep -Fxq -- '/mnt/ex200-p20-auto /etc/auto.ex200-p20-indirect --timeout=45' /etc/auto.master.d/ex200-p20.autofs &&
        grep -Fxq -- '/- /etc/auto.ex200-p20-direct --timeout=45' /etc/auto.master.d/ex200-p20.autofs
}
retrigger() {
    check_read "$key" shared && check_read "$direct" direct &&
        check_mount mounted "$key" "$prefix/shared" && check_mount mounted "$direct" "$prefix/direct"
}
lab_report_start
lab_expect P20-A01 'SELinux enforcing côté client' lab_ops_enforcing
case $phase in
    manual | persistent)
        lab_expect P20-A02 'Source NFSv4.2 et options réellement montées' check_mount mounted "$static" "$prefix/shared"
        lab_expect P20-A03 'Lecture du témoin depuis le compte autorisé' read_static
        if [[ $phase == persistent ]]; then
            lab_expect P20-A04 'Entrée fstab du montage NFS approuvée' static_fstab
        elif [[ $# == 5 ]]; then
            lab_expect P20-A10 'Création, lecture et nettoyage par le compte autorisé' probe_allowed
            lab_expect P20-A11 'Écriture refusée au compte hors groupe' probe_denied ex200-nfs-denied
            lab_expect P20-A12 'Écriture refusée à root côté client' probe_denied root
        else
            lab_not_tested P20-A10 "Essai d'écriture explicite non demandé"
            lab_not_tested P20-A11 'Essai de refus du compte hors groupe non demandé'
            lab_not_tested P20-A12 'Essai de refus de root client non demandé'
        fi
        ;;
    autofs | expiry)
        lab_expect P20-A05 'Autofs actif' systemctl is-active --quiet autofs.service
        lab_expect P20-A06 'Autofs activé au démarrage' test "$(systemctl is-enabled autofs.service)" = enabled
        if [[ $phase == expiry ]]; then
            lab_expect P20-A07 'Montages NFS expirés lors du relevé sans parcours' idle_mounts
        fi
        lab_expect P20-A09 'Cartes de lab et sources approuvées avant tout accès' approved_maps
        if approved_maps; then
            lab_expect P20-A08 'Accès avec déclenchement direct et indirect et lecture du témoin' retrigger
        else
            lab_not_tested P20-A08 'Déclenchement omis en présence de cartes inattendues'
        fi
        ;;
    *) exit 2 ;;
esac
lab_report_end
