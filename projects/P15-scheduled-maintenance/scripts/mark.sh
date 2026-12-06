#!/usr/bin/env bash
set -euo pipefail
[[ $# == 3 && $EUID != 0 && $3 =~ ^[0-9a-f]{16}$ ]] || exit 2
case $1 in guided | autonomous | challenge) ;; *) exit 2 ;; esac
case $2 in at | cron | timer) ;; *) exit 2 ;; esac
# Une commande par déclenchement. L'heure et le boot proviennent de l'invité.
# Le répertoire est réservé au compte de service et préparé manuellement.
printf '%s\t%s\t%s\t%s\n' "$(/usr/bin/date +%s)" "$(</proc/sys/kernel/random/boot_id)" "$2" "$3" \
    >>"/var/lib/ex200-p15/$1/$2.tsv"
