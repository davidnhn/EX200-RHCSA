#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(/usr/bin/dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
[[ $EUID == 0 && $course == /usr/local/libexec/ex200/course ]] || {
    printf 'GUARD_REFUSED copie root de confiance requise\n' >&2
    exit 3
}
# shellcheck source=/dev/null
source "$course/infrastructure/scripts/lib/trusted-root.sh"
lab_require_trusted_code "$course" || exit 3
exec /usr/bin/python3 -Es "$course/mock-exams/lib/engine.py" EX07 peer-ready "$@"
