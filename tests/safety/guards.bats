#!/usr/bin/env bats
setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
    lib=$repo/infrastructure/scripts/lib
    # shellcheck source=/dev/null
    source "$lib/common.sh"
    # shellcheck source=/dev/null
    source "$lib/environment.sh"
    # shellcheck source=/dev/null
    source "$lib/storage.sh"
    # shellcheck source=/dev/null
    source "$lib/persistence.sh"
    # shellcheck source=/dev/null
    source "$lib/workspace.sh"
    uuid=11111111-1111-1111-1111-111111111111
    next=22222222-2222-2222-2222-222222222222
    other=33333333-3333-3333-3333-333333333333
    marker=$'training_12345\nserver01\n'"$uuid"
    export RHCSA_WORKSPACE_PARENT=$BATS_TEST_TMPDIR
}

@test "T-LAB-IDENTITY : identité admise, WSL, autre VM et permissions refusés" {
    run lab_identity_matches rhel 10 oracle "$uuid" '0 600' "$marker" training_12345 server01 "$uuid"
    [ "$status" -eq 0 ]
    run lab_identity_matches rhel 10 wsl "$uuid" '0 600' "$marker" training_12345 server01 "$uuid"
    [ "$status" -ne 0 ]
    run lab_identity_matches rhel 10 oracle "$next" '0 600' "$marker" training_12345 server01 "$uuid"
    [ "$status" -ne 0 ]
    run lab_identity_matches rhel 10 oracle "$uuid" '0 644' "$marker" training_12345 server01 "$uuid"
    [ "$status" -ne 0 ]
    run lab_identity_matches rhel 10 oracle "$uuid" '0 600' "$marker" training_12345 server02 "$uuid"
    [ "$status" -ne 0 ]
}

@test "T-LAB-DISKS : deux références et deux nœuds distincts sont requis" {
    # Double de la résolution uniquement. Aucune commande ne lit un vrai disque.
    readlink() {
        case "$3" in
            */first | */alias) printf '/dev/sdy\n' ;;
            */second) printf '/dev/sdz\n' ;;
            *) return 1 ;;
        esac
    }
    run lab_disk_set server01 /dev/disk/by-id/first 8589934592 sata-1 /dev/disk/by-id/second 8589934592 sata-2
    [ "$status" -eq 0 ]
    run lab_disk_set exam01 /dev/disk/by-id/first 8589934592 sata-1 /dev/disk/by-id/first 8589934592 sata-2
    [ "$status" -ne 0 ]
    run lab_disk_set server01 /dev/disk/by-id/first 8589934592 sata-1 /dev/disk/by-id/alias 8589934592 sata-2
    [ "$status" -ne 0 ]
    run lab_disk_set server01 /dev/disk/by-id/first 8589934592 sata-1
    [ "$status" -ne 0 ]
    run lab_disk_set server02
    [ "$status" -eq 0 ]
}

@test "T-LAB-BLANK : refuse signatures, partitions et disque de démarrage" {
    run lab_blank_disk_matches /dev/disk/by-id/lab 8589934592 sata-2 disk 8589934592 /dev/sdz sata-2 "" /dev/sda /dev/sdz
    [ "$status" -eq 0 ]
    run lab_blank_disk_matches /dev/disk/by-id/lab 8589934592 sata-2 disk 8589934592 /dev/sdz sata-2 gpt /dev/sda /dev/sdz
    [ "$status" -ne 0 ]
    run lab_blank_disk_matches /dev/disk/by-id/lab 8589934592 sata-2 disk 8589934592 /dev/sdz sata-2 "" /dev/sdz /dev/sdz
    [ "$status" -ne 0 ]
    run lab_blank_disk_matches /dev/disk/by-id/lab 8589934592 sata-2 disk 8589934592 $'/dev/sdz\n/dev/sdz1' sata-2 "" /dev/sda /dev/sdz
    [ "$status" -ne 0 ]
}

@test "T-LAB-BOOT : un autre DMI, lab, rôle ou boot courant est refusé" {
    before=$'training_12345\tserver01\t'"$uuid"$'\t'"$next"
    after=$'training_12345\tserver01\t'"$uuid"$'\t'"$other"
    run lab_boot_records_match "$before" "$after" "$other" server01
    [ "$status" -eq 0 ]
    run lab_boot_records_match "$before" "${after/$uuid/$next}" "$other" server01
    [ "$status" -ne 0 ]
    run lab_boot_records_match "$before" "${after/training_12345/training_54321}" "$other" server01
    [ "$status" -ne 0 ]
    run lab_boot_records_match "$before" "$before" "$next" server01
    [ "$status" -ne 0 ]
    run lab_boot_records_match "$before" "$after" "$next" server01
    [ "$status" -ne 0 ]
    run lab_boot_records_match "$before" "$after" "$other" server02
    [ "$status" -ne 0 ]
}

@test "T-LAB-WORKSPACE : chemins larges, traversée et liens refusés" {
    project=$repo/projects/P01-linux-command-line
    run lab_create_workspace "$project" valide guided
    [ "$status" -eq 0 ]
    work=$output
    run lab_open_workspace "$project" valide
    [ "$status" -eq 0 ]
    run lab_create_workspace "$project" ../hors guided
    [ "$status" -eq 3 ]
    run lab_create_workspace "$project" /etc guided
    [ "$status" -eq 3 ]
    ln -s -- "$work" "${work%/*}/alias"
    run lab_open_workspace "$project" alias
    [ "$status" -eq 3 ]
    ln -s -- "$BATS_TEST_TMPDIR" "$work/redirection"
    printf 'témoin\n' >"$BATS_TEST_TMPDIR/fichier"
    run lab_regular_artifact "$work" redirection/fichier
    [ "$status" -ne 0 ]
    ln -s -- "$BATS_TEST_TMPDIR" "$BATS_TEST_TMPDIR/parent-lie"
    export RHCSA_WORKSPACE_PARENT="$BATS_TEST_TMPDIR/parent-lie"
    run lab_open_workspace "$project" valide
    [ "$status" -eq 3 ]
}

@test "T-LAB-OUTSIDE : les validateurs privilégiés refusent une cible non inscrite" {
    run bash "$repo/projects/P04-users-groups/scripts/validate.sh" training_12345 "$uuid"
    [ "$status" -eq 3 ]
    run bash "$repo/projects/P05-permissions/scripts/validate.sh" training_12345 "$uuid"
    [ "$status" -eq 3 ]
}
