#!/usr/bin/env bash
# L'espace privé est dans la zone de données de l'utilisateur. Un test ou un
# poste configuré via XDG peut choisir un autre parent privé existant.
lab_workspace_root() {
    local parent=${RHCSA_WORKSPACE_PARENT:-$HOME/.local/share} root current part
    [[ $EUID != 0 && $parent == /* && $parent != / && $parent != *$'\n'* ]] || return 3
    root=$parent/ex200/workspaces
    # Comparer la forme lexicale et la forme résolue, même avant création.
    [[ $(realpath -ms -- "$root") == "$root" && $(realpath -m -- "$root") == "$root" ]] || return 3
    if [[ $1 == create && $parent == "$HOME/.local/share" && ! -d $parent ]]; then
        [[ $(realpath -e -- "$HOME") == "$HOME" && -O $HOME ]] || return 3
        (
            umask 077
            mkdir -p -- "$parent"
        ) || return 3
    fi
    [[ -d $parent && -O $parent && ! -L $parent ]] || return 3
    current=$parent
    for part in ex200 workspaces; do
        current=$current/$part
        if [[ ! -e $current && ! -L $current && $1 == create ]]; then
            (
                umask 077
                mkdir -- "$current"
            ) || return 3
        fi
        [[ -d $current && -O $current && ! -L $current &&
            $(stat -c '%a' -- "$current") == 700 ]] || return 3
    done
    printf '%s\n' "$root"
}

lab_workspace_path() {
    local name=$1 operation=$2 root
    [[ $name =~ ^[a-zA-Z0-9][a-zA-Z0-9_-]{0,62}$ ]] || return 3
    root=$(lab_workspace_root "$operation") || return 3
    printf '%s/%s\n' "$root" "$name"
}

lab_scenario() {
    case "$1" in
        guided | autonomous | challenge) return 0 ;;
        *) return 2 ;;
    esac
}

lab_create_workspace() {
    local project=$1 name=$2 scenario=$3 path input
    lab_scenario "$scenario" || return 2
    input=$project/fixtures/input
    if [[ $scenario != guided ]]; then input=$project/fixtures/$scenario; fi
    [[ -d $input ]] || return 2
    path=$(lab_workspace_path "$name" create) || return 3
    # mkdir sans -p réserve une instance neuve et refuse fichiers et liens.
    (
        umask 077
        mkdir -- "$path" && printf '%s\n%s\n' "${project##*/}" "$scenario" >"$path/.ex200-scenario" &&
            cp -R -- "$input/." "$path/"
    ) || return 2
    printf '%s\n' "$path"
}

lab_open_workspace() {
    local project=$1 name=$2 marker
    WORK=$(lab_workspace_path "$name" read) || return 3
    [[ -d $WORK && -O $WORK && ! -L $WORK && $(stat -c '%a' -- "$WORK") == 700 ]] || return 3
    marker=$WORK/.ex200-scenario
    lab_regular_artifact "$WORK" .ex200-scenario || return 3
    [[ $(stat -c '%a' -- "$marker") == 600 ]] || return 3
    local -a lines
    mapfile -t lines <"$marker" || return 3
    [[ ${#lines[@]} == 2 && ${lines[0]} == "${project##*/}" ]] || return 3
    SCENARIO=${lines[1]}
    lab_scenario "$SCENARIO" || return 3
}

# Les artéfacts lus ne traversent aucun lien. Un projet qui évalue un lien doit
# d'abord valider son parent, sa cible textuelle et le chemin final attendu.
lab_plain_path() {
    local work=$1 path=$1/$2
    [[ $(realpath -e -- "$path") == "$path" && $path == "$work/"* && ! -L $path ]]
}

lab_regular_artifact() {
    lab_plain_path "$@" && [[ -f $1/$2 && -r $1/$2 && -O $1/$2 ]]
}

lab_compare_artifact() {
    lab_regular_artifact "$1" "$2" && cmp -s -- "$1/$2" "$3"
}
