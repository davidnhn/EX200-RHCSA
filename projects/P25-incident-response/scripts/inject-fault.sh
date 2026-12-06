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

[[ $# == 3 && ($3 == --dry-run || $3 == --apply) ]] ||
    {
        lab_usage "$0 LAB_ID UUID_DMI --dry-run|--apply"
        exit 2
    }
lab_require_target "$1" server01 "$2" || exit "$?"
# Le seul geste automatisé concerne le service pédagogique du guidé.
unit=ex200-p12-http@guided.service
if [[ $3 == --dry-run ]]; then
    printf 'Prévu : arrêt runtime de %s sur server01\n' "$unit"
    exit 0
fi
systemctl is-active --quiet "$unit" && [[ $(systemctl is-enabled "$unit") == enabled ]] || exit 3
systemctl stop "$unit"
[[ $(systemctl show -p ActiveState --value "$unit") == inactive ]]
