#!/usr/bin/env bash
# Un rapport partiel retourne 4. Un échec est prioritaire sur les tests omis.
lab_report_start() {
    LAB_CHECKS=0
    LAB_FAILURES=0
    LAB_NOT_TESTED=0
    LAB_MANUAL=0
    LAB_INVALID=0
    LAB_GUARD=0
    LAB_INFRA=0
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

# Les résultats enfants s'affichent en direct. Leur bilan est un état
# distinct, jamais traduit en échec candidat par un appel générique.
lab_expect_child() {
    local identifier=$1 label=$2 code=0
    shift 2
    "$@" || code=$?
    case $code in
        0)
            LAB_CHECKS=$((LAB_CHECKS + 1))
            printf 'PASS %s %s\n' "$identifier" "$label"
            ;;
        1)
            LAB_CHECKS=$((LAB_CHECKS + 1))
            LAB_FAILURES=$((LAB_FAILURES + 1))
            printf 'FAIL %s %s\n' "$identifier" "$label"
            ;;
        2)
            LAB_INVALID=$((LAB_INVALID + 1))
            printf 'INVALID_INPUT %s %s\n' "$identifier" "$label"
            ;;
        3)
            LAB_GUARD=$((LAB_GUARD + 1))
            printf 'GUARD_REFUSED %s %s\n' "$identifier" "$label"
            ;;
        4) lab_not_tested "$identifier" "$label" ;;
        6)
            LAB_MANUAL=$((LAB_MANUAL + 1))
            printf 'MANUAL_REQUIRED %s %s\n' "$identifier" "$label"
            ;;
        *)
            LAB_INFRA=$((LAB_INFRA + 1))
            printf 'INFRA_ERROR %s %s (code %s)\n' "$identifier" "$label" "$code"
            ;;
    esac
}

lab_report_end() {
    if ((LAB_INFRA || LAB_INVALID || LAB_GUARD)); then
        printf 'BILAN incomplet : %d échec(s), %d non exécuté(s), %d entrée(s) invalide(s), %d garde(s), %d erreur(s) infrastructure\n' \
            "$LAB_FAILURES" "$LAB_NOT_TESTED" "$LAB_INVALID" "$LAB_GUARD" "$LAB_INFRA"
        if ((LAB_INFRA)); then return 5; fi
        if ((LAB_GUARD)); then return 3; fi
        return 2
    fi
    if ((LAB_FAILURES || !(LAB_CHECKS + LAB_NOT_TESTED + LAB_MANUAL))); then
        printf 'FAIL bilan : %d échec(s), %d non exécuté(s)\n' "$LAB_FAILURES" "$LAB_NOT_TESTED"
        return 1
    fi
    if ((LAB_NOT_TESTED)); then
        printf 'NOT_TESTED bilan : %d réussi(s), %d non exécuté(s)\n' "$LAB_CHECKS" "$LAB_NOT_TESTED"
        return 4
    fi
    if ((LAB_MANUAL)); then
        printf 'MANUAL_REQUIRED bilan : %d réussite(s), %d observation(s) manuelle(s)\n' "$LAB_CHECKS" "$LAB_MANUAL"
        return 6
    fi
    printf 'PASS bilan : %d réussi(s)\n' "$LAB_CHECKS"
}
