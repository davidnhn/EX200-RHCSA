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

id_free() {
    local status=0
    getent "$1" "$2" >/dev/null || status=$?
    [[ $status == 2 ]]
}

lab_report_start
for gid in "$team_gid" "$ledger_gid"; do
    lab_expect P04-P01 "GID $gid disponible" id_free group "$gid"
done
for uid in "$operator_uid" "$service_uid" "$outsider_uid" "$reviewer_uid"; do
    lab_expect P04-P02 "UID $uid disponible" id_free passwd "$uid"
done
for user in "$operator" "$service" "$reviewer" "$outsider" rhcsa-temp; do
    lab_expect P04-P03 "Compte $user disponible" id_free passwd "$user"
done
for group in "$team" "$ledger" rhcsa-temp rhcsa-stage; do
    lab_expect P04-P04 "Groupe $group disponible" id_free group "$group"
done
lab_expect P04-P05 'Unité de contrôle disponible' systemctl is-active --quiet "$unit"
lab_report_end
