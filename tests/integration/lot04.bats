#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
    export RHCSA_WORKSPACE_PARENT=$BATS_TEST_TMPDIR
}

@test "T-P11-IDENTITY : le PID, le départ, les arguments et le propriétaire correspondent" {
    python3 "$BATS_TEST_DIRNAME/lot04_cases.py" process
}

@test "T-P12-HTTP : réponse HTTP réelle sur localhost, 503 sans préparation et 404 hors route" {
    python3 "$BATS_TEST_DIRNAME/lot04_cases.py" http
}

@test "T-P13-JOURNAL : un autre boot, une autre unité, priorité ou entrée est refusé" {
    python3 "$BATS_TEST_DIRNAME/lot04_cases.py" journal
}

@test "T-P14-CMDLINE : paramètre effectif exact et unique" {
    # shellcheck source=/dev/null
    source "$repo/projects/P14-boot-recovery/scripts/observations.sh"
    run p14_has_parameter 'root=fixture ro loglevel=5 quiet' loglevel=5
    [ "$status" -eq 0 ]
    run p14_has_parameter 'root=fixture ro loglevel=4 quiet' loglevel=5
    [ "$status" -eq 1 ]
    run p14_has_parameter 'loglevel=5 quiet loglevel=6' loglevel=5
    [ "$status" -eq 1 ]
    run p14_has_parameter 'my-loglevel=5 quiet' loglevel=5
    [ "$status" -eq 1 ]
}

@test "T-P15-WINDOW : les traces du mauvais boot et hors fenêtre sont rejetées" {
    python3 "$BATS_TEST_DIRNAME/lot04_cases.py" windows
}

@test "T-P16-SOURCES : sélection, adresse, état et correction admissibles" {
    python3 "$BATS_TEST_DIRNAME/lot04_cases.py" chrony
}

@test "T-LOT04-GUARDS : les points d'entrée réels refusent une cible non inscrite" {
    for project in "$repo"/projects/P1[1-6]-*; do
        scenario=(unit-test-invalid 00000000-0000-0000-0000-000000000000 guided)
        case $project in
            *P12-*) scenario=(unit-test-invalid server01 00000000-0000-0000-0000-000000000000 guided) ;;
            *P13-*) scenario+=(0123456789abcdef) ;;
            *P15-*) scenario+=(0123456789abcdef 1600012345) ;;
        esac
        run bash "$project/scripts/validate.sh" "${scenario[@]}"
        [ "$status" -eq 3 ]
        run bash "$project/scripts/validate-after-reboot.sh" fabricated unrelated "${scenario[@]}"
        [ "$status" -eq 3 ]
    done
}

@test "T-LOT04-SEEDS : les énoncés statiques ne suffisent pas à réussir P09 et P10" {
    p09=$repo/projects/P09-bash-scripting
    p10=$repo/projects/P10-admin-toolkit
    work=$(bash "$p09/scripts/setup.sh" p09-seed guided)
    mkdir "$work/deliver"
    cp "$p09/solutions/inventory.sh" "$work/deliver/inventory.sh"
    run bash "$p09/scripts/validate.sh" p09-seed --seed 114355
    [ "$status" -eq 0 ]
    [[ $output == *'PASS P09-A09'*'PASS P09-A10'* ]]
    mv "$work/deliver/inventory.sh" "$work/deliver/original.sh"
    cat >"$work/deliver/inventory.sh" <<'STUB'
if [[ ${2-} == */stock || ${2-} == */invalid ]]; then exit 0; fi
exec bash "$(dirname -- "$0")/original.sh" "$@"
STUB
    run bash "$p09/scripts/validate.sh" p09-seed --seed 114355
    [ "$status" -eq 1 ]
    [[ $output == *'PASS P09-A01'*'FAIL P09-A09'* ]]

    work=$(bash "$p10/scripts/setup.sh" p10-seed challenge)
    mkdir "$work/deliver"
    cp "$p10/solutions/audit.sh" "$work/deliver/audit.sh"
    run bash "$p10/scripts/validate.sh" p10-seed --seed 57231
    [ "$status" -eq 4 ]
    [[ $output == *'PASS P10-A05'*'NOT_TESTED P10-M01'* ]]
    mv "$work/deliver/audit.sh" "$work/deliver/original.sh"
    cat >"$work/deliver/audit.sh" <<'STUB'
if [[ ${1-} == /tmp/ex200-p10-data.*/* ]]; then exit 0; fi
exec bash "$(dirname -- "$0")/original.sh" "$@"
STUB
    run bash "$p10/scripts/validate.sh" p10-seed --seed 57231
    [ "$status" -eq 1 ]
    [[ $output == *'PASS P10-A01'*'FAIL P10-A05'* ]]
}
