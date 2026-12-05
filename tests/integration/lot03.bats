#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
    export RHCSA_WORKSPACE_PARENT=$BATS_TEST_TMPDIR
}

@test "T-P06-RPM : NEVRA, présence, dépendance et intégrité distinguent les états incorrects" {
    # shellcheck source=/dev/null
    source "$repo/infrastructure/scripts/lib/rpm-assertions.sh"
    run lab_rpm_record_matches 'ex200-alpha-agent|0|1.0|1|noarch' ex200-alpha-agent 1.0
    [ "$status" -eq 0 ]
    run lab_rpm_record_matches 'ex200-alpha-agent|1|1.0|1|noarch' ex200-alpha-agent 1.0
    [ "$status" -ne 0 ]
    run lab_rpm_absent $'coreutils\nex200-alpha-agent' ex200-alpha-obsolete
    [ "$status" -eq 0 ]
    run lab_rpm_absent $'coreutils\nex200-alpha-obsolete' ex200-alpha-obsolete
    [ "$status" -ne 0 ]
    run lab_rpm_requirement_matches 'ex200-alpha-common = 0:2.0-1' ex200-alpha-common 2.0
    [ "$status" -eq 0 ]
    run lab_rpm_requirement_matches 'ex200-alpha-common = 1.0-1' ex200-alpha-common 2.0
    [ "$status" -ne 0 ]
    file=$BATS_TEST_TMPDIR/verify
    : >"$file"
    run lab_rpm_integrity_matches "$file"
    [ "$status" -eq 0 ]
    printf 'S.5....T. c /etc/ex200/fixture.conf\n' >"$file"
    run lab_rpm_integrity_matches "$file"
    [ "$status" -ne 0 ]
}

@test "T-P07-CONFIG : dépôt explicite admis, URL ou signature altérée rejetée" {
    project=$repo/projects/P07-rpm-repository
    file=$BATS_TEST_TMPDIR/lab.repo
    cp "$project/fixtures/autonomous.repo" "$file"
    run python3 "$project/scripts/repo-policy.py" parse "$file" autonomous
    [ "$status" -eq 0 ]
    sed -i 's/^repo_gpgcheck=1/repo_gpgcheck=0/' "$file"
    run python3 "$project/scripts/repo-policy.py" parse "$file" autonomous
    [ "$status" -eq 1 ]
    cp "$project/fixtures/autonomous.repo" "$file"
    sed -i 's|^baseurl=http://10.200.10.10/|baseurl=https://example.invalid/|' "$file"
    run python3 "$project/scripts/repo-policy.py" parse "$file" autonomous
    [ "$status" -eq 1 ]
}

@test "T-P07-CANDIDATE : le paquet RPM visible vient de la version prévue" {
    run python3 -c 'import runpy,sys; f=runpy.run_path(sys.argv[1])["candidate_matches"]; assert f("ex200-bravo-agent|2.0|1|noarch\n","bravo","2.0"); assert not f("ex200-bravo-agent|1.0|1|noarch\n","bravo","2.0"); assert not f("","bravo","2.0")' \
        "$repo/projects/P07-rpm-repository/scripts/repo-policy.py"
    [ "$status" -eq 0 ]
}

@test "T-P08-REMOTE : signature exigée et portée ou dépôt manquant détecté" {
    # shellcheck source=/dev/null
    source "$repo/projects/P08-flatpak/scripts/observations.sh"
    url=http://10.200.10.10/lab/flatpak/v2
    run p08_remote_matches "ex200-flatpak $url system" ex200-flatpak "$url"
    [ "$status" -eq 0 ]
    run p08_remote_matches "ex200-flatpak $url no-gpg-verify" ex200-flatpak "$url"
    [ "$status" -ne 0 ]
    run p08_remote_matches '' ex200-flatpak "$url"
    [ "$status" -ne 0 ]
    run p08_remote_matches "ex200-flatpak $url disabled" ex200-flatpak "$url"
    [ "$status" -ne 0 ]
    approved=0011223344556677889900112233445566778899
    run p08_key_listing_matches "Key: $approved"$'\n  UID: Fixture' "$approved"
    [ "$status" -eq 0 ]
    run p08_key_listing_matches "Key: $approved"$'\nKey: '"$approved" "$approved"
    [ "$status" -ne 0 ]
}

@test "T-P08-RUNTIME : référence, origine, runtime et retrait sont contrôlés" {
    # shellcheck source=/dev/null
    source "$repo/projects/P08-flatpak/scripts/observations.sh"
    id=org.example.Ex200.Relay
    run p08_deployment_matches "app/$id/x86_64/stable" "$id" ex200-flatpak org.example.Ex200.Platform/x86_64/1
    [ "$status" -eq 0 ]
    run p08_deployment_matches "app/$id/x86_64/stable" "$id" ex200-flatpak ''
    [ "$status" -ne 0 ]
    run p08_deployment_matches "app/$id/x86_64/devel" "$id" ex200-flatpak org.example.Ex200.Platform/x86_64/1
    [ "$status" -ne 0 ]
    run p08_absent "$id" org.example.Ex200.Inventory
    [ "$status" -eq 0 ]
    run p08_absent "$id" "$id"
    [ "$status" -ne 0 ]
}

@test "T-P09-PROGRAM : trois jeux, arguments manquants, valeurs et espaces, puis régression de code retour" {
    project=$repo/projects/P09-bash-scripting
    for scenario in guided autonomous challenge; do
        work=$(bash "$project/scripts/setup.sh" "p09-$scenario" "$scenario")
        [[ ! -e $work/deliver ]]
        mkdir "$work/deliver"
        script=inventory.sh
        if [[ $scenario == challenge ]]; then script=queue.sh; fi
        cp -- "$project/solutions/$script" "$work/deliver/$script"
        run bash "$project/scripts/validate.sh" "p09-$scenario"
        [ "$status" -eq 0 ]
        [[ $output == *'PASS P09-A04'*'PASS P09-A07'* ]]
    done
    sed -i 's/exit 64/exit 0/' "$work/deliver/queue.sh"
    run bash "$project/scripts/validate.sh" p09-challenge
    [ "$status" -eq 1 ]
    [[ $output == *'FAIL P09-A04'*'FAIL P09-A05'* ]]
}

@test "T-P10-AUDIT : sorties système, dérive, erreur, mauvais format et portée du verdict" {
    project=$repo/projects/P10-admin-toolkit
    for scenario in guided autonomous challenge; do
        work=$(bash "$project/scripts/setup.sh" "p10-$scenario" "$scenario")
        [[ ! -e $work/deliver ]]
        mkdir "$work/deliver"
        cp -- "$project/solutions/audit.sh" "$work/deliver/audit.sh"
        run bash "$project/scripts/validate.sh" "p10-$scenario"
        [ "$status" -eq 4 ]
        [[ $output == *'PASS P10-A01'*'PASS P10-A02'*'PASS P10-A03'*'PASS P10-A04'*'NOT_TESTED P10-M01'* ]]
    done
    # Une régression qui traite également 'unavailable' en état nominal.
    sed -i 's/unavailable) status=1/unavailable) status=0/' "$work/deliver/audit.sh"
    run bash "$project/scripts/validate.sh" p10-challenge
    [ "$status" -eq 1 ]
    [[ $output == *'FAIL P10-A02'* ]]
}
