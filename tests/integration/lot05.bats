#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
}

@test "T-STORAGE-IDENTITY : refuse disques système, partition, alias, mauvaise VM, port, taille et inventaire incomplet" {
    python3 "$BATS_TEST_DIRNAME/lot05_cases.py" identity
}

@test "T-STORAGE-MOUNTS : vérifie GPT, PARTUUID, montages et swap sur fixtures" {
    python3 "$BATS_TEST_DIRNAME/lot05_cases.py" mounts
    python3 "$BATS_TEST_DIRNAME/lot05_cases.py" layout
}

@test "T-STORAGE-LVM : découvre membres, UUID et segments étrangers dans les fixtures" {
    python3 "$BATS_TEST_DIRNAME/lot05_cases.py" lvm
}

@test "T-STORAGE-WITNESS : les témoins altérés et redirigés sont refusés" {
    python3 "$BATS_TEST_DIRNAME/lot05_cases.py" witness
}

@test "T-STORAGE-FSTAB : un UUID faux ou noauto ne satisfait pas la persistance" {
    python3 "$BATS_TEST_DIRNAME/lot05_cases.py" fstab
}

@test "T-STORAGE-GUARDS : les points d'entrée bloc et NFS refusent le poste de test" {
    for project in "$repo"/projects/P1[7-9]-*; do
        run bash "$project/scripts/validate.sh" ex200-test-denied 08000000-0000-4000-8000-000000000001 guided /missing
        [ "$status" -eq 3 ]
        run bash "$project/scripts/validate-after-reboot.sh" fabricated unrelated ex200-test-denied 08000000-0000-4000-8000-000000000001 guided /missing
        [ "$status" -eq 3 ]
    done
    run python3 "$repo/infrastructure/scripts/lib/storage_probe.py" /missing ex200-test-denied 08000000-0000-4000-8000-000000000001
    [ "$status" -eq 3 ]
    run bash "$repo/projects/P20-nfs-autofs/scripts/validate.sh" ex200-test-denied 08000000-0000-4000-8000-000000000001 guided manual
    [ "$status" -eq 3 ]
}

@test "T-P20-NFS : type, source double, mauvais export et version inattendue" {
    python3 "$BATS_TEST_DIRNAME/lot05_cases.py" nfs
}

@test "T-P12-TCP : le vrai contrôle distingue TCP refusé, route absente et délais simulés" {
    python3 "$BATS_TEST_DIRNAME/lot05_cases.py" tcp
    root="$repo/projects/P12-systemd-services"
    # shellcheck source=/dev/null
    source "$root/scripts/observations.sh"
    run p12_restart_matches 100 0 101 1
    [ "$status" -eq 0 ]
    run p12_restart_matches 100 0 101 0
    [ "$status" -eq 1 ]
}
