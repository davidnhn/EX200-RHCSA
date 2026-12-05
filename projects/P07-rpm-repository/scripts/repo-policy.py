"""Vérifie les deux dépôts déclarés et interroge leurs métadonnées sans cache préexistant."""
import configparser
import subprocess
import sys
import tempfile
from pathlib import Path


def expected_urls(scenario):
    http = "http://10.200.10.10/lab/rpm"
    local = "file:///srv/ex200-repo/rpm"
    return {
        "guided": (local + "/base", local + "/updates", "alpha"),
        "autonomous": (http + "/base", http + "/updates", "bravo"),
        "challenge": (local + "/base", http + "/updates", "charlie"),
    }[scenario]


def validate(text, scenario):
    base, updates, variant = expected_urls(scenario)
    conf = configparser.ConfigParser(interpolation=None, strict=True)
    conf.read_string(text)
    urls = {"ex200-base": base, "ex200-updates": updates}
    if set(conf.sections()) != set(urls) or conf.defaults():
        raise ValueError("deux sections de lab explicites requises")
    allowed = {"name", "baseurl", "enabled", "gpgcheck", "repo_gpgcheck", "gpgkey"}
    for name, url in urls.items():
        required = {"baseurl": url, "enabled": "1", "gpgcheck": "1", "repo_gpgcheck": "1",
                    "gpgkey": "file:///etc/pki/rpm-gpg/RPM-GPG-KEY-ex200"}
        section = conf[name]
        if set(section) != allowed or not section["name"] or any(section[k] != v for k, v in required.items()):
            raise ValueError(f"{name} : URL ou paramètres de confiance inacceptables")
    return variant


def candidate_matches(output, variant, version):
    expected = f"ex200-{variant}-agent|{version}|1|noarch"
    return set(output.splitlines()) == {expected}


def probe(text, scenario):
    variant = validate(text, scenario)
    with tempfile.TemporaryDirectory(prefix="ex200-dnf-") as directory:
        stage = Path(directory)
        repos = stage / "repos"
        repos.mkdir()
        (repos / "ex200-rpm.repo").write_text(text, encoding="utf-8")
        # Aucun repo hors projet, aucune écriture de cache ni de clé de dépôt
        # dans l'installation de l'apprenant. --refresh force le chargement.
        for repo, version in (("ex200-base", "1.0"), ("ex200-updates", "2.0")):
            output = subprocess.run(
                ["dnf", "--noplugins", "-q", "-y", "--releasever=10",
                 "--installroot", str(stage / "root"), f"--setopt=reposdir={repos}",
                 "--disablerepo=*", f"--enablerepo={repo}", "--refresh",
                 "repoquery", "--qf=%{name}|%{version}|%{release}|%{arch}", f"ex200-{variant}-agent"],
                check=True, capture_output=True, text=True, timeout=40,
            ).stdout
            if not candidate_matches(output, variant, version):
                raise ValueError(f"{repo} : version ou NEVRA observable inattendue")


if __name__ == "__main__":
    try:
        mode, pathname, scenario = sys.argv[1:]
        text = Path(pathname).read_text(encoding="utf-8")
        if mode == "probe":
            probe(text, scenario)
        elif mode == "parse":
            validate(text, scenario)
        else:
            raise ValueError("opération inconnue")
    except (OSError, configparser.Error, KeyError, ValueError, subprocess.SubprocessError) as error:
        print(f"Contrôle dépôt : {error}", file=sys.stderr)
        sys.exit(1)
