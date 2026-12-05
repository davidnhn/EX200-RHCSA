#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/common.sh"
# shellcheck source=/dev/null
source "$lib/assertions.sh"
# shellcheck source=/dev/null
source "$lib/environment.sh"
[[ $# == 2 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI"
    exit 2
}
lab_require_target "$1" server01 "$2" || exit "$?"
top=/srv/rhcsa-collab

mode_is() {
    [[ ! -L $1 ]] && [[ $(stat -c '%a:%U:%G' -- "$1" 2>/dev/null) == "$2" ]]
}

can_read() {
    runuser -u "$1" -- test -f "$2" && runuser -u "$1" -- head -c 1 -- "$2" >/dev/null
}

cannot_read() {
    local code=0
    runuser -u "$1" -- test -r "$2" || code=$?
    [[ $code == 1 ]]
}

login_umask() {
    [[ $(runuser -l "$1" -c 'umask') == 0007 ]]
}

new_object() {
    # Sonde bornée : l'analyste crée un dossier jetable. Le relecteur tente
    # uniquement de retirer l'objet de sonde. L'analyste termine le nettoyage.
    local directory=$1 sticky=$2 probe group code=0
    [[ -d $directory && ! -L $directory && ! -L $top ]] || return 1
    probe=$(runuser -u rhcsa-analyst -- mktemp -d -- "$directory/.rhcsa-probe.XXXXXXXX") || return 1
    group=$(stat -c %G -- "$probe") || group=''
    if [[ $sticky == yes ]]; then
        runuser -u rhcsa-review -- rmdir -- "$probe" 2>/dev/null || code=$?
    fi
    if [[ -d $probe ]]; then
        runuser -u rhcsa-analyst -- rmdir -- "$probe" || return 1
    fi
    [[ $group == rhcsa-ops ]] && { [[ $sticky == no ]] || [[ $code == 1 ]]; }
}

lab_report_start
lab_expect 'Parent accessible avec propriétaire et mode attendus' mode_is "$top" 755:root:root
lab_expect 'Répertoire équipe avec SGID et groupe attendu' mode_is "$top/team" 2770:root:rhcsa-ops
lab_expect 'Dépôt avec SGID et sticky bit' mode_is "$top/drop" 3770:root:rhcsa-ops
lab_expect 'Document commun modifiable par le groupe' mode_is "$top/team/handover.txt" 660:rhcsa-analyst:rhcsa-ops
lab_expect 'Document de passation non vide' test -s "$top/team/handover.txt"
lab_expect "L'analyste lit le document" can_read rhcsa-analyst "$top/team/handover.txt"
lab_expect 'Le relecteur lit le document' can_read rhcsa-review "$top/team/handover.txt"
lab_expect 'Le relecteur peut écrire' runuser -u rhcsa-review -- test -w "$top/team/handover.txt"
lab_expect "L'extérieur ne peut pas lire" cannot_read rhcsa-outsider "$top/team/handover.txt"
lab_expect "Masque 0007 pour l'analyste en session neuve" login_umask rhcsa-analyst
lab_expect 'Masque 0007 pour le relecteur en session neuve' login_umask rhcsa-review
lab_expect 'Groupe hérité à la création' new_object "$top/team" no
lab_expect 'Propriétaire tiers protégé par le sticky bit' new_object "$top/drop" yes
lab_report_end
