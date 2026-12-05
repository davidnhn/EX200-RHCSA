#!/usr/bin/env bash
# Contrats séparés des commandes RPM afin de tester les sorties de fixture.
lab_rpm_record_matches() {
    [[ $1 == "$2|0|$3|1|noarch" ]]
}

lab_rpm_absent() {
    local installed=$1 name=$2
    [[ -n $installed && $'\n'$installed$'\n' != *$'\n'"$name"$'\n'* ]]
}

lab_rpm_integrity_matches() {
    [[ -f $1 && ! -s $1 ]]
}

lab_rpm_requirement_matches() {
    # RPM peut omettre l'epoch 0 dans le rendu textuel de dépendance.
    local text=$1 name=$2 version=$3
    [[ $'\n'$text$'\n' == *$'\n'"$name = $version-1"$'\n'* ||
        $'\n'$text$'\n' == *$'\n'"$name = 0:$version-1"$'\n'* ]]
}
