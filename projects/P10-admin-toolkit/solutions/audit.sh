#!/usr/bin/env bash
# Contrat : 0 conforme, 1 dérive observée, 2 données ou observation inexploitables.
set -euo pipefail

fail() {
    printf 'ENV %s\n' "$1" >&2
    exit 2
}
[[ $# == 2 && -r $1 && -d $2 ]] || fail 'profil TSV et dossier de preuves requis'
dir=$2
tab=$'\t'
mapfile -t policy <"$1" || fail 'lecture politique'
[[ ${#policy[@]} == 1 ]] || fail 'profil : une seule ligne'
IFS=$'\t' read -r account unit package limit mount extra <<<"${policy[0]}"
[[ $account =~ ^rhcsa-[a-z][a-z0-9-]*$ && $unit =~ ^(sshd|chronyd|httpd)[.]service$ &&
    $package =~ ^[a-z][a-z0-9-]*$ && $limit =~ ^[0-9]{1,3}$ && -z $extra &&
    $mount =~ ^/(srv|home)?$ ]] || fail 'profil : valeur invalide'
[[ ${policy[0]} == "$account$tab$unit$tab$package$tab$limit$tab$mount" ]] || fail 'profil : cinq champs exacts requis'
((10#$limit <= 100)) || fail 'profil : seuil supérieur à 100'
status=0
# Le retour de getent est remis à la couche appelante, plutôt que masqué
# par une affectation locale ou par un filtre de texte.
entry=$(getent passwd "$account") || fail 'compte indisponible'
IFS=: read -r observed _ stored_uid _ <<<"$entry"
uid=$(id -u -- "$account") || fail 'id'
[[ $observed == "$account" && $uid =~ ^[0-9]+$ && $uid == "$stored_uid" ]] || fail 'UID ou annuaire incohérent'

state_code=0
state=$(systemctl is-active "$unit") || state_code=$?
case "$state_code:$state" in
    0:active) ;;
    3:inactive | 3:failed) status=1 ;;
    *) fail 'état systemd indisponible' ;;
esac
# Une colonne numérique choisie explicitement évite les espaces des chemins.
disk=$(df --output=pcent -- "$mount") || fail 'df'
mapfile -t cells <<<"$disk"
[[ ${#cells[@]} == 2 && ${cells[1]} =~ ^[[:space:]]*([0-9]{1,3})%$ ]] || fail 'format df'
used=${BASH_REMATCH[1]}
if ((10#$used > 10#$limit)); then status=1; fi

nevra=$(rpm -q --queryformat '%{VERSION}-%{RELEASE}.%{ARCH}\n' "$package") || fail 'rpm'
[[ $nevra =~ ^[0-9][a-zA-Z0-9._+~^-]*[.-][a-zA-Z0-9_]+$ ]] || fail 'format rpm'
file_mode=$(stat -c '%a' -- "$dir/audit.conf") || fail 'stat'
[[ $file_mode =~ ^[0-7]{3,4}$ ]] || fail 'format stat'
[[ $file_mode == 640 ]] || status=1
if grep -qxF -- 'enabled=yes' "$dir/audit.conf"; then
    config=enabled
else
    case $? in
        1)
            config=disabled
            status=1
            ;;
        *) fail 'lecture configuration' ;;
    esac
fi
# Awk retourne un total, y compris zéro, et signale une ligne mal formée.
errors=$(awk -F '[|]' 'NF != 2 || $1 !~ /^(INFO|ERROR|WARNING)$/ { bad=1 }
                        $1=="ERROR" { errors++ } END { if (bad) exit 2; print errors+0 }' "$dir/events.log") ||
    fail 'journal illisible ou mal formé'
peer=$(cat -- "$dir/peer.txt") || fail 'lecture témoin distant'
case "$peer" in ok) ;; unavailable) status=1 ;; *) fail 'format témoin distant' ;; esac

# N'émettre le TSV qu'une fois toutes les observations disponibles.
printf 'account\t%s:%s\nservice\t%s:%s\ndisk\t%s:%s%%\npackage\t%s:%s\n' \
    "$account" "$uid" "$unit" "$state" "$mount" "$used" "$package" "$nevra"
printf 'mode\t%s\nconfig\t%s\njournal\t%s\npeer\t%s\n' "$file_mode" "$config" "$errors" "$peer"
exit "$status"
