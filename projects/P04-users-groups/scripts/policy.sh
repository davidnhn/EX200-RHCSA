#!/usr/bin/env bash
# Contrats purs utilisés aussi par les tests avec des observations de fixture.
p04_groups_match() {
    local actual expected
    actual=$(printf '%s\n' "$1" | tr ' ' '\n' | LC_ALL=C sort -u) || return 1
    shift
    expected=$(printf '%s\n' "$@" | LC_ALL=C sort -u) || return 1
    [[ -n $expected && $actual == "$expected" && $'\n'$actual$'\n' != *$'\nwheel\n'* ]]
}

p04_sudo_list_matches() {
    # Le format C impose une seule entrée effective et le tag NOPASSWD.
    local password=nopasswd
    [[ $# != 4 ]] || password=$4
    printf '%s\n' "$1" | awk -v user="$2" -v command="$3" -v password="$password" '
        index($0, "User " user " may run the following commands on ") == 1 && /:$/ {
            headers++; in_list=1; next
        }
        in_list && NF {
            entries++
            sub(/^[[:space:]]+/, "")
            sub(/[[:space:]]+$/, "")
            if ($0 == "(root) NOPASSWD: " command ||
                (password == "either" && ($0 == "(root) " command || $0 == "(root) PASSWD: " command))) valid++
        }
        END { exit !(headers == 1 && entries == 1 && valid == 1) }'
}

p04_password_dates_match() {
    # Lit une seule ligne shadow. Aucun champ du fichier ne sort de ce filtre.
    awk -F: -v minimum="$1" -v maximum="$2" -v warn="$3" -v inactivity="$4" -v expiry="$5" -v today="$6" '
        NF == 9 && $2 !~ /^([!*]|$)/ && $3 ~ /^[1-9][0-9]*$/ &&
        $3 <= today && $3 + maximum >= today &&
        $4 == minimum && $5 == maximum && $6 == warn && $8 == expiry && $8 > today &&
        ($7 == inactivity || (inactivity == -1 && $7 == "")) { valid++ }
        END { exit !(NR == 1 && valid == 1) }'
}
