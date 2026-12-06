#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(/usr/bin/dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
lib=$course/infrastructure/scripts/lib
if ((EUID == 0)); then
    [[ $course == /usr/local/libexec/ex200/course ]] || exit 3
    # shellcheck source=/dev/null
    source "$lib/trusted-root.sh"
    lab_require_trusted_code "$course" || exit 3
fi
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"

[[ $# == 4 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI guided|autonomous|challenge EMPREINTE_PUBLIQUE"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
case "$3" in
    guided)
        variant=alpha
        expected=1.0
        ;;
    autonomous)
        variant=bravo
        expected=2.0
        ;;
    challenge)
        variant=charlie
        expected=2.0
        ;;
    *) exit 2 ;;
esac
scenario=$3
approved=${4^^}
[[ $approved =~ ^[0-9A-F]{40}$ ]] || exit 2
configuration=/etc/yum.repos.d/ex200-rpm.repo
key=/etc/pki/rpm-gpg/RPM-GPG-KEY-ex200
[[ -f $configuration && ! -L $configuration && $(stat -c '%u:%a' -- "$configuration") == 0:644 ]] || {
    lab_report_start
    lab_expect P07-A01 'Fichier de dépôt explicite détenu par root et mode 0644' false
    lab_report_end
    exit 1
}

key_matches() (
    local stage records
    [[ -f $key && ! -L $key && $(stat -c '%u:%a' -- "$key") == 0:644 ]] || return 1
    stage=$(mktemp -d -- /tmp/ex200-key.XXXXXXXX) || return 1
    trap 'rm -f -- "$stage"/{pubring.kbx,pubring.kbx~,trustdb.gpg}; rmdir -- "$stage" || exit 1' EXIT
    records=$(gpg --no-options --batch --homedir "$stage" --with-colons --show-keys -- "$key") || return 1
    awk -F: -v expected="$approved" '
        $1=="pub" { primaries++; primary=1 }
        $1=="fpr" && primary { fingerprints++; same=($10==expected); primary=0 }
        END { exit !(primaries==1 && fingerprints==1 && same) }' <<<"$records"
)
installed() {
    [[ $(rpm -q --queryformat '%{VERSION}-%{RELEASE}\n' "ex200-$variant-agent") == "$expected-1" ]]
}

lab_report_start
lab_expect P07-A01 'Configuration, URL et contrôles GPG requis' python3 "$project/scripts/repo-policy.py" parse "$configuration" "$scenario"
lab_expect P07-A02 'Clé publique conforme à la référence approuvée' key_matches
if key_matches; then
    lab_expect P07-A03 'Les deux dépôts répondent depuis un cache vierge' python3 "$project/scripts/repo-policy.py" probe "$configuration" "$scenario"
else
    lab_not_tested P07-A03 'Sonde annulée car la clé attendue est absente ou différente'
fi
lab_expect P07-A04 'Version installée effectivement observable' installed
lab_not_tested P07-M02 'Provenance historique des transactions, DVD et CDN à observer séparément'
lab_report_end
