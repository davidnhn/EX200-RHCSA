#!/usr/bin/env bats

setup() {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
}

@test "T-P21-NETWORK : vérifie profil, adresses, passerelle et masque NSS" {
    python3 "$BATS_TEST_DIRNAME/lot06_cases.py" network
}

@test "T-P22-POLICY : exige autorisation et absence de règle étrangère dans les deux familles" {
    python3 "$BATS_TEST_DIRNAME/lot06_cases.py" firewall
}

@test "T-P22-SSH : refuse un pin, une adresse ou un enregistrement supplémentaire" {
    python3 "$BATS_TEST_DIRNAME/lot06_cases.py" pin
}

@test "T-SELINUX-OBS : distingue domaine, type, port et déclaration au boot" {
    python3 "$BATS_TEST_DIRNAME/lot06_cases.py" selinux
}

@test "T-P24-HTTP : réponses et refus contrôlés avec une vraie connexion HTTP locale" {
    python3 "$BATS_TEST_DIRNAME/lot06_cases.py" http
}

@test "T-STORAGE-UNIQUENESS : UUID et labels dupliqués, fstab étranger absent ou modifié" {
    python3 "$BATS_TEST_DIRNAME/lot06_cases.py" storage
}

@test "T-NFS-SESSION : refus de carte concurrente, lien symbolique et preuve de boot divergente" {
    python3 "$BATS_TEST_DIRNAME/lot06_cases.py" nfs
}

@test "T-LOT06-GUARDS : validateurs et injection refusés hors VM et copie root non approuvée" {
    for name in P21-network-configuration P22-ssh-firewall P24-selinux-web-server P25-incident-response; do
        run bash "$repo/projects/$name/scripts/validate.sh" ex200-test-denied server02 08000000-0000-4000-8000-000000000001 guided
        [ "$status" -eq 3 ]
    done
    run bash "$repo/projects/P23-selinux-fundamentals/scripts/validate.sh" ex200-test-denied 08000000-0000-4000-8000-000000000001 guided
    [ "$status" -eq 3 ]
    run bash "$repo/projects/P25-incident-response/scripts/inject-fault.sh" ex200-test-denied 08000000-0000-4000-8000-000000000001 --apply
    [ "$status" -eq 3 ]
    # shellcheck source=/dev/null
    source "$repo/infrastructure/scripts/lib/trusted-root.sh"
    run lab_require_trusted_code "$repo"
    [ "$status" -eq 3 ]
}
