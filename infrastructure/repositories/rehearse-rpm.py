"""Recette RPM dans deux installroots distincts et sans dépôt externe."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from bundle import guarded, must, verify


def rehearse(identity, dmi, source, fingerprint):
    course = Path(__file__).resolve().parents[2]
    must(os.geteuid() == 0 and course == Path("/usr/local/libexec/ex200/course"), "Copie privilégiée approuvée requise")
    lib = course / "infrastructure/scripts/lib"
    subprocess.run(
        ["/usr/bin/bash", "-c", 'source "$1"; source "$2"; source "$3"; lab_require_trusted_code "$4" && lab_require_target "$5" server01 "$6"',
         "bash", str(lib / "trusted-root.sh"), str(lib / "common.sh"), str(lib / "environment.sh"),
         str(course), identity, dmi], check=True, timeout=15, env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"})
    source = Path(source).resolve(strict=True)
    verify(source, fingerprint)
    with tempfile.TemporaryDirectory(prefix="ex200-rpm-rehearsal-") as directory:
        stage = Path(directory)
        repos = stage / "repos"
        repos.mkdir()
        configuration = []
        for repo, channel in (("base", "base"), ("updates", "updates"), ("broken", "missing-dependency")):
            configuration += [f"[ex200-{repo}]", f"name=EX200 {repo}",
                              f"baseurl={(source / 'rpm' / channel).as_uri()}",
                              "enabled=0", "gpgcheck=1", "repo_gpgcheck=1",
                              f"gpgkey={(source / 'public.asc').as_uri()}", ""]
        (repos / "ex200.repo").write_text("\n".join(configuration), encoding="utf-8")

        def dnf(root, repo, verb):
            cmd = ["dnf", "--noplugins", "-q", "-y", "--releasever=10", "--installroot", str(root),
                   f"--setopt=reposdir={repos}", f"--setopt=cachedir=/var/cache/ex200-rehearsal/{verb}",
                   "--disablerepo=*", "--setopt=tsflags=noscripts,notriggers"]
            if repo:
                cmd.extend((f"--enablerepo=ex200-{repo}", "--refresh"))
            cmd.extend((verb, "ex200-alpha-agent"))
            return subprocess.run(cmd, check=False, capture_output=True, timeout=60, text=True,
                                  env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"})

        def inventory(root):
            root.mkdir(exist_ok=True)
            output = subprocess.check_output(
                ["rpm", "--root", str(root), "-qa", "--queryformat", "%{NAME}|%{EPOCHNUM}|%{VERSION}|%{RELEASE}|%{ARCH}\n"],
                timeout=15, text=True)
            return sorted(row for row in output.splitlines() if row.startswith("ex200-alpha-"))

        clean = stage / "clean"
        previous = inventory(clean)
        must(not previous, "L’installation isolée doit partir d’une base sans fixture")
        for repo, verb, version in (("base", "install", "1.0"), ("updates", "upgrade", "2.0")):
            result = dnf(clean, repo, verb)
            must(result.returncode == 0, f"{verb} échoué : {result.stderr.strip()}")
            installed = inventory(clean)
            expected = [f"ex200-alpha-{name}|0|{version}|1|noarch" for name in ("agent", "common")]
            must(installed == expected, f"{verb} n’a pas produit les deux NEVRA de la version {version}")
            subprocess.run(["rpm", "--root", str(clean), "-V", "ex200-alpha-agent", "ex200-alpha-common"],
                           check=True, timeout=15, capture_output=True)
            witness = clean / "usr/share/ex200/ex200-alpha-agent/status"
            must(witness.read_text(encoding="ascii").strip() == f"ex200-alpha-agent {version}",
                 "Le fichier consommable par l’exercice ne porte pas la version attendue")
            print(f"PASS {verb} depuis ex200-{repo} : {previous} -> {installed}")
            previous = installed

        removal = dnf(clean, None, "remove")
        must(removal.returncode == 0, f"remove échoué : {removal.stderr.strip()}")
        remaining = inventory(clean)
        must(all(not row.startswith("ex200-alpha-agent|") for row in remaining) and not witness.exists(),
             "L’agent ou son fichier témoin existe encore après suppression")
        print(f"PASS remove : {previous} -> {remaining}")

        error = dnf(stage / "dependency-missing", "broken", "install")
        diagnostic = error.stderr + error.stdout
        must(error.returncode != 0 and "ex200-alpha-common" in diagnostic
             and ("nothing provides" in diagnostic or "no provider" in diagnostic),
             "Le scénario négatif ne démontre pas la dépendance manquante")
        must(not inventory(stage / "dependency-missing"), "Installation partielle dans la recette négative")
        print("PASS dépendance détectée dans un installroot neuf")


if __name__ == "__main__":
    sys.exit(guarded(lambda: rehearse(*sys.argv[1:])))
