#!/usr/bin/env bash
# Vérification invitée de référence P00. Le composant Python inspecte le JSON
# d'iproute2 en lecture seule ; VBoxManage fournit la preuve côté hôte.
lab_require_isolated_interface() {
    [[ $# == 4 ]] || return 3
    local dir
    dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P) || return 3
    python3 "$dir/network-check.py" "$@"
}
