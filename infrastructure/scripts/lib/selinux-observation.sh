#!/usr/bin/env bash
lab_selinux_boot() {
    python3 "${BASH_SOURCE[0]%/*}/selinux-state.py" boot
}

lab_selinux_type() {
    local expected=$1
    shift
    "$@" | python3 "${BASH_SOURCE[0]%/*}/selinux-state.py" type "$expected"
}

lab_httpd_domain() {
    local pid
    pid=$(systemctl show -p MainPID --value httpd.service) || return 1
    [[ $pid =~ ^[1-9][0-9]*$ ]] &&
        lab_selinux_type httpd_t cat -- "/proc/$pid/attr/current"
}

lab_httpd_content() {
    local pathname=$1
    [[ -f $pathname && ! -L $pathname ]] &&
        lab_selinux_type httpd_sys_content_t stat -c '%C' -- "$pathname" &&
        matchpathcon -V "$pathname"
}
