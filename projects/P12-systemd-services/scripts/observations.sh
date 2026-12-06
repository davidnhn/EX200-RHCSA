#!/usr/bin/env bash
p12_connection_refused() {
    [[ $# == 3 ]] || return 2
    python3 "$1" "$2" "$3"
}

p12_restart_matches() {
    local old_pid=$1 old_count=$2 observed_pid=$3 observed_count=$4
    [[ $old_pid =~ ^[1-9][0-9]{0,8}$ && $observed_pid =~ ^[1-9][0-9]{0,8}$ &&
        $old_count =~ ^(0|[1-9][0-9]{0,8})$ && $observed_count =~ ^(0|[1-9][0-9]{0,8})$ ]] &&
        [[ $observed_pid != "$old_pid" ]] && ((observed_count > old_count))
}
