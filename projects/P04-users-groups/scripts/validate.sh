#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
[[ $# == 2 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"

account_matches() {
    local name=$1 uid=$2 gid=$3 shell=$4 account username password uid_actual gid_actual comment home shell_actual
    account=$(getent -s files passwd "$name") || return 1
    IFS=: read -r username password uid_actual gid_actual comment home shell_actual <<<"$account"
    [[ $username == "$name" && $uid_actual == "$uid" && $gid_actual == "$gid" &&
        $shell_actual == "$shell" && $password == x ]] || return 1
    if [[ $shell == /bin/bash ]]; then
        [[ -d $home && ! -L $home && $(stat -c %u -- "$home") == "$uid" ]] || return 1
    fi
    if [[ $name == rhcsa-analyst ]]; then
        [[ $comment == "Analyste exploitation" ]] || return 1
    fi
    if [[ $name == rhcsa-batch ]]; then
        [[ ! -e $home ]] || return 1
    fi
}

group_matches() {
    local name=$1 gid=$2 group
    group=$(getent -s files group "$name") || return 1
    [[ $group == "$name":*:"$gid":* ]]
}

members_include() {
    id -Gn -- "$1" | tr ' ' '\n' | grep -Fxq -- "$2"
}

account_aging_matches() {
    # Ne journalise jamais le champ mot de passe issu de shadow.
    local expected_expiry
    expected_expiry=$(($(date -u -d 2099-12-31 +%s) / 86400))
    getent -s files shadow rhcsa-analyst |
        awk -F: -v expiry="$expected_expiry" \
            '$2 !~ /^([!*]|$)/ && $4 == 1 && $5 == 45 && $6 == 7 && $8 == expiry { ok = 1 } END { exit !ok }'
}

can_delegate() {
    sudo -n -l -U rhcsa-analyst /usr/bin/systemctl is-active sshd.service >/dev/null &&
        runuser -u rhcsa-analyst -- sudo -n /usr/bin/systemctl is-active sshd.service >/dev/null
}

denies_alternate() {
    local code=0
    sudo -n -l -U rhcsa-analyst /usr/bin/systemctl is-active crond.service >/dev/null 2>&1 || code=$?
    [[ $code == 1 ]]
}

absent_local() {
    local code=0
    getent -s files "$1" "$2" >/dev/null || code=$?
    [[ $code == 2 ]]
}

lab_report_start
lab_expect 'Groupe exploitation local' group_matches rhcsa-ops 45200
lab_expect 'Groupe audit local' group_matches rhcsa-audit 45201
lab_expect 'Analyste local' account_matches rhcsa-analyst 45210 45201 /bin/bash
lab_expect 'Compte de service séparé' account_matches rhcsa-batch 45211 45200 /sbin/nologin
lab_expect 'Relecteur local' account_matches rhcsa-review 45213 45201 /bin/bash
lab_expect 'Utilisateur externe au groupe collaboratif' account_matches rhcsa-outsider 45212 45201 /bin/bash
lab_expect 'Analyste dans le groupe exploitation' members_include rhcsa-analyst rhcsa-ops
lab_expect 'Relecteur dans le groupe exploitation' members_include rhcsa-review rhcsa-ops
lab_expect 'Compte éphémère retiré' absent_local passwd rhcsa-temp
lab_expect 'Groupe éphémère retiré' absent_local group rhcsa-temp
lab_expect "Vieillissement et échéance de l'analyste" account_aging_matches
lab_expect 'Syntaxe de sudoers intègre' visudo -c -q
lab_expect 'Contrôle SSH délégué en pratique' can_delegate
lab_expect 'Autre commande hors délégation' denies_alternate
# L'identité doit être calculée dans le shell de connexion de l'analyste.
# shellcheck disable=SC2016
lab_expect 'Identité dans une nouvelle session' runuser -l rhcsa-analyst -c 'test "$(id -un)" = rhcsa-analyst'
lab_expect 'Cible multi-utilisateur active' systemctl is-active --quiet multi-user.target
lab_report_end
