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
# shellcheck source=projects/P05-permissions/scripts/scenario.sh
source "$project/scripts/scenario.sh"

[[ $# == 2 || $# == 3 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI [autonomous|challenge]"
    exit 2
}
p05_profile "${3:-autonomous}" || exit 2
lab_require_target "$1" server01 "$2" || exit "$?"

lab_report_start
for user in rhcsa-analyst rhcsa-review rhcsa-outsider; do
    lab_expect P05-P01 "Compte P04 disponible : $user" id -- "$user"
done
lab_expect P05-P02 'Répertoire de livraison absent' test ! -e "$top"
lab_expect P05-P03 'Profil de livraison absent' test ! -e /etc/profile.d/rhcsa-collab.sh
lab_report_end
