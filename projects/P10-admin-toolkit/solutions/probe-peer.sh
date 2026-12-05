#!/usr/bin/env bash
# Exemple de capture explicite, exécutée depuis le laboratoire d'exercice.
set -euo pipefail

lib=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../../infrastructure/scripts/lib" && pwd -P)
# shellcheck source=/dev/null
source "$lib/environment.sh"
[[ $# == 2 && $EUID != 0 && $1 =~ ^[a-zA-Z0-9][a-zA-Z0-9_-]{11,63}$ &&
    $2 =~ ^[[:xdigit:]]{8}(-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}$ ]] || exit 3
marker=$(lab_read_public_identity) || exit 3
[[ $marker == "$1"$'\nserver01\n'"${2,,}" ]] || exit 3
if curl --noproxy '*' --fail --silent --show-error --connect-timeout 2 --max-time 3 \
    http://10.200.10.10/lab/welcome.txt >/dev/null; then
    printf 'ok\n'
else
    printf 'unavailable\n'
    exit 1
fi
