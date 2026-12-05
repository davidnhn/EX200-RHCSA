#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
    # shellcheck source=/dev/null
    source "$repo/projects/P03-backup-transfers/scripts/remote.sh"
    # shellcheck source=/dev/null
    source "$repo/projects/P04-users-groups/scripts/policy.sh"
    # shellcheck source=/dev/null
    source "$repo/projects/P05-permissions/scripts/probes.sh"
}

@test "T-P03-PEER : la structure distante exige rôle, DMI, empreinte du fichier, propriétaire et mode" {
    uuid=11111111-1111-1111-1111-111111111111
    result=$'training_12345\nserver02\n'"$uuid"$'\nserver02.lab.test\nrhcsa-peer\nhash\nrhcsa-peer 600'
    run p03_peer_matches "$result" training_12345 "$uuid" hash
    [ "$status" -eq 0 ]
    for bad in "${result/server02.lab.test/server01.lab.test}" "${result/rhcsa-peer 600/root 600}" \
        "${result/hash/wrong}" "${result/600/644}"; do
        run p03_peer_matches "$bad" training_12345 "$uuid" hash
        [ "$status" -ne 0 ]
    done
    run p03_peer_matches "$result" training_12345 22222222-2222-2222-2222-222222222222 hash
    [ "$status" -ne 0 ]
}

@test "T-P03-PIN : accepte une empreinte indépendante et refuse une autre empreinte ou une entrée supplémentaire" {
    ssh-keygen -q -t ed25519 -N '' -f "$BATS_TEST_TMPDIR/temporary-host"
    key=$(<"$BATS_TEST_TMPDIR/temporary-host.pub")
    file=$BATS_TEST_TMPDIR/known_hosts
    printf 'server02.lab.test %s\n' "$key" >"$file"
    approved=$(ssh-keygen -lf "$BATS_TEST_TMPDIR/temporary-host.pub" -E sha256 | awk '{print $2}')
    run p03_pin_matches "$file" "$approved"
    [ "$status" -eq 0 ]
    run p03_pin_matches "$file" 'SHA256:AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA'
    [ "$status" -ne 0 ]
    printf 'server02.lab.test %s\n' "$key" >>"$file"
    run p03_pin_matches "$file" "$approved"
    [ "$status" -ne 0 ]
}

@test "T-P04-GROUPS : refuse wheel et un autre groupe non demandé" {
    run p04_groups_match 'rhcsa-audit rhcsa-ops' rhcsa-ops rhcsa-audit
    [ "$status" -eq 0 ]
    run p04_groups_match 'rhcsa-audit rhcsa-ops wheel' rhcsa-ops rhcsa-audit
    [ "$status" -ne 0 ]
    run p04_groups_match 'users rhcsa-audit rhcsa-ops' rhcsa-ops rhcsa-audit
    [ "$status" -ne 0 ]
}

@test "T-P04-SUDO : une autorisation exacte, deux commandes ou règle large" {
    exact=$'Matching Defaults entries...\n\nUser rhcsa-analyst may run the following commands on server01:\n    (root) NOPASSWD: /usr/bin/systemctl is-active sshd.service'
    run p04_sudo_list_matches "$exact" rhcsa-analyst '/usr/bin/systemctl is-active sshd.service'
    [ "$status" -eq 0 ]
    run p04_sudo_list_matches "$exact"$'\n    (root) NOPASSWD: /usr/bin/id' rhcsa-analyst '/usr/bin/systemctl is-active sshd.service'
    [ "$status" -ne 0 ]
    run p04_sudo_list_matches "${exact/\/usr\/bin\/systemctl is-active sshd.service/ALL}" rhcsa-analyst '/usr/bin/systemctl is-active sshd.service'
    [ "$status" -ne 0 ]
}

@test "T-P04-AGE : dates cohérentes acceptées, âge et date de changement incorrects refusés" {
    # Marqueur fictif sans hash. L'assertion ne rend aucun champ.
    p04_password_dates_match 1 45 7 -1 47000 21000 <<<'rhcsa-analyst:fixture:20995:1:45:7::47000:'
    run p04_password_dates_match 1 45 7 -1 47000 21000 <<<'rhcsa-analyst:fixture:20995:1:46:7::47000:'
    [ "$status" -ne 0 ]
    run p04_password_dates_match 1 45 7 -1 47000 21000 <<<'rhcsa-analyst:fixture:21001:1:45:7::47000:'
    [ "$status" -ne 0 ]
}

@test "T-P05-MODE : mode réel et héritage testés sur la décision de la sonde" {
    run p05_creation_matches 660:rhcsa-ops 2770:rhcsa-ops 660 2770 rhcsa-ops
    [ "$status" -eq 0 ]
    run p05_creation_matches 640:rhcsa-ops 2750:rhcsa-ops 660 2770 rhcsa-ops
    [ "$status" -ne 0 ]
    run p05_creation_matches 660:users 2770:users 660 2770 rhcsa-ops
    [ "$status" -ne 0 ]
    (
        umask 0027
        cd -- "$BATS_TEST_TMPDIR"
        printf 'témoin\n' >file
        mkdir directory
    )
    local actual_file actual_dir group
    actual_file=$(stat -c '%a:%G' -- "$BATS_TEST_TMPDIR/file")
    actual_dir=$(stat -c '%a:%G' -- "$BATS_TEST_TMPDIR/directory")
    group=$(stat -c '%G' -- "$BATS_TEST_TMPDIR/file")
    run p05_creation_matches "$actual_file" "$actual_dir" 640 750 "$group"
    [ "$status" -eq 0 ]
    run p05_creation_matches "$actual_file" "$actual_dir" 660 770 "$group"
    [ "$status" -ne 0 ]
}

@test "T-P05-CLEANUP : la sonde efface le conteneur après un échec intermédiaire" {
    # Double de runuser. La création est locale et la session simulée échoue
    # après les deux objets afin de vérifier le nettoyage effectif.
    runuser() {
        shift 3
        if [[ $1 == mktemp ]]; then
            "$@"
            return
        fi
        local probe=${*: -1}
        touch -- "$probe/file"
        mkdir -- "$probe/dir"
        return 1
    }
    run p05_probe_creation "$BATS_TEST_TMPDIR" actor reviewer outsider 660 2770
    [ "$status" -eq 1 ]
    [[ -z $(find "$BATS_TEST_TMPDIR" -mindepth 1 -name '.ex200.*' -print -quit) ]]
}
