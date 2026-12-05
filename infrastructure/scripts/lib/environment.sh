#!/usr/bin/env bash
# Contrat positionnel de l'identité ; la marque n'est jamais exécutée ou sourcée.
lab_identity_matches() {
    local os=$1 major=$2 virt=$3 actual_uuid=$4 metadata=$5 marker=$6
    local lab_id=$7 role=$8 expected_uuid=$9
    [[ $os == rhel && $major == 10 && $virt == oracle && $metadata == '0 600' &&
        $lab_id =~ ^[a-zA-Z0-9][a-zA-Z0-9_-]{11,63}$ &&
        $role =~ ^(infra01|server01|server02|exam01)$ &&
        $expected_uuid =~ ^[[:xdigit:]]{8}(-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}$ &&
        ${actual_uuid,,} == "${expected_uuid,,}" &&
        $marker == "$lab_id"$'\n'"$role"$'\n'"${expected_uuid,,}" ]]
}

# Vérifie une identité explicitement fournie avant toute opération privilégiée.
# Oracle est le résultat de systemd-detect-virt pour VirtualBox.
lab_require_target() {
    if [[ $# != 3 || $EUID != 0 || ! -r /etc/os-release || ! -r /sys/class/dmi/id/product_uuid ||
        -L /etc/rhcsa-lab-id || ! -f /etc/rhcsa-lab-id ]]; then
        lab_log REFUS 'Cible, droits ou marqueurs de VM manquants'
        return 3
    fi
    local os version virt uuid metadata marker
    os=$(sed -n 's/^ID=//p' /etc/os-release) || return 3
    version=$(sed -n 's/^VERSION_ID=//p' /etc/os-release) || return 3
    os=${os//\"/}
    version=${version//\"/}
    virt=$(systemd-detect-virt --vm) || return 3
    uuid=$(cat /sys/class/dmi/id/product_uuid) || return 3
    metadata=$(stat -c '%u %a' -- /etc/rhcsa-lab-id) || return 3
    marker=$(cat -- /etc/rhcsa-lab-id) || return 3
    if ! lab_identity_matches "$os" "${version%%.*}" "$virt" "$uuid" "$metadata" "$marker" "$@"; then
        lab_log REFUS 'Le système, le rôle et la marque du lab doivent correspondre'
        return 3
    fi
}

# La marque publique décrit les mêmes identifiants que la marque protégée.
# Seul l’administrateur la crée après vérification sur la console. Elle permet
# les contrôles du compte apprenant sans ouvrir la lecture du DMI à ce compte.
lab_read_public_identity() {
    local marker=/etc/rhcsa-lab-public-id
    [[ ! -L $marker && -f $marker && $(stat -c '%u:%a' -- "$marker") == 0:644 ]] || return 3
    cat -- "$marker"
}
