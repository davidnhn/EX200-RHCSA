#!/usr/bin/env bash
p05_creation_matches() {
    [[ $1 == "$3:$5" && $2 == "$4:$5" ]]
}

p05_mode_is() {
    [[ ! -L $1 && $(stat -c '%a:%U:%G' -- "$1" 2>/dev/null) == "$2" ]]
}

p05_cleanup() {
    local path=$1 failed=0
    [[ ! -L $path && -d $path ]] || return 1
    if [[ -e $path/file || -L $path/file ]]; then unlink -- "$path/file" || failed=1; fi
    if [[ -e $path/dir ]]; then rmdir -- "$path/dir" || failed=1; fi
    rmdir -- "$path" || failed=1
    return "$failed"
}

# Le conteneur reste privé jusqu'à l'observation du mode dans le shell de
# connexion. On ouvre ensuite sa traversée au groupe pour les essais d'I/O.
# Les fragments entre apostrophes sont évalués sous le compte de la sonde.
# shellcheck disable=SC2016
p05_probe_creation() (
    local parent=$1 actor=$2 reviewer=$3 outsider=$4 expected_file=$5 expected_dir=$6 probe status=0
    probe=$(runuser -u "$actor" -- mktemp -d -- "$parent/.ex200.XXXXXXXX") || return 1
    trap 'status=$?; p05_cleanup "$probe" || status=1; exit "$status"' EXIT
    trap 'exit 1' HUP INT TERM
    runuser -u "$actor" -- /bin/bash -lc 'set -e; printf "seed\n" >"$1/file"; mkdir -- "$1/dir"' bash "$probe" || return 1
    p05_creation_matches "$(stat -c '%a:%G' -- "$probe/file")" "$(stat -c '%a:%G' -- "$probe/dir")" \
        "$expected_file" "$expected_dir" rhcsa-ops || return 1
    runuser -u "$actor" -- chmod g+x -- "$probe" || return 1
    runuser -u "$reviewer" -- cmp -s -- "$probe/file" - <<<seed || return 1
    if [[ $expected_file == 640 ]]; then
        if runuser -u "$reviewer" -- sh -c 'printf "bad\n" >>"$1"' sh "$probe/file" 2>/dev/null; then return 1; fi
        runuser -u "$actor" -- chmod g+w -- "$probe/file" || return 1
    fi
    runuser -u "$reviewer" -- sh -c 'printf "review\n" >>"$1"' sh "$probe/file" || return 1
    if runuser -u "$outsider" -- cat -- "$probe/file" >/dev/null 2>&1; then return 1; fi
    if runuser -u "$outsider" -- sh -c 'printf "bad\n" >>"$1"' sh "$probe/file" 2>/dev/null; then return 1; fi
    cmp -s -- "$probe/file" - <<<$'seed\nreview'
)

p05_probe_sticky() (
    local parent=$1 actor=$2 reviewer=$3 first='' own='' status=0 item
    # Le nettoyage vise uniquement les deux noms créés par mktemp.
    trap 'status=$?; for item in "$first" "$own"; do
        if [[ -n $item && -d $item ]]; then rmdir -- "$item" || status=1; fi
    done; exit "$status"' EXIT
    trap 'exit 1' HUP INT TERM
    first=$(runuser -u "$actor" -- mktemp -d -- "$parent/.ex200-owner.XXXXXXXX") || return 1
    own=$(runuser -u "$reviewer" -- mktemp -d -- "$parent/.ex200-review.XXXXXXXX") || return 1
    runuser -u "$reviewer" -- rmdir -- "$own" || return 1
    if runuser -u "$reviewer" -- rmdir -- "$first" 2>/dev/null; then return 1; fi
    [[ -d $first ]] && runuser -u "$actor" -- rmdir -- "$first"
)
