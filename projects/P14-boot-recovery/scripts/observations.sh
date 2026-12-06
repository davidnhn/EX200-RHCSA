#!/usr/bin/env bash
p14_has_parameter() {
    local line=$1 expected=$2 argument
    local -a arguments=()
    local key=${2%%=*} count=0 found=0
    read -r -a arguments <<<"$line"
    for argument in "${arguments[@]}"; do
        if [[ ${argument%%=*} == "$key" ]]; then
            ((count += 1))
            [[ $argument != "$expected" ]] || found=1
        fi
    done
    [[ $count == 1 && $found == 1 ]]
}
