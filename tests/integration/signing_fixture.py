"""Exécute le GPG réel dans un espace de test réservé par Bats."""
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path


root = Path(__file__).resolve().parents[2]
bundle = runpy.run_path(str(root / "infrastructure/repositories/bundle.py"))


def invalid(operation, message):
    try:
        operation()
    except (ValueError, subprocess.CalledProcessError) as error:
        if message:
            assert message in str(error), error
    else:
        raise AssertionError("corruption acceptée")


with tempfile.TemporaryDirectory(prefix="ex200-gpg-") as directory:
    home = Path(directory) / "key"
    tree = Path(sys.argv[1]) / "bundle"
    tree.mkdir()
    content = tree / "fixture.txt"
    content.write_text("ex200\n", encoding="utf-8")
    try:
        fingerprint = bundle["new_key"](home)
        bundle["seal"](tree, home, fingerprint)
        bundle["verify"](tree, fingerprint)
        content.write_text("other\n", encoding="utf-8")
        invalid(lambda: bundle["verify"](tree, fingerprint), "différentes du manifeste")
        content.write_text("ex200\n", encoding="utf-8")
        invalid(lambda: bundle["verify"](tree, "0" * 40), "différente")
        control = tree / "SHA256SUMS.asc"
        control.write_text("signature invalide", encoding="utf-8")
        invalid(lambda: bundle["verify"](tree, fingerprint), "")
    finally:
        subprocess.run(["gpgconf", "--homedir", str(home), "--kill", "gpg-agent"], check=False)
print("PASS bundle / contre-tests")
