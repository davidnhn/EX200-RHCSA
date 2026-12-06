#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(/usr/bin/dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
lib=$course/infrastructure/scripts/lib
if ((EUID == 0)); then
    [[ $course == /usr/local/libexec/ex200/course ]] || {
        printf 'REFUS copie de cours privilégiée non approuvée\n' >&2
        exit 3
    }
    # shellcheck source=/dev/null
    source "$lib/trusted-root.sh"
    lab_require_trusted_code "$course" || exit 3
fi
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C

[[ $# == 6 || $# == 4 || $# == 8 || ($# == 7 && $7 == --web) ]] || {
    lab_usage "$0 LAB_ID ROLE UUID_DMI SCENARIO [INTERFACE UUID_PROFIL|KNOWN_HOSTS EMPREINTE CLE CLE_TEMOIN]"
    exit 2
}
role=$2
scenario=$4
lab_ops_scenario "$scenario" || exit "$?"
peer=server02
[[ $scenario != autonomous ]] || peer=infra01
case $role in
    server01)
        [[ $# == 6 || $# == 7 ]] || exit 2
        lab_require_target "$1" "$role" "$3" || exit "$?"
        ;;
    server02 | infra01)
        lab_ops_public_target "$1" "$role" "$3" || exit "$?"
        if [[ $role == "$peer" ]]; then [[ $# == 8 ]] || exit 2; else [[ $# == 4 ]] || exit 2; fi
        ;;
    *) exit 2 ;;
esac
account=ex200-ssh-$scenario
case $scenario in guided) uid=45221 ;; autonomous) uid=45222 ;; challenge) uid=45223 ;; esac
sshd_policy() {
    local source policy
    for source in 10.200.10.10 10.200.10.12 fd52:4853:4100:10::10 fd52:4853:4100:10::12; do
        policy=$(sshd -T -C "user=$account,host=$source,addr=$source") || return 1
        grep -Fxq 'pubkeyauthentication yes' <<<"$policy" &&
            grep -Fxq 'passwordauthentication no' <<<"$policy" &&
            grep -Fxq 'kbdinteractiveauthentication no' <<<"$policy" &&
            grep -Fxq 'authenticationmethods publickey' <<<"$policy" &&
            grep -Fxq 'strictmodes yes' <<<"$policy" || return 1
    done
}
ssh_files() {
    local home=/home/$account path
    [[ $(id -u "$account") == "$uid" ]] || return 1
    for path in "$home" "$home/.ssh" "$home/.ssh/authorized_keys"; do
        [[ ! -L $path && -e $path ]] || return 1
    done
    [[ -d $home && -d $home/.ssh && -f $home/.ssh/authorized_keys &&
        $(stat -c '%u:%a' -- "$home") == "$uid:700" &&
        $(stat -c '%u:%a' -- "$home/.ssh") == "$uid:700" &&
        $(stat -c '%u:%a' -- "$home/.ssh/authorized_keys") == "$uid:600" ]]
}
lab_report_start
if [[ $role == server01 ]]; then
    web=()
    if [[ $# == 7 ]]; then
        case $scenario in guided) web=(18181) ;; autonomous) web=(18182) ;; challenge) web=(18183) ;; esac
    fi
    lab_expect P22-A01 'Firewalld actif' firewall-cmd --state
    lab_expect P22-A02 'Zone, sources et règles dans les deux états' python3 "$project/scripts/firewall-policy.py" "$5" "$6" "$peer" "${web[@]}"
    lab_expect P22-A03 'sshd actif' systemctl is-active --quiet sshd.service
    lab_expect P22-A04 'Activation de sshd au boot' test "$(systemctl is-enabled sshd.service)" = enabled
    lab_expect P22-A05 'Syntaxe et configuration pour les sources prévues' sshd -t
    lab_expect P22-A06 'Clé autorisée, modes et compte de service' ssh_files
    lab_expect P22-A07 'Authentification publique effective sans mot de passe' sshd_policy
elif [[ $role == "$peer" ]]; then
    lab_expect P22-A08 'Clé attendue et clé témoin refusée en IPv4' python3 "$project/scripts/ssh-peer.py" auth "$scenario" 4 "$5" "$6" "$7" "$8"
    lab_expect P22-A09 'Clé attendue et clé témoin refusée en IPv6' python3 "$project/scripts/ssh-peer.py" auth "$scenario" 6 "$5" "$6" "$7" "$8"
else
    lab_expect P22-A10 'Source IPv4 routable sans ouverture SSH' python3 "$project/scripts/ssh-peer.py" denied "$role" 4
    lab_expect P22-A11 'Source IPv6 routable sans ouverture SSH' python3 "$project/scripts/ssh-peer.py" denied "$role" 6
fi
lab_report_end
