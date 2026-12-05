#!/usr/bin/env bash
lab_record_valid() {
    local pattern='^[[:alnum:]][[:alnum:]_-]{11,63}' uuid='[[:xdigit:]]{8}(-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}'
    pattern+=$'\t''(infra01|server01|server02|exam01)'$'\t'"$uuid"$'\t'"$uuid"'$'
    [[ $1 =~ $pattern ]]
}

# Compare les tuples capturés par un administrateur dans les deux démarrages.
# Le dernier argument est le boot ID lu sur la machine qui effectue le contrôle.
lab_boot_records_match() {
    local before=$1 after=$2 current=$3 role=$4 identity
    lab_record_valid "$before" && lab_record_valid "$after" || return 1
    identity=${after%$'\t'*}
    [[ ${before%$'\t'*} == "$identity" && $identity == *$'\t'"$role"$'\t'* &&
        ${before##*$'\t'} != "${after##*$'\t'}" && ${after##*$'\t'} == "$current" ]]
}

lab_require_new_boot() {
    local current marker
    [[ $# == 3 ]] || return 2
    current=$(cat /proc/sys/kernel/random/boot_id) || return 3
    if ! lab_boot_records_match "$1" "$2" "$current" "$3"; then
        lab_log REFUS 'Preuves incompatibles : vérifier lab, rôle, UUID DMI et les deux boot IDs'
        return 3
    fi
    marker=$(lab_read_public_identity) || return 3
    if [[ ${marker//$'\n'/$'\t'} != "${2%$'\t'*}" ]]; then
        lab_log REFUS 'Preuve de redémarrage étrangère à la VM courante'
        return 3
    fi
}

lab_evidence_identity_matches() {
    [[ $1 == "$2"$'\t'"$3"$'\t'"${4,,}"$'\t'* ]]
}
