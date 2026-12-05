#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/workspace.sh"

[[ $# == 1 ]] || {
    lab_usage "$0 NOM_WORKSPACE"
    exit 2
}
lab_open_workspace "$project" "$1" || {
    lab_log REFUS 'Workspace P01 privé et identifié requis'
    exit 3
}
expected=$project/tests
source_dir=$project/fixtures/input/incoming
case $SCENARIO in
    guided)
        document='sprint final.txt'
        configuration='rules [draft].conf'
        legacy='-legacy.txt'
        notes_mode=640
        ;;
    autonomous)
        document='recette 07.txt'
        configuration='routing [green].conf'
        legacy='-retired.txt'
        notes_mode=600
        ;;
    challenge)
        document='patch & plans.txt'
        configuration='release [2].conf'
        legacy='-v1 old.txt'
        notes_mode=644
        ;;
esac
if [[ $SCENARIO != guided ]]; then
    source_dir=$project/fixtures/$SCENARIO/incoming
    expected=$expected/$SCENARIO
fi

valid_links() {
    local target
    lab_regular_artifact "$WORK" "archive/$document" &&
        lab_regular_artifact "$WORK" deliver/copy.txt &&
        lab_plain_path "$WORK" deliver && [[ -L $WORK/deliver/latest ]] || return 1
    target=$(readlink -- "$WORK/deliver/latest") || return 1
    [[ $target == "../archive/$document" && $WORK/archive/$document -ef $WORK/deliver/copy.txt ]]
}

documented() {
    local path=$WORK/deliver/documentation.txt reference canonical
    lab_regular_artifact "$WORK" deliver/documentation.txt || return 1
    grep -Eq '^man: .+[^[:space:]]$' "$path" &&
        grep -Eq '^info: .+[^[:space:]]$' "$path" &&
        grep -Eq '^apropos: .+[^[:space:]]$' "$path" || return 1
    reference=$(sed -n 's/^doc: //p' "$path") || return 1
    [[ $reference == /usr/share/doc/* && $reference != *$'\n'* ]] || return 1
    canonical=$(realpath -e -- "$reference") || return 1
    [[ $canonical == /usr/share/doc/* && -f $canonical && -r $canonical ]]
}

legacy_absent() {
    lab_plain_path "$WORK" incoming && [[ ! -e $WORK/incoming/$legacy && ! -L $WORK/incoming/$legacy ]]
}

lab_report_start
lab_expect P01-A01 'Inventaire trié des entrées .txt' lab_compare_artifact "$WORK" deliver/inventory.txt "$expected/inventory.txt"
lab_expect P01-A02 'Archive et fichiers intacts' lab_compare_artifact "$WORK" "archive/$document" "$source_dir/$document"
lab_expect P01-A03 'Configuration intacte' lab_compare_artifact "$WORK" "archive/$configuration" "$source_dir/$configuration"
lab_expect P01-A04 'Ancien fichier déplacé hors des entrées' legacy_absent
lab_expect P01-A05 'Ancien fichier conservé' lab_compare_artifact "$WORK" "archive/$legacy" "$source_dir/$legacy"
lab_expect P01-A06 'Notes éditées' lab_compare_artifact "$WORK" deliver/notes.txt "$expected/notes.txt"
lab_expect P01-A07 'Lien physique et lien symbolique relatif' valid_links
if lab_regular_artifact "$WORK" deliver/notes.txt; then
    lab_expect P01-A08 'Mode du fichier de notes' test "$(stat -c %a -- "$WORK/deliver/notes.txt")" = "$notes_mode"
else
    lab_expect P01-A08 'Mode du fichier de notes' false
fi
lab_expect P01-A09 'Document local existant, lisible et confiné dans /usr/share/doc' documented
lab_report_end
