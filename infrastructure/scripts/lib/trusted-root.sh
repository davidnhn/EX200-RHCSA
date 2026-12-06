#!/usr/bin/env bash
# À appeler depuis la copie revue installée par root, avant les composants du cours.
lab_require_trusted_code() {
    local path=$1 owner mode drift
    [[ $path == /usr/local/libexec/ex200/course ]] || return 3
    for path in /usr /usr/local /usr/local/libexec /usr/local/libexec/ex200 "$1"; do
        [[ -d $path && ! -L $path ]] || return 3
        read -r owner mode < <(/usr/bin/stat -c '%u %a' -- "$path")
        [[ $owner == 0 && $mode =~ ^[0-7]{3,4}$ ]] && ((!(8#$mode & 8#022))) || return 3
    done
    drift=$(/usr/bin/find "$1" \( ! -user root -o -perm /022 -o ! \( -type f -o -type d \) \) -print -quit) ||
        return 3
    [[ -z $drift ]] || return 3
    unset BASH_ENV ENV PYTHONPATH PYTHONHOME
    export PATH=/usr/sbin:/usr/bin:/sbin:/bin
}
