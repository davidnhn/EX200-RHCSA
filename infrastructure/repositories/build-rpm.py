#!/usr/bin/env python3
"""Construit trois dépôts RPM signés à partir de sources de lab originales."""
import shutil
import sys
from pathlib import Path

from bundle import cli, must, run, sign

VARIANTS = ("alpha", "bravo", "charlie")
SPEC = Path(__file__).with_name("rpm") / "package.spec.in"


def build(root, scratch, home, fingerprint):
    """Construit les paquets de base, les mises à jour et un dépôt incomplet signé."""
    top = scratch / "rpmbuild"
    top.mkdir()
    (top / "SOURCES").mkdir()
    shutil.copyfile(Path(__file__).with_name("LICENSE-fixtures.txt"), top / "SOURCES/EX200-LICENSE.txt")
    packages = root / "packages"
    packages.mkdir()
    sources = root / "rpm"
    for channel in ("base", "updates", "missing-dependency"):
        (sources / channel).mkdir(parents=True)
    spec = top / "fixture.spec"
    template = SPEC.read_text(encoding="utf-8")
    gpg_executable = shutil.which("gpg")
    must(gpg_executable, "Client gpg introuvable")
    for variant in VARIANTS:
        for component, version in (("common", "1.0"), ("agent", "1.0"), ("obsolete", "1.0"),
                                   ("common", "2.0"), ("agent", "2.0")):
            name = f"ex200-{variant}-{component}"
            dependency = (f"Requires: ex200-{variant}-common = 0:{version}-1" if component == "agent" else "")
            spec.write_text(template.replace("@NAME@", name).replace("@VERSION@", version)
                            .replace("@REQUIRES@", dependency), encoding="utf-8")
            run("rpmbuild", "-bb", "--define", f"_topdir {top}", str(spec))
            pkg = top / "RPMS" / "noarch" / f"{name}-{version}-1.noarch.rpm"
            must(pkg.is_file(), f"Paquet attendu absent : {pkg.name}")
            run("rpmsign", "--addsign", "--define", f"__gpg {gpg_executable}", "--define", f"_gpg_name {fingerprint}",
                "--define", f"_gpg_path {home}", str(pkg))
            shutil.copyfile(pkg, packages / pkg.name)
            channel = "base" if version == "1.0" else "updates"
            shutil.copyfile(pkg, sources / channel / pkg.name)
            if component == "agent" and version == "2.0":
                shutil.copyfile(pkg, sources / "missing-dependency" / pkg.name)
    for directory in sorted(sources.iterdir()):
        run("createrepo_c", str(directory))
        sign(home, fingerprint, directory / "repodata/repomd.xml")


if __name__ == "__main__":
    sys.exit(cli(build))
