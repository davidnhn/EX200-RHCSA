#!/usr/bin/env bash
set -euo pipefail

lib=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/lib" && pwd -P)
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
[[ $# == 3 ]] || {
    lab_usage "$0 LAB_ID ROLE UUID_DMI"
    exit 2
}
# lab_require_target compare l'UUID fourni au DMI effectivement lu comme root.
lab_require_target "$@" || exit "$?"
boot=$(cat /proc/sys/kernel/random/boot_id)
printf '%s\t%s\t%s\t%s\n' "$1" "$2" "${3,,}" "$boot"
