#!/usr/bin/env bash
set -euo pipefail
((EUID != 0)) || exit 3

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/workspace.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/script-testing.sh"
[[ $# == 1 || ($# == 3 && $2 == --seed && $3 =~ ^[0-9]{1,9}$) ]] || {
    lab_usage "$0 NOM_WORKSPACE [--seed GRAINE]"
    exit 2
}
lab_open_workspace "$project" "$1" || {
    lab_log REFUS 'Workspace P09 privé et identifié requis'
    exit 3
}
script=deliver/inventory.sh
case $SCENARIO in
    guided)
        threshold=4
        label='gaine A'
        expected=$'OK\tgaine A\t4\nOK\trelais\t11\nLOW\tspare\t0\n'
        filtered=$'OK\tgaine A\t4\n'
        ;;
    autonomous)
        threshold=5
        label='prise B'
        expected=$'OK\tplaque A\t5\nOK\tisolant\t9\nLOW\tprise B\t2\nOK\tisolant\t8\n'
        filtered=$'LOW\tprise B\t2\n'
        ;;
    challenge)
        script=deliver/queue.sh
        threshold=6
        label='rack C'
        expected=$'OVER\tcircuit bis\t10\nOK\track C\t6\nOVER\tbobine\t12\nOK\track C\t5\n'
        filtered=$'OK\track C\t6\nOK\track C\t5\n'
        ;;
esac
[[ -d $WORK ]] || exit 3

probe() {
    lab_regular_artifact "$WORK" "$script" || return 1
    lab_script_case "$WORK/$script" /usr/bin:/bin "$@"
}
probe_generated() (
    local stage generated_threshold generated_label
    stage=$(mktemp -d -- /tmp/ex200-p09.XXXXXXXX) || return 1
    trap 'rm -f -- "$stage"/{stock,expected,filtered,invalid,threshold,label}; rmdir -- "$stage" || exit 1' EXIT
    python3 "$project/scripts/generate-case.py" "$1" "$SCENARIO" "$stage" || return 1
    generated_threshold=$(<"$stage/threshold")
    generated_label=$(<"$stage/label")
    probe 0 "$(<"$stage/expected")"$'\n' '' "$generated_threshold" "$stage/stock" &&
        probe 0 "$(<"$stage/filtered")"$'\n' '' "$generated_threshold" "$stage/stock" "$generated_label" "$generated_label" 'hors liste' &&
        probe 65 '' DATA "$generated_threshold" "$stage/invalid" "$generated_label"
)
for file in stock.tsv invalid.tsv empty.tsv; do
    lab_regular_artifact "$WORK" "$file" || {
        lab_log REFUS 'Fixture absente ou redirigée'
        exit 3
    }
done
lab_report_start
lab_expect P09-A01 'Seuil, ordre des lignes, répétitions et dernière ligne' probe 0 "$expected" '' "$threshold" "$WORK/stock.tsv"
lab_expect P09-A02 'Filtrage par arguments distincts et cités' probe 0 "$filtered" '' "$threshold" "$WORK/stock.tsv" "$label" 'nom non présent'
lab_expect P09-A03 'Fichier vide ou absence de correspondance' probe 0 '' '' "$threshold" "$WORK/empty.tsv"
lab_expect P09-A04 'Argument absent et code usage' probe 64 '' USAGE
lab_expect P09-A05 'Argument numérique invalide' probe 64 '' USAGE '7z' "$WORK/stock.tsv"
lab_expect P09-A06 'Fichier absent et code entrée' probe 66 '' INPUT "$threshold" "$WORK/absent.tsv"
lab_expect P09-A07 'Donnée invalide et sortie atomique' probe 65 '' DATA "$threshold" "$WORK/invalid.tsv"
lab_expect P09-A08 'Aucun label correspondant' probe 0 '' '' "$threshold" "$WORK/stock.tsv" 'nom non présent'
seed=${3:-37261}
lab_expect P09-A09 'Jeu généré, ordre, doublons, limites et code de données' probe_generated "$seed"
lab_expect P09-A10 'Autre seuil et filtre avec données indépendantes' probe_generated "$((10#$seed + 44682))"
lab_report_end
