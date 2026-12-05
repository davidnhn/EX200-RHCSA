#!/usr/bin/env bash
# Le format détaillé est contrôlé hors VM puis revalidé avec la CLI RHEL.
p08_remote_matches() {
    local output=$1 name=$2 expected_url=$3
    awk -v name="$name" -v url="$expected_url" '
        $1==name { count++; matched=($2==url && $0 !~ /(^|[ ,\t])(no-gpg-verify|disabled)([ ,\t]|$)/) }
        END { exit !(count==1 && matched) }' <<<"$output"
}

p08_deployment_matches() {
    [[ $1 == "app/$2/x86_64/stable" && $3 == ex200-flatpak &&
        $4 == org.example.Ex200.Platform/x86_64/1 ]]
}

p08_key_listing_matches() {
    # OSTree 2024.5 rend l'empreinte complète après « Key: ». Accepte
    # également le rendu explicite Fingerprint, en exigeant une seule clé.
    awk -v expected="$2" '
        /^Key:/ { keys++; key=toupper($2) }
        toupper($0) ~ /^[[:space:]]*(PRIMARY KEY )?FINGERPRINT[[:space:]]*:/ {
            line=$0; sub(/^[^:]*:[ \t]*/, "", line); gsub(/[ \t]/, "", line)
            fingerprints++; fingerprint=toupper(line)
        }
        END {
            exact=(key==expected || (length(key)>0 && length(key)<40))
            exit !((keys==1 && key==expected && fingerprints==0) ||
                   (keys<=1 && fingerprints==1 && fingerprint==expected && (keys==0 || exact)))
        }' <<<"$1"
}

p08_absent() {
    local observed=$1 app=$2
    ! grep -Fxq -- "$app" <<<"$observed"
}
