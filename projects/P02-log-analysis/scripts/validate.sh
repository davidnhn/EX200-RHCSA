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
    lab_log REFUS 'Workspace P02 privé et identifié requis'
    exit 3
}
expected=$project/tests
[[ $SCENARIO == guided ]] || expected=$expected/$SCENARIO

diagnostic() {
    local missing
    missing=$(<"$expected/errors.txt")
    lab_regular_artifact "$WORK" deliver/raw-stderr.txt &&
        grep -Fq -- "logs/$missing" "$WORK/deliver/raw-stderr.txt" &&
        lab_regular_artifact "$WORK" deliver/exit-code.txt &&
        [[ $(<"$WORK/deliver/exit-code.txt") == 2 ]]
}

lab_report_start
lab_expect P02-A01 'Lignes du journal' lab_compare_artifact "$WORK" deliver/alerts.tsv "$expected/alerts.tsv"
lab_expect P02-A02 'Diagnostic normalisé' lab_compare_artifact "$WORK" deliver/errors.txt "$expected/errors.txt"
lab_expect P02-A03 'Agrégat par service' lab_compare_artifact "$WORK" deliver/summary.tsv "$expected/summary.tsv"
lab_expect P02-A04 'Comptes SSH refusés' lab_compare_artifact "$WORK" deliver/ssh-denied.txt "$expected/ssh-denied.txt"
lab_expect P02-A05 'stderr et code 2 conservés' diagnostic
lab_report_end
