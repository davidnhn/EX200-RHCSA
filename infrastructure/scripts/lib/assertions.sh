#!/usr/bin/env bash
# Initialise un rapport par processus. Les assertions exécutent uniquement les
# commandes reçues du validateur. Le libellé ne contient ni secret ni sortie brute.
lab_report_start() {
    LAB_CHECKS=0
    LAB_FAILURES=0
}

lab_expect() {
    local label=$1
    shift
    LAB_CHECKS=$((LAB_CHECKS + 1))
    if "$@"; then
        printf 'OK  %s\n' "$label"
    else
        LAB_FAILURES=$((LAB_FAILURES + 1))
        printf 'KO  %s\n' "$label"
    fi
}

lab_report_end() {
    printf '%d contrôle(s), %d échec(s)\n' "$LAB_CHECKS" "$LAB_FAILURES"
    ((LAB_CHECKS > 0 && LAB_FAILURES == 0))
}
