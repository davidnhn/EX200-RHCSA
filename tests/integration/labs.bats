#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)/projects
    work=$BATS_TEST_TMPDIR/work
}

@test "P01 prépare les entrées et détecte un lien incorrect" {
    project=$repo/P01-linux-command-line
    bash "$project/scripts/setup.sh" "$work"
    [ -L "$work/incoming/current" ]
    [ ! -e "$work/deliver" ]
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 1 ]
    cd -- "$work"
    mkdir archive deliver
    find incoming -type f -name '*.txt' -print | LC_ALL=C sort >deliver/inventory.txt
    cp -- 'incoming/sprint final.txt' 'incoming/rules [draft].conf' archive/
    mv -- incoming/-legacy.txt archive/
    sed 's/STATUS=draft/STATUS=reviewed/' incoming/ops/notes.txt >deliver/notes.txt
    chmod 640 deliver/notes.txt
    ln -- 'archive/sprint final.txt' deliver/copy.txt
    ln -s -- '../archive/sprint final.txt' deliver/latest
    printf '%s\n' 'man: find 1' 'info: coreutils' 'apropos: search for files' \
        'doc: /usr/share/doc/coreutils/copyright' >deliver/documentation.txt
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 0 ]
    unlink deliver/latest
    ln -s -- '../archive/-legacy.txt' deliver/latest
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 1 ]
    [[ $output == *'KO  Lien physique'* ]]
}

@test "P02 prépare uniquement un journal et détecte un faux positif" {
    project=$repo/P02-log-analysis
    bash "$project/scripts/setup.sh" "$work"
    [ -f "$work/logs/events.log" ]
    [ ! -e "$work/deliver" ]
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 1 ]
    cd -- "$work"
    mkdir deliver
    awk -F '[|]' 'BEGIN { OFS="\t" } $4 == "ERROR" || $4 == "WARNING" { print $1,$2,$3,$4 }' logs/events.log >deliver/alerts.tsv
    cut -f 3 deliver/alerts.tsv | LC_ALL=C sort | uniq -c | awk 'BEGIN { OFS="\t" } { print $2,$1 }' >deliver/summary.tsv
    awk -F '[|]' '$3 == "sshd" && $5 == "deny" { print $6 }' logs/events.log |
        sed -nE 's/^.*acct=([a-z0-9_-]+).*$/\1/p' | LC_ALL=C sort -u >deliver/ssh-denied.txt
    printf 'missing.log\n' >deliver/errors.txt
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 0 ]
    printf 'archive\n' >>deliver/ssh-denied.txt
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 1 ]
    [[ $output == *'KO  Contenu et ordre de ssh-denied.txt'* ]]
}

@test "P03 distingue l'archive correcte d'un flux bzip2 tronqué" {
    project=$repo/P03-backup-transfers
    bash "$project/scripts/setup.sh" "$work"
    [ -f "$work/source/conf/app.ini" ]
    [ ! -e "$work/deliver" ]
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 1 ]
    cd -- "$work"
    mkdir deliver restore received
    tar -czf deliver/case.tar.gz -C source .
    tar -cjf deliver/case.tar.bz2 -C source .
    tar -xzf deliver/case.tar.gz -C restore -- ./conf/app.ini
    cp -- "$project/fixtures/peer.txt" received/peer.txt
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 0 ]
    printf 'tronqué\n' >deliver/case.tar.bz2
    run bash "$project/scripts/validate.sh" "$work"
    [ "$status" -eq 1 ]
    [[ $output == *'KO  Archives gzip et bzip2 : membres et contenus bzip2'* ]]
}
