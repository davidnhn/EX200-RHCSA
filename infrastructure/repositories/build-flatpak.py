#!/usr/bin/env python3
"""Exporte un runtime minimal et trois applications CLI Flatpak signées."""
import os
import shutil
import sys
from pathlib import Path

from bundle import cli, must, run

PLATFORM = "org.example.Ex200.Platform"
ARCH = "x86_64"
BRANCH = "stable"
APPS = ("Inventory", "Checklist", "Relay")
SOURCE = Path(__file__).with_name("flatpak") / "print.S"
LICENSE = Path(__file__).with_name("LICENSE-fixtures.txt")


def binary(path, message):
    path.parent.mkdir(parents=True)
    run("cc", "-nostdlib", "-static", "-Wl,--build-id=none",
        f'-DMESSAGE="{message}\\n"', str(SOURCE), "-o", str(path))


def install_license(tree):
    directory = tree / "share/licenses/ex200"
    directory.mkdir(parents=True)
    shutil.copyfile(LICENSE, directory / "LICENSE")


def export(repo, builddir, branch, signature, runtime=False):
    mode = ["--runtime"] if runtime else []
    run("flatpak", "build-export", *mode, *signature, "--no-update-summary",
        "--arch=x86_64", str(repo), str(builddir), branch)


def build(root, scratch, home, fingerprint):
    """Prépare deux versions et un dépôt volontairement privé du runtime."""
    must(os.uname().machine == ARCH, "Le runtime original du lab cible linux/x86_64")
    remotes = root / "flatpak"
    remotes.mkdir()
    base, updates, incomplete = (remotes / channel for channel in ("v1", "v2", "missing-runtime"))
    signature = ["--gpg-sign=" + fingerprint, "--gpg-homedir=" + str(home)]
    platform_ref = f"{PLATFORM}/{ARCH}/1"
    platform = scratch / "platform"
    binary(platform / "usr/bin/ex200-runtime-info", "EX200 runtime 1")
    install_license(platform / "usr")
    # build-export attend files/ même lorsque --runtime sélectionne usr/.
    (platform / "files").mkdir()
    (platform / "metadata").write_text(f"[Runtime]\nname={PLATFORM}\nruntime={platform_ref}\nsdk={platform_ref}\n", encoding="utf-8")
    export(base, platform, "1", signature, runtime=True)
    for version in (1, 2):
        for suffix in APPS:
            app = f"org.example.Ex200.{suffix}"
            builddir = scratch / f"{suffix}-{version}"
            binary(builddir / "files/bin/ex200-demo", f"EX200 {suffix} {version}")
            install_license(builddir / "files")
            # Une application CLI possède un export vide, sans lanceur graphique.
            (builddir / "export").mkdir()
            (builddir / "metadata").write_text(
                f"[Application]\nname={app}\nruntime={platform_ref}\nsdk={platform_ref}\ncommand=ex200-demo\n",
                encoding="utf-8")
            repo = base if version == 1 else updates
            export(repo, builddir, BRANCH, signature)
            if version == 2:
                export(incomplete, builddir, BRANCH, signature)
        if version == 1:
            shutil.copytree(base, updates, symlinks=True)
    for repo in (base, updates, incomplete):
        run("flatpak", "build-update-repo", *signature, str(repo))


if __name__ == "__main__":
    sys.exit(cli(build))
