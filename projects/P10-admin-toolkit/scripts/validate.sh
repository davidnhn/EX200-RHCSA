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
    lab_log REFUS 'Workspace P10 privé requis'
    exit 3
}
fixture=$SCENARIO
[[ $fixture != guided ]] || fixture=input
source_data=$project/fixtures/$fixture
expected_dir=$project/tests/$fixture

probe() (
    local mode=$1 status=$2 expected_output=$3 error_tag=$4 data=${5:-$source_data} stage command
    lab_regular_artifact "$WORK" deliver/audit.sh || return 1
    stage=$(mktemp -d -- /tmp/ex200-p10.XXXXXXXX) || return 1
    trap 'rm -f -- "$stage"/{getent,id,systemctl,df,rpm,provider.py,observations.json,mode,audit.conf,events.log,peer.txt}; rmdir -- "$stage" || exit 1' EXIT
    cp -- "$project/tests/provider.py" "$stage/provider.py" || return 1
    chmod u+x -- "$stage/provider.py" || return 1
    for command in getent id systemctl df rpm; do ln -s -- provider.py "$stage/$command" || return 1; done
    cp -- "$data/observations.json" "$data/inspect/"{audit.conf,events.log,peer.txt} "$stage/" || return 1
    chmod 640 -- "$stage/audit.conf" || return 1
    printf '%s\n' "$mode" >"$stage/mode" || return 1
    if [[ $mode == drift ]]; then printf 'unavailable\n' >"$stage/peer.txt" || return 1; fi
    lab_script_case "$WORK/deliver/audit.sh" "$stage:/usr/bin:/bin" "$status" "$expected_output" "$error_tag" \
        "$data/policy.tsv" "$stage"
)
probe_generated() (
    local stage
    stage=$(mktemp -d -- /tmp/ex200-p10-data.XXXXXXXX) || return 1
    trap 'rm -f -- "$stage"/{observations.json,policy.tsv,ok.tsv,drift.tsv,inspect/audit.conf,inspect/events.log,inspect/peer.txt}; if [[ -d $stage/inspect ]]; then rmdir -- "$stage/inspect" || exit 1; fi; rmdir -- "$stage" || exit 1' EXIT
    python3 "$project/tests/generate-case.py" "$1" "$stage" || return 1
    probe ok 0 "$(<"$stage/ok.tsv")"$'\n' '' "$stage" &&
        probe drift 1 "$(<"$stage/drift.tsv")"$'\n' '' "$stage"
)
lab_report_start
lab_expect P10-A01 'Rapport conforme avec sorties de commandes structurées' probe ok 0 "$(<"$expected_dir/expected.tsv")"$'\n' ''
lab_expect P10-A02 'Dérive distinguée avec code 1' probe drift 1 "$(<"$expected_dir/drift.tsv")"$'\n' ''
lab_expect P10-A03 'Commande en échec, diagnostic et code 2' probe error 2 '' ENV
lab_expect P10-A04 'Format inattendu détecté, diagnostic et code 2' probe format 2 '' ENV
lab_expect P10-A05 'Inventaire et seuil variables dans le cas généré' probe_generated "${3:-60211}"
lab_not_tested P10-M01 'Recette du rapport sur RHEL 10 et service distant réel'
lab_report_end
