#!/usr/bin/env bash
# Teste une copie de travail de l'apprenant en utilisateur ordinaire. Le
# répertoire est privé et nous supprimons uniquement les deux sorties créées.
# Ce dispositif borne le temps et l'environnement, pas les droits de cet UID.
lab_script_case() (
    local program=$1 search_path=$2 expected_status=$3 expected_output=$4 error_tag=$5 dir status=0
    shift 5
    ((EUID != 0)) || return 1
    dir=$(mktemp -d -- /tmp/ex200-script.XXXXXXXX) || return 1
    trap 'rm -f -- "$dir/stdout" "$dir/stderr"; rmdir -- "$dir" || exit 1' EXIT
    timeout -k 1s 5s env -i PATH="$search_path" LC_ALL=C \
        bash --noprofile --norc -- "$program" "$@" >"$dir/stdout" 2>"$dir/stderr" || status=$?
    [[ $status == "$expected_status" ]] || return 1
    printf '%s' "$expected_output" | cmp -s -- - "$dir/stdout" || return 1
    if [[ -z $error_tag ]]; then
        [[ ! -s $dir/stderr ]]
    else
        grep -Eq "^$error_tag([[:space:]]|:|$)" "$dir/stderr"
    fi
)
