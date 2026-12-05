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

lab_report_start
for user in rhcsa-analyst rhcsa-review rhcsa-outsider; do
    lab_expect "Compte P04 disponible : $user" id -- "$user"
done
lab_expect 'Répertoire de livraison absent' test ! -e /srv/rhcsa-collab
lab_expect 'Profil de livraison absent' test ! -e /etc/profile.d/rhcsa-collab.sh
lab_report_end
