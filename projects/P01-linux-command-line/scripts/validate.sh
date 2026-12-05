#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"

[[ $# == 1 ]] || {
    lab_usage "$0 DOSSIER"
    exit 2
}
work=$(lab_workspace "$1") || exit "$?"

valid_links() {
    local original copy target
    [[ -f $work/archive/sprint\ final.txt && -f $work/deliver/copy.txt &&
        ! -L $work/deliver/copy.txt && -L $work/deliver/latest ]] || return 1
    original=$(stat -c '%d:%i' -- "$work/archive/sprint final.txt") || return 1
    copy=$(stat -c '%d:%i' -- "$work/deliver/copy.txt") || return 1
    target=$(readlink -- "$work/deliver/latest") || return 1
    [[ $original == "$copy" && $target == '../archive/sprint final.txt' ]] &&
        cmp -s -- "$work/deliver/latest" "$project/fixtures/input/incoming/sprint final.txt"
}

documented() {
    local path=$work/deliver/documentation.txt
    [[ -s $path ]] &&
        grep -Eq '^man: .+[^[:space:]]$' "$path" &&
        grep -Eq '^info: .+[^[:space:]]$' "$path" &&
        grep -Eq '^apropos: .+[^[:space:]]$' "$path" &&
        grep -Eq '^doc: /usr/share/doc/[^[:space:]]+' "$path"
}

lab_report_start
lab_expect 'Inventaire trié des entrées .txt' cmp -s "$work/deliver/inventory.txt" "$project/tests/inventory.txt"
lab_expect 'Copie intacte du document principal' cmp -s "$work/archive/sprint final.txt" "$project/fixtures/input/incoming/sprint final.txt"
lab_expect 'Copie intacte de la configuration' cmp -s "$work/archive/rules [draft].conf" "$project/fixtures/input/incoming/rules [draft].conf"
lab_expect 'Ancien fichier déplacé hors des entrées' test ! -e "$work/incoming/-legacy.txt"
lab_expect 'Ancien fichier conservé' cmp -s "$work/archive/-legacy.txt" "$project/fixtures/input/incoming/-legacy.txt"
lab_expect 'Notes éditées' cmp -s "$work/deliver/notes.txt" "$project/tests/notes.txt"
lab_expect 'Lien physique et lien symbolique relatif' valid_links
lab_expect 'Fichier de notes en mode 640' test "$(stat -c %a -- "$work/deliver/notes.txt" 2>/dev/null || true)" = 640
lab_expect 'Documentation locale référencée' documented
lab_report_end
