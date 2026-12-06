#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(/usr/bin/dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
lib=$course/infrastructure/scripts/lib
if ((EUID == 0)); then
    [[ $course == /usr/local/libexec/ex200/course ]] || exit 3
    # shellcheck source=/dev/null
    source "$lib/trusted-root.sh"
    lab_require_trusted_code "$course" || exit 3
fi
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
# shellcheck source=projects/P04-users-groups/scripts/scenario.sh
source "$project/scripts/scenario.sh"
[[ $# == 2 || $# == 3 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI [autonomous|challenge]"
    exit 2
}
p04_profile "${3:-autonomous}" || exit 2
lab_require_target "$1" server01 "$2" || exit "$?"
# shellcheck source=/dev/null
source "$project/scripts/policy.sh"

account_matches() {
    local account name field uid gid comment home shell
    account=$(getent -s files passwd "$1") || return 1
    IFS=: read -r name field uid gid comment home shell <<<"$account"
    [[ $name == "$1" && $field == x && $uid == "$2" && $gid == "$3" && $shell == "$4" ]] || return 1
    if [[ $shell == /bin/bash ]]; then
        [[ -d $home && ! -L $home && $(stat -c %u -- "$home") == "$uid" ]] || return 1
    else
        [[ ! -e $home && ! -L $home ]] || return 1
    fi
    [[ $name != "$operator" || $comment == "$description" ]]
}

group_matches() {
    local entry
    entry=$(getent -s files group "$1") || return 1
    [[ $entry == "$1":*:"$2":* ]]
}

groups_match() {
    local name=$1 actual
    shift
    actual=$(id -Gn -- "$name") || return 1
    p04_groups_match "$actual" "$@"
}

account_aging_matches() {
    local expiry_secs now_secs
    expiry_secs=$(date -u -d "$expiry" +%s) || return 1
    now_secs=$(date -u +%s) || return 1
    getent -s files shadow "$operator" |
        p04_password_dates_match "$minimum" "$maximum" "$warn" "$inactivity" "$((expiry_secs / 86400))" "$((now_secs / 86400))"
}

policy_metadata() {
    [[ ! -L $policy && -f $policy && $(stat -c '%u:%g:%a' -- "$policy") == 0:0:440 ]] &&
        visudo -c -q
}

only_delegate() {
    local listing
    listing=$(LC_ALL=C sudo -n -l -U "$operator") || return 1
    p04_sudo_list_matches "$listing" "$operator" "/usr/bin/systemctl is-active $unit"
}

no_sudo() {
    local listing rc=0
    listing=$(LC_ALL=C sudo -n -l -U "$1" 2>&1) || rc=$?
    [[ $rc == 1 && $listing == *"User $1 is not allowed to run sudo on "* ]]
}

actual_access() {
    sudo -n -l -U "$operator" /usr/bin/systemctl is-active "$unit" >/dev/null &&
        runuser -u "$operator" -- sudo -n /usr/bin/systemctl is-active "$unit" >/dev/null
}

denied_access() {
    local rc=0 refusal
    sudo -n -l -U "$operator" /usr/bin/systemctl is-active "$alternative" >/dev/null 2>&1 || rc=$?
    [[ $rc == 1 ]] || return 1
    rc=0
    refusal=$(LC_ALL=C runuser -u "$operator" -- sudo -n /usr/bin/systemctl is-active "$alternative" 2>&1) || rc=$?
    [[ $rc == 1 && $refusal == *sudo:* ]]
}

absent_local() {
    local rc=0
    getent -s files "$1" "$2" >/dev/null || rc=$?
    [[ $rc == 2 ]]
}

lab_report_start
lab_expect P04-A01 'Groupe opérationnel local' group_matches "$team" "$team_gid"
lab_expect P04-A02 'Groupe de journalisation local' group_matches "$ledger" "$ledger_gid"
lab_expect P04-A03 'Opérateur local et home' account_matches "$operator" "$operator_uid" "$ledger_gid" /bin/bash
lab_expect P04-A04 'Service séparé sans home' account_matches "$service" "$service_uid" "$team_gid" /sbin/nologin
lab_expect P04-A05 'Relecteur local et home' account_matches "$reviewer" "$reviewer_uid" "$ledger_gid" /bin/bash
lab_expect P04-A06 'Intervenant externe et home' account_matches "$outsider" "$outsider_uid" "$ledger_gid" /bin/bash
lab_expect P04-A07 "Groupes exacts de l'opérateur" groups_match "$operator" "$ledger" "$team"
lab_expect P04-A08 'Groupes exacts du relecteur' groups_match "$reviewer" "$ledger" "$team"
lab_expect P04-A09 'Groupes exacts du service' groups_match "$service" "$team"
lab_expect P04-A10 "Groupes exacts de l'intervenant" groups_match "$outsider" "$ledger"
lab_expect P04-A11 'Compte temporaire absent à la fin' absent_local passwd rhcsa-temp
lab_expect P04-A12 'Groupe temporaire absent à la fin' absent_local group rhcsa-temp
lab_expect P04-A13 "Valeurs shadow et dates d'échéance" account_aging_matches
lab_expect P04-A14 'Propriétaire, mode et syntaxe du fragment sudoers' policy_metadata
lab_expect P04-A15 'Une seule autorisation effective de délégation' only_delegate
lab_expect P04-A16 'Relecteur sans privilège sudo' no_sudo "$reviewer"
lab_expect P04-A17 'Service sans privilège sudo' no_sudo "$service"
lab_expect P04-A18 'Intervenant sans privilège sudo' no_sudo "$outsider"
lab_expect P04-A19 'Commande autorisée effectivement exécutable' actual_access
lab_expect P04-A20 'Commande alternative refusée par la politique' denied_access
# L'identité doit être calculée dans le shell cible.
# shellcheck disable=SC2016
lab_expect P04-A21 'Identité réelle et effective dans une session fraîche' runuser -u "$operator" -- \
    /bin/bash -lc '[[ $(id -un) == "$1" && $(id -run) == "$1" ]]' bash "$operator"
lab_expect P04-A22 'Cible multi-utilisateur active' systemctl is-active --quiet multi-user.target
lab_not_tested P04-A23 'Création, modification et suppression à attester par les preuves intermédiaires'
lab_report_end
