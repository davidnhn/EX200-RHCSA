#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
    lib=$repo/infrastructure/scripts/lib
    # shellcheck source=/dev/null
    source "$lib/common.sh"
    # shellcheck source=/dev/null
    source "$lib/environment.sh"
    # shellcheck source=/dev/null
    source "$lib/network.sh"
    # shellcheck source=/dev/null
    source "$lib/storage.sh"
    # shellcheck source=/dev/null
    source "$lib/persistence.sh"
    uuid=11111111-1111-1111-1111-111111111111
    next=22222222-2222-2222-2222-222222222222
    marker=$'training_12345\nserver01\n'"$uuid"
    mac=08:00:27:11:22:33
}

@test "une preuve DMI et une marque cohérentes sont admises" {
    run lab_identity_matches rhel 10 oracle "$uuid" '0 600' "$marker" training_12345 server01 "$uuid"
    [ "$status" -eq 0 ]
}

@test "une plateforme WSL et un UUID étranger sont refusés" {
    run lab_identity_matches rhel 10 wsl "$uuid" '0 600' "$marker" training_12345 server01 "$uuid"
    [ "$status" -ne 0 ]
    run lab_identity_matches rhel 10 oracle "$next" '0 600' "$marker" training_12345 server01 "$uuid"
    [ "$status" -ne 0 ]
}

@test "une marque non privée ou un rôle discordant sont refusés" {
    run lab_identity_matches rhel 10 oracle "$uuid" '0 644' "$marker" training_12345 server01 "$uuid"
    [ "$status" -ne 0 ]
    run lab_identity_matches rhel 10 oracle "$uuid" '0 600' "$marker" training_12345 server02 "$uuid"
    [ "$status" -ne 0 ]
}

@test "une interface isolée doit avoir le bon MAC et aucune route par défaut" {
    run lab_network_matches enp0s3 "$mac" enp0s3 "$mac" ""
    [ "$status" -eq 0 ]
    run lab_network_matches enp0s3 "$mac" enp0s3 "$mac" "default via 10.200.10.1"
    [ "$status" -ne 0 ]
    run lab_network_matches enp0s3 "$mac" enp0s8 "$mac" ""
    [ "$status" -ne 0 ]
}

@test "le garde de stockage n'admet que le disque vierge inventorié" {
    run lab_blank_disk_matches /dev/disk/by-id/lab 8589934592 sata-2 disk 8589934592 /dev/sdz sata-2 "" /dev/sda /dev/sdz
    [ "$status" -eq 0 ]
    run lab_blank_disk_matches /dev/disk/by-id/lab 8589934592 sata-2 disk 8589934592 /dev/sdz sata-2 gpt /dev/sda /dev/sdz
    [ "$status" -ne 0 ]
    run lab_blank_disk_matches /dev/disk/by-id/lab 8589934592 sata-2 disk 8589934592 /dev/sdz sata-2 "" /dev/sdz /dev/sdz
    [ "$status" -ne 0 ]
    run lab_blank_disk_matches /dev/disk/by-id/lab 8589934592 sata-2 disk 8589934592 $'/dev/sdz\n/dev/sdz1' sata-2 "" /dev/sda /dev/sdz
    [ "$status" -ne 0 ]
}

@test "persistance exige deux boot IDs différents et valides" {
    run lab_boot_changed "$uuid" "$next"
    [ "$status" -eq 0 ]
    run lab_boot_changed "$uuid" "$uuid"
    [ "$status" -ne 0 ]
    run lab_boot_changed "" "$next"
    [ "$status" -ne 0 ]
}

@test "les validateurs privilégiés refusent une cible non inscrite" {
    run bash "$repo/projects/P04-users-groups/scripts/validate.sh" training_12345 "$uuid"
    [ "$status" -eq 3 ]
    run bash "$repo/projects/P05-permissions/scripts/validate.sh" training_12345 "$uuid"
    [ "$status" -eq 3 ]
}
