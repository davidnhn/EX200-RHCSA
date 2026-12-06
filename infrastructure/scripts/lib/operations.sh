#!/usr/bin/env bash
# Chargé par les validateurs en lecture seule du lot 4.
_ex200_operations_root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
# shellcheck source=/dev/null
source "$_ex200_operations_root/common.sh"
# shellcheck source=/dev/null
source "$_ex200_operations_root/environment.sh"
# shellcheck source=/dev/null
source "$_ex200_operations_root/assertions.sh"
# shellcheck source=/dev/null
source "$_ex200_operations_root/persistence.sh"

lab_ops_scenario() {
    case $1 in
        guided | autonomous | challenge) ;;
        *)
            lab_log REFUS 'Scénario inconnu'
            return 2
            ;;
    esac
}

lab_ops_token() {
    [[ $1 =~ ^[0-9a-f]{16}$ ]]
}

lab_ops_enforcing() {
    [[ $(getenforce) == Enforcing ]]
}

lab_ops_after() {
    lab_require_new_boot "$1" "$2" "$3" &&
        lab_evidence_identity_matches "$2" "$4" "$3" "$5" ||
        return 3
}

lab_ops_public_target() {
    local public virt
    ((EUID != 0)) || return 3
    public=$(lab_read_public_identity) || return 3
    virt=$(systemd-detect-virt --vm) || return 3
    [[ $virt == oracle && $public == "$1"$'\n'"$2"$'\n'"${3,,}" ]] &&
        grep -Eq '^ID="?rhel"?$' /etc/os-release &&
        grep -Eq '^VERSION_ID="?10([.]|"?$)' /etc/os-release || return 3
}
