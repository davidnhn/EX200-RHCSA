"""Recette RPM dans deux installroots distincts et sans dépôt externe."""
import subprocess
import sys
import tempfile
from pathlib import Path

from bundle import guarded, must, verify


def rehearse(identity, dmi, source, fingerprint):
    lib = Path(__file__).resolve().parents[1] / "scripts/lib"
    subprocess.run(
        ["bash", "-c", 'source "$1"; source "$2"; lab_require_target "$3" server01 "$4"',
         "bash", str(lib / "common.sh"), str(lib / "environment.sh"), identity, dmi], check=True)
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
                   f"--setopt=reposdir={repos}", "--disablerepo=*", f"--enablerepo=ex200-{repo}",
                   "--refresh", verb, "ex200-alpha-agent"]
            return subprocess.run(cmd, check=False, capture_output=True, timeout=60, text=True,
                                  env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"})

        clean = stage / "clean"
        for repo, verb, version in (("base", "install", "1.0"), ("updates", "upgrade", "2.0")):
            result = dnf(clean, repo, verb)
            must(result.returncode == 0, f"{verb} échoué : {result.stderr.strip()}")
            installed = subprocess.check_output(
                ["rpm", "--root", str(clean), "-q", "--queryformat", "%{VERSION}\n", "ex200-alpha-agent"],
                timeout=15, text=True)
            must(installed.strip() == version, f"{verb} n’a pas donné la version {version}")
            print(f"PASS {verb} {version} depuis ex200-{repo}")

        error = dnf(stage / "dependency-missing", "broken", "install")
        diagnostic = error.stderr + error.stdout
        must(error.returncode != 0 and "ex200-alpha-common" in diagnostic
             and ("nothing provides" in diagnostic or "no provider" in diagnostic),
             "Le scénario négatif ne démontre pas la dépendance manquante")
        print("PASS dépendance détectée dans un installroot neuf")


if __name__ == "__main__":
    sys.exit(guarded(lambda: rehearse(*sys.argv[1:])))
