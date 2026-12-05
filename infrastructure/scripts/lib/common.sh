#!/usr/bin/env bash
# 1 échec, 2 usage, 3 garde ou prérequis, 4 validation incomplète.

lab_log() {
    printf '[%s] %s\n' "$1" "$2" >&2
}

lab_usage() {
    lab_log USAGE "$1"
    return 2
}
