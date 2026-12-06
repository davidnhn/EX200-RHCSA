#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
lib=$course/infrastructure/scripts/lib
if ((EUID == 0)); then
    [[ $course == /usr/local/libexec/ex200/course ]] || exit 3
    # shellcheck source=/dev/null
    source "$lib/trusted-root.sh"
    lab_require_trusted_code "$course" || exit 3
fi
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C
# shellcheck source=/dev/null
source "$lib/storage.sh"
[[ $# == 4 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI SCENARIO INVENTAIRE"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" || exit "$?"
scenario=$3
inventory=$4
phase=${5:-mounted}
if ! observed=$(lab_storage_read "$inventory" "$1" "$2"); then
    printf 'FAIL P18-A01 Inventaire ou état non conforme\n'
    exit 3
fi
valid_snapshot() {
    [[ -n $observed ]]
}
outcome() {
    python3 "$lib/storage_outcomes.py" p18 "$scenario" "$1" "$inventory" --phase "$phase" <<<"$observed"
}
lab_report_start
lab_expect P18-A01 'Identité et état bloc approuvés' valid_snapshot
lab_expect P18-A02 'Deux PV inventoriés, VG et deux LV linéaires attendus' outcome topology
lab_expect P18-A03 'Tailles bloc des LV vérifiées en octets' outcome sizes
lab_expect P18-A04 'Systèmes de fichiers réellement agrandis' outcome filesystems
lab_expect P18-A05 'Témoins conservés par SHA-256' outcome witness
lab_report_end
