#!/usr/bin/env bash
# Recette sur VM RHEL 10 seulement, dans des installroots jetables.
set -euo pipefail

here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
lib=$here/../../scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
[[ $# == 4 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI BUNDLE EMPREINTE"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
exec python3 "$here/../rehearse-rpm.py" "$@"
