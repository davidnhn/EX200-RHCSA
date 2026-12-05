#!/usr/bin/env bash
# Un rapport partiel retourne 4. Un échec est prioritaire sur les tests omis.
lab_report_start() {
    LAB_CHECKS=0
    LAB_FAILURES=0
    LAB_NOT_TESTED=0
}

lab_expect() {
    local identifier=$1 label=$2
    shift 2
    LAB_CHECKS=$((LAB_CHECKS + 1))
    if "$@"; then
        printf 'PASS %s %s\n' "$identifier" "$label"
    else
        LAB_FAILURES=$((LAB_FAILURES + 1))
        printf 'FAIL %s %s\n' "$identifier" "$label"
    fi
}

lab_not_tested() {
    LAB_NOT_TESTED=$((LAB_NOT_TESTED + 1))
    printf 'NOT_TESTED %s %s\n' "$1" "$2"
}

lab_report_end() {
    if ((LAB_FAILURES || !(LAB_CHECKS + LAB_NOT_TESTED))); then
        printf 'FAIL bilan : %d échec(s), %d non exécuté(s)\n' "$LAB_FAILURES" "$LAB_NOT_TESTED"
        return 1
    fi
    if ((LAB_NOT_TESTED)); then
        printf 'NOT_TESTED bilan : %d réussi(s), %d non exécuté(s)\n' "$LAB_CHECKS" "$LAB_NOT_TESTED"
        return 4
    fi
    printf 'PASS bilan : %d réussi(s)\n' "$LAB_CHECKS"
}
