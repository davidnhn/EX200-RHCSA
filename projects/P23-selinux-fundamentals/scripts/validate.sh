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

[[ $# == 3 || ($# == 6 && $4 == --denied && $6 =~ ^[0-9]{10}$) ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO [--denied BOOT_ID EPOCH_DEBUT]"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" || exit "$?"
# shellcheck source=/dev/null
source "$lib/selinux-observation.sh"
scenario=$3
label=/var/www/html/ex200-p23-$scenario/probe.txt
[[ $scenario != challenge ]] || label=/srv/ex200-p23-challenge/probe.txt
url=/ex200-p23-$scenario/probe.txt
readable() {
    runuser -u apache -- test -r "$label"
}
known_wrong_type() {
    [[ -f $label && ! -L $label ]] &&
        lab_selinux_type user_home_t stat -c '%C' -- "$label" && readable
}
avc_matches() {
    local records
    records=$(timeout 8s ausearch --start boot -m AVC --raw) || return 4
    /usr/bin/python3 -Es "$project/scripts/avc-match.py" "$1" "$2" "$label" <<<"$records"
}
lab_report_start
lab_expect P23-A01 'SELinux enforcing actuellement' lab_ops_enforcing
lab_expect P23-A02 'Enforcing déclaré pour le boot' lab_selinux_boot
lab_expect P23-A03 'Domaine du vrai processus Apache' lab_httpd_domain
if [[ $# == 6 ]]; then
    lab_expect P23-A04 'Témoin étiqueté user_home_t, lisible par ses droits Unix' known_wrong_type
    lab_expect P23-A05 'Accès refusé par le véritable HTTP en enforcing' python3 "$lib/network-observation.py" http local 4 80 "$url" 403
    lab_expect_child P23-A08 "AVC du boot, de la fenêtre et de l'inode du témoin" avc_matches "$5" "$6"
else
    lab_expect P23-A06 'Type de contenu réel conforme à la politique de chemin' lab_httpd_content "$label"
    lab_expect P23-A07 'Contenu réel lisible après correction' python3 "$lib/network-observation.py" http local 4 80 "$url" 200 "EX200 P23 $scenario"
fi
lab_report_end
