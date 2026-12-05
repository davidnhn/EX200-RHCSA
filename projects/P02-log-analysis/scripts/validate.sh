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

lab_report_start
for report in alerts.tsv errors.txt summary.tsv ssh-denied.txt; do
    lab_expect "Contenu et ordre de $report" cmp -s -- "$work/deliver/$report" "$project/tests/$report"
done
lab_report_end
