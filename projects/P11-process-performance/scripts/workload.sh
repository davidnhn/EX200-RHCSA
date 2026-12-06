#!/usr/bin/env bash
set -euo pipefail
((EUID != 0)) || exit 3

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
lib=$project/../../infrastructure/scripts/lib
# shellcheck source=/dev/null
source "$lib/operations.sh"
export LC_ALL=C

[[ $# -ge 5 ]] || {
    lab_usage "$0 LAB_ID UUID_DMI run|inspect|SIGNAL SCENARIO cpu|memory MARQUEUR [PID TICK]"
    exit 2
}
lab_ops_public_target "$1" server01 "$2" || exit "$?"
shift 2
case $1 in
    run | inspect | TERM | KILL | STOP | CONT | HUP) ;;
    *) exit 2 ;;
esac
exec python3 "$project/scripts/workload.py" "$@"
