#!/usr/bin/env bash
# Le contrôle du fichier et de l'identité est indépendant de l'exécution SSH.
p03_peer_matches() {
    local observed=$1 lab=$2 dmi=$3 digest=$4
    [[ $observed == "$lab"$'\nserver02\n'"${dmi,,}"$'\nserver02.lab.test\nrhcsa-peer\n'"$digest"$'\nrhcsa-peer 600' ]]
}

p03_pin_matches() {
    local file=$1 approved=$2 pin name key kind
    local -a lines
    [[ $approved =~ ^SHA256:[a-zA-Z0-9+/]{43}$ ]] || return 1
    mapfile -t lines <"$file" || return 1
    [[ ${#lines[@]} == 1 ]] || return 1
    read -r name kind key _ <<<"${lines[0]}"
    [[ $name == server02.lab.test && $kind == ssh-ed25519 && -n $key ]] || return 1
    pin=$(ssh-keygen -lf "$file" -E sha256) || return 1
    [[ $pin == "256 $approved "* ]]
}
