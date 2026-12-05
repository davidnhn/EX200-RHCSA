#!/usr/bin/env bats

@test "T-BUNDLE-SIGN : un manifeste signé détecte contenu et signataire modifiés" {
    repo=$(cd -- "$BATS_TEST_DIRNAME/../.." && pwd -P)
    run python3 "$repo/tests/integration/signing_fixture.py" "$BATS_TEST_TMPDIR"
    [ "$status" -eq 0 ]
    [[ $output == *'PASS bundle / contre-tests'* ]]
}
