#!/usr/bin/env bash
# Le profil fournit ces variables aux points d'entrée.
# shellcheck disable=SC2034
p05_profile() {
    case "$1" in
        autonomous)
            top=/srv/rhcsa-collab
            team=$top/team
            drop=$top/drop
            handover=handover.txt
            file_mode=660
            dir_mode=2770
            ;;
        challenge)
            top=/srv/rhcsa-releases
            team=$top/qa
            drop=$top/outbox
            handover='rc notes.txt'
            file_mode=640
            dir_mode=2750
            ;;
        *) return 2 ;;
    esac
}
