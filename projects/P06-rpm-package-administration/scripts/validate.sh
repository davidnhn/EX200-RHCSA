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
# shellcheck source=/dev/null
source "$lib/rpm-assertions.sh"

[[ $# == 3 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI guided|autonomous|challenge"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
case "$3" in
    guided)
        variant=alpha
        version=1.0
        ;;
    autonomous)
        variant=bravo
        version=2.0
        ;;
    challenge)
        variant=charlie
        version=2.0
        ;;
    *) exit 2 ;;
esac
prefix=ex200-$variant
agent=$prefix-agent
common=$prefix-common
asset=/usr/share/ex200/$agent
configuration=/etc/ex200/$agent.conf

version_matches() {
    local record
    record=$(rpm -q --queryformat '%{NAME}|%{EPOCHNUM}|%{VERSION}|%{RELEASE}|%{ARCH}\n' "$1") || return 1
    lab_rpm_record_matches "$record" "$1" "$version"
}
obsolete_absent() {
    local database
    database=$(rpm -qa --queryformat '%{NAME}\n') || return 1
    lab_rpm_absent "$database" "$prefix-obsolete"
}
requires_common() {
    local requirements
    requirements=$(rpm -qR "$agent") || return 1
    lab_rpm_requirement_matches "$requirements" "$common" "$version"
}
file_matches() {
    [[ $(rpm -qf --queryformat '%{NAME}\n' -- "$asset/status") == "$agent" &&
    -f $asset/status && ! -L $asset/status && $(<"$asset/status") == "$agent $version" ]]
}
metadata_matches() {
    local configs docs
    configs=$(rpm -qc "$agent") && docs=$(rpm -qd "$agent") || return 1
    [[ $configs == "$configuration" && $docs == "$asset/README" ]]
}
verify_payload() (
    local output
    output=$(mktemp -- /tmp/ex200-rpm.XXXXXXXX) || return 1
    trap 'unlink -- "$output" || exit 1' EXIT
    rpm -V "$agent" "$common" >"$output" && lab_rpm_integrity_matches "$output"
)

lab_report_start
lab_expect P06-A01 "NEVRA de l'agent" version_matches "$agent"
lab_expect P06-A02 'NEVRA et dépendance du composant commun' version_matches "$common"
lab_expect P06-A03 'Ancien composant retiré de la base RPM' obsolete_absent
lab_expect P06-A04 'Propriétaire et contenu du témoin' file_matches
lab_expect P06-A05 'Entrées configuration et documentation du paquet' metadata_matches
lab_expect P06-A06 "Contrôle d'intégrité RPM" verify_payload
lab_expect P06-A07 "Dépendance exacte déclarée par l'agent" requires_common
lab_report_end
