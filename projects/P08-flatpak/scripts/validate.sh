#!/usr/bin/env bash
set -euo pipefail
((EUID != 0)) || exit 3

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
# shellcheck source=/dev/null
source "$project/scripts/observations.sh"
[[ $# == 4 && $EUID != 0 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI guided|autonomous|challenge EMPREINTE_PUBLIQUE (compte ordinaire)"
    exit 2
}
public=$(lab_read_public_identity) || exit 3
[[ $public == "$1"$'\nserver01\n'"${2,,}" && $(systemd-detect-virt --vm) == oracle ]] &&
    grep -Eq '^ID="?rhel"?$' /etc/os-release &&
    grep -Eq '^VERSION_ID="?10([.]|"?$)' /etc/os-release || exit 3
case "$3" in
    guided)
        app=Inventory
        scope=--user
        other=--system
        version=1
        ;;
    autonomous)
        app=Checklist
        scope=--system
        other=--user
        version=2
        ;;
    challenge)
        app=Relay
        scope=--user
        other=--system
        version=2
        ;;
    *) exit 2 ;;
esac
approved=${4^^}
[[ $approved =~ ^[0-9A-F]{40}$ ]] || exit 2
appid=org.example.Ex200.$app
origin=ex200-flatpak
expected_url=http://10.200.10.10/lab/flatpak/v$version
installation=${XDG_DATA_HOME:-$HOME/.local/share}/flatpak/repo
[[ $scope != --system ]] || installation=/var/lib/flatpak/repo

remote_matches() {
    local records
    records=$(LC_ALL=C flatpak remotes "$scope" --columns=name,url,options) || return 1
    p08_remote_matches "$records" "$origin" "$expected_url"
}
key_matches() {
    # OSTree fournit la liste des clés distantes dans la portée sélectionnée.
    local listing
    listing=$(LC_ALL=C ostree --repo="$installation" remote gpg-list-keys "$origin") || return 1
    p08_key_listing_matches "$listing" "$approved"
}
deployment_matches() {
    local ref source series
    ref=$(flatpak info "$scope" --show-ref "$appid") || return 1
    source=$(flatpak info "$scope" --show-origin "$appid") || return 1
    series=$(flatpak info "$scope" --show-runtime "$appid") || return 1
    p08_deployment_matches "$ref" "$appid" "$source" "$series"
}
removed() {
    local observed alternate unwanted=org.example.Ex200.Checklist
    [[ $app == Inventory ]] || unwanted=org.example.Ex200.Inventory
    observed=$(flatpak list "$scope" --app --columns=application) || return 1
    alternate=$(flatpak list "$other" --app --columns=application) || return 1
    p08_absent "$observed" "$unwanted" && p08_absent "$alternate" "$appid"
}
runtime_available() {
    [[ $(flatpak info "$scope" --show-ref org.example.Ex200.Platform//1) == runtime/org.example.Ex200.Platform/x86_64/1 ]]
}
app_responds() {
    [[ $(timeout -k 2s 10s flatpak run "$scope" "$appid") == "EX200 $app $version" ]]
}
remote_catalog() {
    local apps runtimes
    apps=$(timeout 15s flatpak remote-ls "$scope" --app --columns=application "$origin") || return 1
    runtimes=$(timeout 15s flatpak remote-ls "$scope" --runtime --columns=ref "$origin") || return 1
    grep -Fxq -- "$appid" <<<"$apps" &&
        grep -Eq '^(runtime/)?org[.]example[.]Ex200[.]Platform/x86_64/1$' <<<"$runtimes"
}

lab_report_start
lab_expect P08-A01 'Dépôt attendu dans la bonne portée avec GPG' remote_matches
lab_expect P08-A02 'Empreinte publique du remote OSTree' key_matches
if remote_matches && key_matches; then
    lab_expect P08-A03 'Le dépôt fournit application et runtime' remote_catalog
else
    lab_not_tested P08-A03 'Catalogue omis tant que provenance et portée sont incorrectes'
fi
lab_expect P08-A04 'ID, branche, origine et runtime déployés' deployment_matches
lab_expect P08-A05 'Runtime local présent dans la portée' runtime_available
lab_expect P08-A06 'Lancement CLI donnant le résultat de la version prévue' app_responds
lab_expect P08-A07 'Désinstallation et absence de doublon dans la portée opposée' removed
lab_report_end
