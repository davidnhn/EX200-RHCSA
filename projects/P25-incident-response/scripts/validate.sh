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

[[ $# == 4 || $# == 7 || $# == 10 || $# == 11 ]] || {
    lab_usage "$0 LAB_ID ROLE UUID_DMI SCENARIO [INTERFACE MAC UUID_PROFIL [INVENTAIRE TOKEN_TIMER EPOCH [TOKEN_JOURNAL]]]"
    exit 2
}
role=$2
case $role in server01 | server02) ;; *) exit 2 ;; esac
lab_require_target "$1" "$role" "$3" || exit "$?"
lab_ops_scenario "$4" || exit "$?"
scenario=$4
case $scenario in guided) pkg=ex200-alpha-agent ;; autonomous) pkg=ex200-bravo-agent ;; challenge) pkg=ex200-charlie-agent ;; esac
run_project() {
    local relative=$1
    shift
    bash "$course/projects/$relative/scripts/validate.sh" "$@"
}
metadata() {
    local payload
    payload=$(curl --noproxy '*' --fail --silent --show-error --max-time 4 --max-filesize 131072 \
        http://10.200.10.10/lab/rpm/base/repodata/repomd.xml) || return 1
    [[ $payload == *'<repomd '* ]]
}
journal_event() {
    local token=$1 journal start
    lab_ops_token "$token" || return 1
    journal="ex200-p13-challenge-$token.service"
    start=${EX200_PREVIOUS_BOOT:-$(</proc/sys/kernel/random/boot_id)}
    timeout 10s journalctl -b "$start" --no-pager -n 10 -o json "_SYSTEMD_UNIT=$journal" "MESSAGE=EX200 P13 challenge $token" PRIORITY=3 |
        python3 "$course/projects/P13-system-logging/scripts/journal-match.py" "$start" "$journal" "EX200 P13 challenge $token" 3
}
lab_report_start
if [[ $role == server02 && $# == 4 ]]; then
    if [[ $scenario == guided ]]; then
        lab_expect_child P25-A01 'Réponse du service pédagogique depuis le pair' run_project P12-systemd-services "$1" "$role" "$3" guided
    else
        lab_expect_child P25-A02 'Contenu Apache, relais et refus depuis le pair' run_project P24-selinux-web-server "$1" "$role" "$3" "$scenario"
        lab_not_tested P25-M02 'Rejouer les deux rôles de P22 pour les clés et le filtrage'
    fi
elif [[ $role == server01 && $# -ge 7 ]]; then
    lab_expect_child P25-A03 'Réseau prévu, NSS et DNS direct' run_project P21-network-configuration "${@:1:7}"
    lab_expect P25-A04 'Dépôt interne joignable et métadonnée accessible' metadata
    lab_expect P25-A05 'Paquet de lab installé' rpm -q "$pkg"
    if [[ $scenario == guided ]]; then
        lab_expect_child P25-A06 'Unité guidée rétablie et activée' run_project P12-systemd-services "$1" "$role" "$3" guided
    else
        lab_expect_child P25-A07 'Règles de filtrage et accès SSH local cohérents' run_project P22-ssh-firewall "$1" "$role" "$3" "$scenario" "$5" "$7" --web
        lab_expect_child P25-A08 'Apache confiné et configuration persistante' run_project P24-selinux-web-server "$1" "$role" "$3" "$scenario"
        if [[ $scenario == challenge ]]; then
            lab_expect_child P25-A09 'Export NFS monté par la configuration prévue' run_project P20-nfs-autofs "$1" "$3" challenge persistent
            if [[ $# -ge 10 ]]; then
                lab_expect_child P25-A10 'Stockage et données témoins conformes' run_project P19-mounts-swap "$1" "$3" challenge "$8"
                scheduler=()
                [[ -z ${EX200_PREVIOUS_BOOT:-} ]] || scheduler=(after-reboot)
                lab_expect_child P25-A11 'Tâches de la séance et état du timer' run_project P15-scheduled-maintenance "$1" "$3" challenge "$9" "${10}" "${scheduler[@]}"
            else
                lab_not_tested P25-M03 'Inventaire de stockage et fenêtre de planification non fournis'
            fi
            if [[ $# == 11 ]]; then
                lab_expect P25-A12 'Journal correspondant au marqueur de séance' journal_event "${11}"
            else
                lab_not_tested P25-A12 'Marqueur du journal absent'
            fi
        fi
    fi
    lab_not_tested P25-M01 'Journal antérieur, provenance des paquets et gestes de rétablissement à attester'
else
    exit 2
fi
lab_report_end
