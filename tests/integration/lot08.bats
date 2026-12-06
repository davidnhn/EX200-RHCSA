#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
}

@test "T-LOT08-EVIDENCE : contrôle les deux phases, les horodatages et les verdicts recomputés" {
    python3 "$BATS_TEST_DIRNAME/lot08_cases.py" evidence
}

@test "T-LOT08-STORAGE : compare les identités stables et la croissance réelle" {
    python3 "$BATS_TEST_DIRNAME/lot08_cases.py" storage
}

@test "T-LOT08-AUTOFS : refus d'une carte étrangère et exigence du cycle complet" {
    python3 "$BATS_TEST_DIRNAME/lot08_cases.py" automount
}

@test "T-LOT08-PACKAGES : distingue intégrité, origine DNF, action et version" {
    python3 "$BATS_TEST_DIRNAME/lot08_cases.py" packages
}

@test "T-LOT08-SUDO : rejette des droits supplémentaires même si la commande témoin reste interdite" {
    python3 "$BATS_TEST_DIRNAME/lot08_cases.py" sudo
}

@test "T-LOT08-BASH : exécute des scripts réels avec plusieurs jeux, bornes et erreurs" {
    python3 "$BATS_TEST_DIRNAME/lot08_cases.py" scripts
}

@test "T-LOT08-NETWORK : distingue adresse erronée, route interdite et panne de mesure" {
    python3 "$BATS_TEST_DIRNAME/lot08_cases.py" network
}

@test "T-LOT08-SETUP : rejette les états initiaux et garde les points d'entrée hors VM" {
    python3 "$BATS_TEST_DIRNAME/lot08_cases.py" baseline
    for target in projects/P04-users-groups/scripts/setup.sh projects/P05-permissions/scripts/setup.sh; do
        run bash "$repo/$target" training-test-only 08000000-0000-4000-8000-000000000001
        [ "$status" -eq 3 ]
    done
    run bash "$repo/infrastructure/scripts/boot-proof.sh" training-test-only server01 08000000-0000-4000-8000-000000000001
    [ "$status" -eq 3 ]
    run bash "$repo/mock-exams/exam-03/scripts/preflight.sh" /etc/ex200/context.json --storage-criterion EX03-C01
    [ "$status" -eq 3 ]
}
