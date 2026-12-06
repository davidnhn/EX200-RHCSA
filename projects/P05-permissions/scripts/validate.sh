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
# shellcheck source=/dev/null
source "$project/scripts/probes.sh"
# Éviter les parents redirigés et borner les sondes au dossier prévu.
[[ $(realpath -e -- /srv) == /srv && $(realpath -e -- "$top") == "$top" ]] || exit 3

identities() {
    [[ $(id -u rhcsa-analyst) == 45210 &&
    $(id -u rhcsa-review) == 45213 && $(id -u rhcsa-outsider) == 45212 ]]
}

handover_matches() {
    local file=$team/$handover
    [[ $(realpath -e -- "$file") == "$file" && -f $file && -s $file ]] &&
        p05_mode_is "$file" 660:rhcsa-analyst:rhcsa-ops
}

handover_access() {
    identities && handover_matches &&
        runuser -u rhcsa-analyst -- head -c 1 -- "$team/$handover" >/dev/null &&
        runuser -u rhcsa-review -- head -c 1 -- "$team/$handover" >/dev/null &&
        runuser -u rhcsa-review -- test -w "$team/$handover" &&
        ! runuser -u rhcsa-outsider -- test -r "$team/$handover"
}

create_as_members() {
    identities && p05_mode_is "$team" 2770:root:rhcsa-ops &&
        p05_probe_creation "$team" rhcsa-analyst rhcsa-review rhcsa-outsider "$file_mode" "$dir_mode" &&
        p05_probe_creation "$team" rhcsa-review rhcsa-analyst rhcsa-outsider "$file_mode" "$dir_mode"
}

sticky_as_members() {
    # Le défaut isolé du sticky bit doit atteindre la sonde comportementale.
    identities && { p05_mode_is "$drop" 3770:root:rhcsa-ops || p05_mode_is "$drop" 2770:root:rhcsa-ops; } &&
        p05_probe_sticky "$drop" rhcsa-analyst rhcsa-review
}

lab_report_start
lab_expect P05-A01 'Parent accessible avec propriétaire et mode attendus' p05_mode_is "$top" 755:root:root
lab_expect P05-A02 'Équipe : SGID et groupe attendu' p05_mode_is "$team" 2770:root:rhcsa-ops
lab_expect P05-A03 'Dépôt : SGID et sticky bit' p05_mode_is "$drop" 3770:root:rhcsa-ops
lab_expect P05-A04 'Passation intacte, non vide et mode 0660' handover_matches
lab_expect P05-A05 'Lecture par les membres et refus extérieur' handover_access
lab_expect P05-A06 'Modes réellement créés, héritage, I/O des membres et refus extérieurs' create_as_members
lab_expect P05-A07 'Suppression propre permise, suppression par le tiers refusée' sticky_as_members
lab_report_end
