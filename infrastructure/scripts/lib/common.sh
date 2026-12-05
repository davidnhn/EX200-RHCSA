#!/usr/bin/env bash
# Codes partagés : 1 assertion échouée, 2 usage/prérequis, 3 garde de sécurité.

lab_log() {
    printf '[%s] %s\n' "$1" "$2" >&2
}

lab_usage() {
    lab_log USAGE "$1"
    return 2
}

# Canonicalise un dossier d'exercice existant et refuse les cibles trop larges.
# Ce garde ne confère aucun privilège et ne valide pas l'identité de la VM.
lab_workspace() {
    local path
    [[ $# == 1 && -d $1 && ! -L $1 ]] || {
        lab_usage 'Dossier de travail attendu'
        return 2
    }
    path=$(cd -- "$1" && pwd -P) || return 2
    [[ $path != / && $path != "$HOME" && $path != /etc && $path != /usr && $path != /var ]] ||
        {
            lab_usage 'Dossier trop large'
            return 2
        }
    printf '%s\n' "$path"
}
