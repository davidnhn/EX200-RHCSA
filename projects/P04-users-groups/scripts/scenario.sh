#!/usr/bin/env bash
# Variables lues par setup.sh et validate.sh après chargement du profil.
# shellcheck disable=SC2034
p04_profile() {
    case "$1" in
        autonomous)
            team=rhcsa-ops
            ledger=rhcsa-audit
            team_gid=45200
            ledger_gid=45201
            operator=rhcsa-analyst
            service=rhcsa-batch
            outsider=rhcsa-outsider
            reviewer=rhcsa-review
            operator_uid=45210
            service_uid=45211
            outsider_uid=45212
            reviewer_uid=45213
            description='Analyste exploitation'
            unit=sshd.service
            alternative=crond.service
            policy=/etc/sudoers.d/rhcsa-ops
            minimum=1
            maximum=45
            warn=7
            inactivity=-1
            expiry=2099-12-31
            ;;
        challenge)
            team=rhcsa-duty
            ledger=rhcsa-log
            team_gid=45300
            ledger_gid=45301
            operator=rhcsa-lead
            service=rhcsa-agent
            outsider=rhcsa-guest
            reviewer=rhcsa-auditor
            operator_uid=45310
            service_uid=45311
            outsider_uid=45312
            reviewer_uid=45313
            description='Coordination astreinte'
            unit=multi-user.target
            alternative=sshd.service
            policy=/etc/sudoers.d/rhcsa-duty
            minimum=2
            maximum=30
            warn=5
            inactivity=14
            expiry=2098-06-30
            ;;
        *) return 2 ;;
    esac
}
