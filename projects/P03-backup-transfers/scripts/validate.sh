#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/workspace.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
# shellcheck source=/dev/null
source "$project/scripts/remote.sh"

[[ $# == 1 || ($# == 5 && $2 == --remote) ]] ||
    {
        lab_usage "$0 NOM_WORKSPACE [--remote LAB_ID UUID_DMI_PAIR EMPREINTE_ED25519_SHA256]"
        exit 2
    }
lab_open_workspace "$project" "$1" || {
    lab_log REFUS 'Workspace P03 privé et identifié requis'
    exit 3
}
input=$project/fixtures/input
expected=$project/tests
selection=conf/app.ini
peer=$project/fixtures/peer.txt
case $SCENARIO in
    autonomous) selection='conf/backend.ini' ;;
    challenge) selection='conf/relay [final].ini' ;;
esac
if [[ $SCENARIO != guided ]]; then
    input=$project/fixtures/$SCENARIO
    expected=$expected/$SCENARIO
    peer=$project/fixtures/peer-$SCENARIO.txt
fi

archive_matches() {
    local file=$1 compression=$2 listing member
    lab_regular_artifact "$WORK" "$file" || return 1
    listing=$(LC_ALL=C tar "$compression" -tf "$WORK/$file" | LC_ALL=C sort) || return 1
    [[ $listing == "$(<"$expected/members.txt")" ]] || return 1
    while IFS= read -r member; do
        [[ $member == */ ]] && continue
        tar "$compression" -xOf "$WORK/$file" -- "$member" |
            cmp -s -- - "$input/source/$member" || return 1
    done <<<"$listing"
}

only_selection() {
    lab_plain_path "$WORK" restore && [[ $(find "$WORK/restore" -mindepth 1 ! -type d -printf '%P\n') == "$selection" ]]
}

approved_key() {
    lab_regular_artifact "$WORK" state/known_hosts && p03_pin_matches "$WORK/state/known_hosts" "$1"
}

remote_matches() (
    local lab=$1 dmi=$2 fingerprint=$3 output digest source pinned
    [[ $lab =~ ^[[:alnum:]][[:alnum:]_-]{11,63}$ &&
        $dmi =~ ^[[:xdigit:]]{8}(-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}$ ]] || return 1
    source=$(lab_read_public_identity) || return 1
    [[ $source == "$lab"$'\nserver01\n'* && ${source##*$'\n'} != "${dmi,,}" ]] || return 1
    lab_regular_artifact "$WORK" state/known_hosts && lab_regular_artifact "$WORK" deliver/case.tar.gz || return 1
    [[ -r $HOME/.ssh/rhcsa_p03 ]] || return 1
    # La connexion utilise exactement la copie vérifiée par ssh-keygen, même
    # si l'apprenant remplace entre-temps le fichier du workspace.
    pinned=$(mktemp --tmpdir=/tmp rhcsa-p03.XXXXXXXX) || return 1
    trap 'unlink -- "$pinned" || exit 1' EXIT
    trap 'exit 1' HUP INT TERM
    cat -- "$WORK/state/known_hosts" >"$pinned" && p03_pin_matches "$pinned" "$fingerprint" || return 1
    digest=$(sha256sum <"$WORK/deliver/case.tar.gz") || return 1
    # Une seule clé approuvée, un pair IPv4 fixe et aucune configuration cliente implicite.
    # Les expansions du dernier argument s'exécutent sur le pair.
    # shellcheck disable=SC2016
    output=$(timeout 15s ssh -F /dev/null -i "$HOME/.ssh/rhcsa_p03" -o BatchMode=yes -o IdentitiesOnly=yes \
        -o ConnectTimeout=5 -o HostKeyAlias=server02.lab.test -o HostKeyAlgorithms=ssh-ed25519 \
        -o StrictHostKeyChecking=yes -o "UserKnownHostsFile=$pinned" \
        -o GlobalKnownHostsFile=/dev/null rhcsa-peer@10.200.10.12 \
        'p="$HOME/inbox/case.tar.gz"; test ! -L /etc/rhcsa-lab-public-id &&
        test "$(stat -c "%u:%a" /etc/rhcsa-lab-public-id)" = 0:644 &&
        test -f "$p" && test ! -L "$p" &&
        cat /etc/rhcsa-lab-public-id && hostname -f && id -un &&
        sha256sum < "$p" && stat -c "%U %a" -- "$p"') || return 1
    p03_peer_matches "$output" "$lab" "$dmi" "$digest"
)

lab_report_start
lab_expect P03-A01 'Membres et contenus gzip' archive_matches deliver/case.tar.gz -z
lab_expect P03-A02 'Membres et contenus bzip2' archive_matches deliver/case.tar.bz2 -j
lab_expect P03-A03 'Restauration sélective intacte' lab_compare_artifact "$WORK" "restore/$selection" "$input/source/$selection"
lab_expect P03-A04 'Un seul membre restauré' only_selection
if [[ $# == 5 ]]; then
    lab_expect P03-A05 'Empreinte Ed25519 approuvée' approved_key "$5"
    lab_expect P03-A06 'Pair, identité, intégrité, propriétaire et mode du dépôt' remote_matches "$3" "$4" "$5"
    lab_expect P03-A07 'Témoin reçu conforme' lab_compare_artifact "$WORK" received/peer.txt "$peer"
else
    lab_not_tested P03-A05 'Empreinte Ed25519 non contrôlée'
    lab_not_tested P03-A06 'Session SSH et dépôt distant non contrôlés'
    lab_not_tested P03-A07 'Réception distante non contrôlée'
fi
lab_report_end
