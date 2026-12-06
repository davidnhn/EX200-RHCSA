#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
}

@test "T-EXAM-GRADE : barème partiel, absence de preuve, nouveau boot et isolement des erreurs" {
    python3 "$BATS_TEST_DIRNAME/lot07_cases.py" grading
}

@test "T-EXAM-PROBES : état effectif, contre-tests, script variable et données préservées" {
    python3 "$BATS_TEST_DIRNAME/lot07_cases.py" probes
}

@test "T-EXAM-PEERS : contrôle des clés et refus d'une ouverture IPv6 involontaire" {
    python3 "$BATS_TEST_DIRNAME/lot07_cases.py" peers
}

@test "T-EXAM-GUARDS : deux profils incompatibles et aucune exécution privilégiée hors VM" {
    python3 "$BATS_TEST_DIRNAME/lot07_cases.py" guards
    run bash "$repo/mock-exams/exam-03/scripts/setup.sh" /etc/ex200/attempt.json --apply
    [ "$status" -eq 3 ]
    run bash "$repo/mock-exams/exam-04/scripts/grade.sh" /etc/ex200/attempt.json
    [ "$status" -eq 3 ]
    run bash "$repo/projects/P25-incident-response/scripts/check-initial.sh" exam-fixture01 08000000-0000-4000-8000-000000000001 guided
    [ "$status" -eq 3 ]
    run python3 "$repo/mock-exams/lib/peer_auth.py"
    [ "$status" -eq 2 ]
}

@test "T-P22-ENTRY : le point d'entrée livre les quatre arguments exacts aux sondes IPv4 et IPv6" {
    cat >"$BATS_TEST_TMPDIR/startup" <<'BASH'
source() {
    builtin source "$@" || return
    if [[ $1 == */operations.sh ]]; then
        lab_ops_public_target() {
            [[ $# == 3 && $1 == training-fixture && $2 == server02 && $3 == 08000000-0000-4000-8000-000000000001 ]]
        }
    fi
}
BASH
    cat >"$BATS_TEST_TMPDIR/python3" <<'BASH'
#!/usr/bin/env bash
[[ $# == 8 && $1 == */ssh-peer.py && $2 == auth && $3 == guided ]] || exit 1
[[ $5 == "/fixture/known hosts" && $6 == "SHA256:fixture-pin" && $7 == "/fixture/approved" && $8 == "/fixture/control" ]] || exit 1
printf '%s\n' "$4" >>"$RECORD"
BASH
    chmod u+x "$BATS_TEST_TMPDIR/python3"
    args=(training-fixture server02 08000000-0000-4000-8000-000000000001 guided '/fixture/known hosts' SHA256:fixture-pin /fixture/approved /fixture/control)
    validator=$repo/projects/P22-ssh-firewall/scripts/validate.sh
    run env BASH_ENV="$BATS_TEST_TMPDIR/startup" RECORD="$BATS_TEST_TMPDIR/log" PATH="$BATS_TEST_TMPDIR:$PATH" bash "$validator" "${args[@]}"
    [ "$status" -eq 0 ]
    [ "$(<"$BATS_TEST_TMPDIR/log")" = $'4\n6' ]
    [[ $output == *'PASS P22-A08'* && $output == *'PASS P22-A09'* ]]
    args[6]=/fixture/wrong
    run env BASH_ENV="$BATS_TEST_TMPDIR/startup" RECORD="$BATS_TEST_TMPDIR/log" PATH="$BATS_TEST_TMPDIR:$PATH" bash "$validator" "${args[@]}"
    [ "$status" -eq 1 ]
}

@test "T-EXAM-CHILD : conserve les assertions internes et les statuts typés" {
    # shellcheck source=/dev/null
    source "$repo/infrastructure/scripts/lib/assertions.sh"
    check_child() {
        printf 'PASS CHILD détail\n'
        return "$1"
    }
    report() {
        lab_report_start
        lab_expect_child P25-A03 'bilan enfant' check_child "$1"
        lab_report_end
    }
    run report 4
    [ "$status" -eq 4 ]
    [[ $output == *"PASS CHILD"* && $output == *"NOT_TESTED P25-A03"* ]]
    run report 6
    [ "$status" -eq 6 ]
    [[ $output == *"MANUAL_REQUIRED P25-A03"* ]]
    run report 2
    [ "$status" -eq 2 ]
    [[ $output == *"INVALID_INPUT P25-A03"* ]]
    run report 3
    [ "$status" -eq 3 ]
    [[ $output == *"GUARD_REFUSED P25-A03"* ]]
    run report 79
    [ "$status" -eq 5 ]
    [[ $output == *"INFRA_ERROR P25-A03"* ]]
}

@test "T-EXAM-AVC : événement, inode, chemin, mode et fenêtre doivent correspondre" {
    python3 "$BATS_TEST_DIRNAME/lot07_cases.py" avc
}
