#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)/projects
    export RHCSA_WORKSPACE_PARENT=$BATS_TEST_TMPDIR
}

p01_answer() {
    local doc=$1 cfg=$2 old=$3 state=$4 mode=$5 docfile
    mkdir archive deliver
    find incoming -type f -name '*.txt' -print | LC_ALL=C sort >deliver/inventory.txt
    cp -- "incoming/$doc" "incoming/$cfg" archive/
    mv -- "incoming/$old" archive/
    sed "s/^STATUS=.*/STATUS=$state/" incoming/ops/notes.txt >deliver/notes.txt
    chmod "$mode" deliver/notes.txt
    ln -- "archive/$doc" deliver/copy.txt
    ln -s -- "../archive/$doc" deliver/latest
    docfile=$(find /usr/share/doc -type f -readable -print -quit)
    [[ -n $docfile ]]
    printf '%s\n' 'man: find 1' 'info: coreutils' 'apropos: search for files' "doc: $docfile" >deliver/documentation.txt
}

@test "T-P01-FILES : entrées propres, trois recettes et rejet de fichiers ou liens erronés" {
    project=$repo/P01-linux-command-line
    for scenario in guided autonomous challenge; do
        work=$(bash "$project/scripts/setup.sh" "$scenario" "$scenario")
        [[ ! -e $work/deliver ]]
        run bash "$project/scripts/validate.sh" "$scenario"
        [ "$status" -eq 1 ]
        cd -- "$work"
        case "$scenario" in
            guided) p01_answer 'sprint final.txt' 'rules [draft].conf' -legacy.txt reviewed 640 ;;
            autonomous) p01_answer 'recette 07.txt' 'routing [green].conf' -retired.txt approved 600 ;;
            challenge) p01_answer 'patch & plans.txt' 'release [2].conf' '-v1 old.txt' released 644 ;;
        esac
        run bash "$project/scripts/validate.sh" "$scenario"
        [ "$status" -eq 0 ]
    done
    printf 'chemin inventé\n' >>deliver/inventory.txt
    printf 'erreur\n' >>deliver/notes.txt
    printf 'configuration altérée\n' >>'archive/release [2].conf'
    printf 'fichier recréé\n' >'incoming/-v1 old.txt'
    chmod 600 deliver/notes.txt
    unlink deliver/latest
    ln -s -- '../archive/-v1 old.txt' deliver/latest
    run bash "$project/scripts/validate.sh" challenge
    [ "$status" -eq 1 ]
    [[ $output == *'FAIL P01-A01'*'FAIL P01-A03'*'FAIL P01-A04'*'FAIL P01-A06'*'FAIL P01-A07'*'FAIL P01-A08'* ]]
}

@test "T-P01-DOC : référence présente acceptée et référence inexistante refusée" {
    project=$repo/P01-linux-command-line
    work=$(bash "$project/scripts/setup.sh" guided)
    cd -- "$work"
    p01_answer 'sprint final.txt' 'rules [draft].conf' -legacy.txt reviewed 640
    run bash "$project/scripts/validate.sh" guided
    [[ $output == *'PASS P01-A09'* ]]
    sed -i 's|^doc: .*|doc: /usr/share/doc/ex200-fichier-inexistant|' deliver/documentation.txt
    run bash "$project/scripts/validate.sh" guided
    [ "$status" -eq 1 ]
    [[ $output == *'FAIL P01-A09'* ]]
}

@test "T-P02-REPORT : intégration trois jeux et refus des faux rapports et statuts" {
    project=$repo/P02-log-analysis
    for scenario in guided autonomous challenge; do
        work=$(bash "$project/scripts/setup.sh" "$scenario" "$scenario")
        [[ ! -e $work/deliver ]]
        cd -- "$work"
        mkdir deliver
        case $scenario in guided) missing=missing.log ;; autonomous) missing=staging.log ;; challenge) missing=relay.log ;; esac
        awk -F '[|]' 'BEGIN { OFS="\t" } $4 == "ERROR" || $4 == "WARNING" { print $1,$2,$3,$4 }' logs/events.log >deliver/alerts.tsv
        cut -f 3 deliver/alerts.tsv | LC_ALL=C sort | uniq -c | awk 'BEGIN { OFS="\t" } { print $2,$1 }' >deliver/summary.tsv
        awk -F '[|]' '$3 == "sshd" && $5 == "deny" { print $6 }' logs/events.log |
            sed -nE 's/^.*acct=([a-z0-9_-]+).*$/\1/p' | LC_ALL=C sort -u >deliver/ssh-denied.txt
        code=0
        grep 'ERROR' logs/events.log "logs/$missing" >/dev/null 2>deliver/raw-stderr.txt || code=$?
        printf '%s\n' "$code" >deliver/exit-code.txt
        printf '%s\n' "$missing" >deliver/errors.txt
        run bash "$project/scripts/validate.sh" "$scenario"
        [ "$status" -eq 0 ]
    done
    printf 'archive\n' >>deliver/ssh-denied.txt
    printf '1\n' >deliver/exit-code.txt
    run bash "$project/scripts/validate.sh" challenge
    [ "$status" -eq 1 ]
    [[ $output == *'FAIL P02-A04'*'FAIL P02-A05'* ]]
}

@test "T-P03-ARCHIVE : trois archives valides, corruption et validation distante omise" {
    project=$repo/P03-backup-transfers
    for scenario in guided autonomous challenge; do
        work=$(bash "$project/scripts/setup.sh" "$scenario" "$scenario")
        [[ ! -e $work/deliver ]]
        cd -- "$work"
        mkdir deliver restore
        case $scenario in guided) member=conf/app.ini ;; autonomous) member=conf/backend.ini ;; challenge) member='conf/relay [final].ini' ;; esac
        tar -czf deliver/case.tar.gz -C source .
        tar -cjf deliver/case.tar.bz2 -C source .
        tar -xzf deliver/case.tar.gz -C restore -- "./$member"
        run bash "$project/scripts/validate.sh" "$scenario"
        [ "$status" -eq 4 ]
        [[ $output == *'PASS P03-A01'*'PASS P03-A02'*'PASS P03-A03'*'PASS P03-A04'*'NOT_TESTED P03-A06'* ]]
    done
    printf 'tronqué\n' >deliver/case.tar.bz2
    run bash "$project/scripts/validate.sh" challenge
    [ "$status" -eq 1 ]
    [[ $output == *'FAIL P03-A02'* ]]
    tar -cjf deliver/case.tar.bz2 -C source .
    run bash "$project/scripts/validate.sh" challenge --remote training_12345 \
        11111111-1111-1111-1111-111111111111 SHA256:fixture
    [ "$status" -eq 1 ]
    [[ $output == *'FAIL P03-A05'*'FAIL P03-A06'*'FAIL P03-A07'* ]]
}
