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

# Prévol uniquement. Les comptes et droits constituent le travail évalué.
[[ $# == 2 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"

id_free() {
    local status=0
    getent "$1" "$2" >/dev/null || status=$?
    [[ $status == 2 ]]
}

lab_report_start
for gid in 45200 45201; do
    lab_expect "GID $gid disponible" id_free group "$gid"
done
for uid in 45210 45211 45212 45213; do
    lab_expect "UID $uid disponible" id_free passwd "$uid"
done
for user in rhcsa-analyst rhcsa-batch rhcsa-review rhcsa-temp rhcsa-outsider; do
    lab_expect "Compte $user disponible" id_free passwd "$user"
done
for group in rhcsa-ops rhcsa-audit rhcsa-temp rhcsa-stage; do
    lab_expect "Groupe $group disponible" id_free group "$group"
done
lab_expect 'sshd disponible pour la délégation' systemctl is-active --quiet sshd.service
lab_report_end
