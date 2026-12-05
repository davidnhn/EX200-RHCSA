#!/usr/bin/env python3
"""Manifeste OpenPGP et intégrité des dépôts pédagogiques exportables."""

import argparse
import hashlib
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

CONTROL = {"SHA256SUMS", "SHA256SUMS.asc"}
KEY = "public.asc"


def must(condition, reason):
    if not condition:
        raise ValueError(reason)


def run(*arguments):
    # Les chemins et les options sont transmis directement, sans interprétation par un shell.
    return subprocess.run(arguments, check=True, capture_output=True, timeout=180, env={**os.environ, "LC_ALL": "C"}).stdout


def gpg(home, *args):
    return run("gpg", "--no-options", "--batch", "--homedir", str(home), "--no-auto-key-retrieve", *args)


def fingerprint_records(output):
    keys = []
    waiting = False
    for line in output.decode("utf-8").splitlines():
        fields = line.split(":")
        if fields[0] in {"pub", "sec"}:
            waiting = True
        elif fields[0] == "fpr" and waiting:
            keys.append(fields[9])
            waiting = False
    return keys


def new_key(home):
    home.mkdir(mode=0o700)
    gpg(home, "--pinentry-mode", "loopback", "--passphrase", "",
        "--quick-generate-key", "EX200 fixture <repo@example.invalid>", "rsa3072", "sign", "0")
    keys = fingerprint_records(gpg(home, "--with-colons", "--list-secret-keys"))
    must(len(keys) == 1, "Identité de signature de lab ambiguë")
    return keys[0]


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inventory(root):
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        mode = path.lstat().st_mode
        must("\n" not in relative and "\r" not in relative and "\\" not in relative,
             "Nom de fichier incompatible avec le manifeste")
        must(stat.S_ISREG(mode) or stat.S_ISDIR(mode), f"Objet spécial ou lien interdit : {relative}")
        if stat.S_ISREG(mode) and relative not in CONTROL:
            yield relative, sha256(path)


def sign(home, fingerprint, path):
    gpg(home, "--local-user", fingerprint, "--armor", "--detach-sign", "--", str(path))


def seal(root, home, fingerprint):
    (root / KEY).write_bytes(gpg(home, "--armor", "--export", fingerprint))
    manifest = "".join(f"{digest}  {name}\n" for name, digest in inventory(root))
    (root / "SHA256SUMS").write_text(manifest, encoding="utf-8")
    sign(home, fingerprint, root / "SHA256SUMS")


def verify(root, expected):
    expected = expected.upper()
    must(re.fullmatch(r"[A-F0-9]{40}", expected), "Empreinte primaire OpenPGP approuvée requise")
    root = root.resolve(strict=True)
    for name in (*CONTROL, KEY):
        path = root / name
        must(path.is_file() and not path.is_symlink(), f"Fichier de confiance absent ou redirigé : {name}")
    with tempfile.TemporaryDirectory(prefix="ex200-verify-") as directory:
        home = Path(directory)
        keys = fingerprint_records(gpg(home, "--with-colons", "--show-keys", "--", str(root / KEY)))
        must(keys == [expected], "Empreinte de la clé différente de l’empreinte approuvée")
        gpg(home, "--import", "--", str(root / KEY))
        status = gpg(home, "--status-fd", "1", "--verify", str(root / "SHA256SUMS.asc"), str(root / "SHA256SUMS"))
        proofs = [line.split()[2:] for line in status.decode().splitlines() if line.startswith("[GNUPG:] VALIDSIG ")]
        must(len(proofs) == 1 and proofs[0][-1] == expected, "Signataire du manifeste inattendu")
    actual = "".join(f"{digest}  {name}\n" for name, digest in inventory(root))
    must(actual == (root / "SHA256SUMS").read_text(encoding="utf-8"),
         "Empreintes ou liste des contenus différentes du manifeste signé")


def build_bundle(destination, builder):
    must(hasattr(os, "geteuid") and os.geteuid() != 0, "La construction exige un compte ordinaire Linux")
    destination = destination.absolute()
    parent = destination.parent.resolve(strict=True)
    must(parent == destination.parent and parent.stat().st_uid == os.geteuid()
         and not parent.stat().st_mode & 0o022, "Choisir un parent privé maîtrisé et sans lien")
    # Réserver la destination sans écraser d'artefact existant. En cas d'échec,
    # seul le répertoire vide réservé par cette exécution est retiré.
    destination.mkdir(mode=0o700)
    try:
        with tempfile.TemporaryDirectory(dir=parent, prefix=".ex200-build-") as directory:
            scratch = Path(directory)
            home = scratch / "gnupg"
            fingerprint = new_key(home)
            staged = scratch / "bundle"
            staged.mkdir()
            builder(staged, scratch, home, fingerprint)
            shutil.copyfile(Path(__file__).with_name("LICENSE-fixtures.txt"), staged / "LICENSE-fixtures.txt")
            seal(staged, home, fingerprint)
            verify(staged, fingerprint)
            staged.rename(destination / "bundle")
    except BaseException:
        if not (destination / "bundle").exists():
            destination.rmdir()
        raise
    print(f"PASS bundle {destination / 'bundle'}")
    print(f"Empreinte publique à enregistrer par un canal indépendant : {fingerprint}")


def cli(builder):
    parser = argparse.ArgumentParser(description=builder.__doc__)
    parser.add_argument("destination", type=Path, help="Nouveau dossier sous un parent privé existant.")
    args = parser.parse_args()
    return guarded(lambda: build_bundle(args.destination, builder))


def guarded(action):
    try:
        action()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        detail = getattr(error, "stderr", None) or getattr(error, "stdout", None)
        print(f"FAIL {error}", file=sys.stderr)
        if detail:
            print(detail.decode("utf-8", errors="replace").strip(), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("fingerprint")
    opts = parser.parse_args()
    sys.exit(guarded(lambda: (verify(opts.bundle, opts.fingerprint), print("PASS bundle signé et intègre"))))
