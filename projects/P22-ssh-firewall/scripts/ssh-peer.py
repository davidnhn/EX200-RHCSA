"""Essai OpenSSH par clé et preuve d'une source filtrée, sur le segment EX200."""
import ipaddress
import json
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys

TARGETS = ("10.200.10.11", "fd52:4853:4100:10::11")
PEERS = {"infra01": ("10.200.10.10", "fd52:4853:4100:10::10"),
         "server02": ("10.200.10.12", "fd52:4853:4100:10::12")}


def private_file(path):
    info = path.lstat()
    return (re.fullmatch(r"/[A-Za-z0-9._/-]+", str(path)) and stat.S_ISREG(info.st_mode)
            and info.st_uid == os.getuid() and stat.S_IMODE(info.st_mode) == 0o600
            and info.st_nlink == 1 and path.parent.resolve() == path.parent)


def pin_matches(text, keygen, fingerprint, targets=TARGETS):
    fields = text.split()
    records = keygen.splitlines()
    return (len(text.splitlines()) == 1 and len(fields) == 3 and fields[1] == "ssh-ed25519"
            and len(fields[0].split(",")) == 2 and set(fields[0].split(",")) == set(targets)
            and len(records) == 1 and len(records[0].split()) >= 2
            and re.fullmatch(r"SHA256:[A-Za-z0-9+/]{43}", fingerprint) is not None
            and records[0].split()[1] == fingerprint)


def auth(scenario, family, known, fingerprint, good, other):
    uid = {"guided": 45221, "autonomous": 45222, "challenge": 45223}[scenario]
    return auth_for(TARGETS, f"ex200-ssh-{scenario}", uid, family, known, fingerprint, good, other)


def auth_for(targets, account, uid, family, known, fingerprint, good, other):
    known, good, other = (Path(os.path.abspath(p)) for p in (known, good, other))
    if len({known, good, other}) != 3 or not all(private_file(p) for p in (known, good, other)):
        return False
    if not pin_matches(known.read_text(encoding="ascii"), subprocess.check_output(
            ["ssh-keygen", "-lf", str(known), "-E", "sha256"], text=True, timeout=5), fingerprint, targets):
        return False
    opts = ("BatchMode=yes", "IdentitiesOnly=yes", "IdentityAgent=none", "StrictHostKeyChecking=yes",
            f"UserKnownHostsFile={known}", "GlobalKnownHostsFile=/dev/null", "PasswordAuthentication=no",
            "KbdInteractiveAuthentication=no", "PreferredAuthentications=publickey", "ConnectTimeout=3",
            "ConnectionAttempts=1", "UpdateHostKeys=no", "ClearAllForwardings=yes", "ProxyCommand=none")
    base = ["ssh", "-F", "/dev/null", "-" + family]
    for option in opts:
        base.extend(("-o", option))
    args = ["-l", account, targets[int(family == "6")], "id -un && id -u"]
    accepted, refused = [subprocess.run([*base, "-i", str(key), *args], capture_output=True, timeout=8, text=True)
                         for key in (good, other)]
    return (accepted.returncode == 0 and accepted.stdout.splitlines() == [account, str(uid)] and
            refused.returncode == 255 and "Permission denied (publickey)" in refused.stderr)


def denied(role, family):
    index = int(family == "6")
    return ssh_decision(PEERS[role][index], TARGETS[index], family, False)


def ssh_decision(source, target, family, allow):
    routes = json.loads(subprocess.check_output(["ip", "-j", "-" + family, "route", "get", target], timeout=4))
    if len(routes) != 1 or routes[0].get("gateway") or not routes[0].get("dev"):
        return False
    actual = routes[0].get("prefsrc", routes[0].get("src"))
    if not actual or ipaddress.ip_address(source) != ipaddress.ip_address(actual):
        return False
    try:
        connection = socket.create_connection((target, 22), timeout=3, source_address=(source, 0))
    except TimeoutError:
        return not allow
    except OSError:
        return False
    with connection:
        if not allow:
            return False
        try:
            return connection.recv(512).startswith(b"SSH-2.0-")
        except OSError:
            return False


if __name__ == "__main__":
    try:
        mode, purpose, family, *args = sys.argv[1:]
        valid = auth(purpose, family, *args) if mode == "auth" else denied(purpose, family)
        sys.exit(0 if valid else 1)
    except (ValueError, OSError, KeyError, subprocess.SubprocessError):
        sys.exit(1)
