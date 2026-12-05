#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"

[[ $# == 1 || ($# == 2 && $2 == --remote) ]] ||
    {
        lab_usage "$0 DOSSIER [--remote]"
        exit 2
    }
work=$(lab_workspace "$1") || exit "$?"

archive_matches() {
    local file=$1 compression=$2 listing member
    listing=$(LC_ALL=C tar "$compression" -tf "$file" | LC_ALL=C sort) || return 1
    [[ $listing == "$(cat "$project/tests/members.txt")" ]] || return 1
    while IFS= read -r member; do
        [[ $member == */ ]] && continue
        tar "$compression" -xOf "$file" -- "$member" |
            cmp -s -- - "$project/fixtures/input/source/$member" || return 1
    done <<<"$listing"
}

remote_matches() {
    local output digest
    # Le pair et la commande sont fixes. La clé du pair doit avoir été
    # confirmée depuis sa console et déposée dans ce known_hosts dédié.
    [[ -r $work/state/known_hosts && -r $HOME/.ssh/rhcsa_p03 ]] || return 1
    digest=$(sha256sum <"$work/deliver/case.tar.gz") || return 1
    output=$(ssh -F /dev/null -i "$HOME/.ssh/rhcsa_p03" -o BatchMode=yes -o IdentitiesOnly=yes \
        -o ConnectTimeout=5 -o HostKeyAlias=server02.lab.test \
        -o StrictHostKeyChecking=yes -o "UserKnownHostsFile=$work/state/known_hosts" \
        -o GlobalKnownHostsFile=/dev/null rhcsa-peer@10.200.10.12 \
        'sha256sum < "$HOME/inbox/case.tar.gz" && stat -c %a -- "$HOME/inbox/case.tar.gz"') || return 1
    [[ $output == "$digest"$'\n'600 ]]
}

lab_report_start
lab_expect 'Archives gzip et bzip2 : membres et contenus gzip' archive_matches "$work/deliver/case.tar.gz" -z
lab_expect 'Archives gzip et bzip2 : membres et contenus bzip2' archive_matches "$work/deliver/case.tar.bz2" -j
lab_expect 'Restauration sélective intacte' cmp -s "$work/restore/conf/app.ini" "$project/fixtures/input/source/conf/app.ini"
lab_expect 'Restauration limitée au fichier demandé' test ! -e "$work/restore/data"
lab_expect 'Retour SFTP conforme au témoin' cmp -s "$work/received/peer.txt" "$project/fixtures/peer.txt"
if [[ $# == 2 ]]; then
    lab_expect 'Dépôt SCP, intégrité, mode et clé du pair' remote_matches
else
    lab_log INFO 'Contrôles locaux. Ajouter --remote depuis server01 pour vérifier le dépôt SCP.'
fi
lab_report_end
