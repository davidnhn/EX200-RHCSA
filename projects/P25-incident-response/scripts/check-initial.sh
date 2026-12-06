#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(/usr/bin/dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
course=$(cd -- "$project/../.." && pwd -P)
lib=$course/infrastructure/scripts/lib
[[ $EUID == 0 && $course == /usr/local/libexec/ex200/course ]] || exit 3
# shellcheck source=/dev/null
source "$lib/trusted-root.sh"
lab_require_trusted_code "$course" || exit 3
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C

[[ $# == 3 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI guided|autonomous|challenge"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
lab_ops_scenario "$3" || exit "$?"

wrong_context() {
    local file="/srv/ex200-p24-$1/probe.txt"
    [[ -f $file && ! -L $file ]] && runuser -u apache -- test -r "$file" &&
        [[ $(matchpathcon -n "$file") == *:httpd_sys_content_t:* ]] &&
        [[ $(stat -c '%C' -- "$file") == *:user_home_t:* ]]
}
lab_report_start
lab_expect P25-I00 'SELinux enforcing' lab_ops_enforcing
case $3 in
    guided)
        unit=ex200-p12-http@guided.service
        lab_expect P25-I01 'Instance arrêtée et activation préservée' test "$(systemctl show -p ActiveState -p UnitFileState --value "$unit" | sort | paste -sd:)" = enabled:inactive
        lab_expect P25-I02 'Version 1.0 de départ du paquet alpha' test "$(rpm -q --qf '%{VERSION}-%{RELEASE}' ex200-alpha-agent)" = 1.0-1
        ;;
    autonomous)
        lab_expect P25-I03 'Témoin Apache lisible en Unix et désaccord de contexte' wrong_context autonomous
        lab_expect P25-I04 'Paquet bravo conservé' rpm -q ex200-bravo-agent
        ;;
    challenge)
        lab_expect P25-I05 'Témoin Apache lisible en Unix et désaccord de contexte' wrong_context challenge
        lab_expect P25-I06 'Timer borné installé mais arrêté' test "$(systemctl show -p LoadState -p ActiveState --value "ex200-p15-challenge.timer" | sort | paste -sd:)" = inactive:loaded
        lab_expect P25-I07 'Paquet charlie conservé' rpm -q ex200-charlie-agent
        ;;
esac
lab_not_tested P25-I08 'Pairs, inventaire et retour à froid à attester par le préparateur'
lab_report_end
