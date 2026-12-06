"""Vérifie la zone isolée SSH et les deux règles de sources exactes."""
import shlex
import subprocess
import sys

ZONE = "ex200-p22"
SOURCES = {"server02": ("10.200.10.12/32", "fd52:4853:4100:10::12/128"),
           "infra01": ("10.200.10.10/32", "fd52:4853:4100:10::10/128")}
EMPTY = {"services", "ports", "sources", "protocols", "forward-ports", "source-ports", "icmp-blocks"}


def matches(description, rich, peer, web=None):
    fields = dict(line.strip().split(":", 1) for line in description.splitlines()
                  if line.startswith(" ") and ":" in line)
    if fields.get("target", "").strip() != "DROP" or any(fields.get(k, "missing").strip() for k in EMPTY):
        return False
    if fields.get("masquerade", "").strip() != "no" or fields.get("forward", "").strip() != "no":
        return False
    actual = [tuple(shlex.split(line)) for line in rich.splitlines() if line.strip()]
    expected = [("rule", "family=ipv" + family, "source", "address=" + address, "service", "name=ssh", "accept")
                for family, address in zip(("4", "6"), SOURCES[peer])]
    if web is not None:
        expected.extend(("rule", "family=ipv" + family, "source", "address=" + address, "port",
                         "port=" + web, "protocol=tcp", "accept")
                        for family, address in zip(("4", "6"), SOURCES["server02"]))
    return len(actual) == len(expected) and set(actual) == set(expected)


def command(*args):
    return subprocess.check_output(args, timeout=7, text=True)


def inspect(interface, profile, peer, web=None):
    if command("firewall-cmd", "--get-zone-of-interface", interface).strip() != ZONE:
        return False
    active = command("firewall-cmd", "--get-active-zones")
    if [line.split()[0] for line in active.splitlines() if line and not line.startswith(" ")] != [ZONE]:
        return False
    if command("nmcli", "-g", "connection.zone", "connection", "show", "uuid", profile).strip() != ZONE:
        return False
    for scope in ([], ["--permanent"]):
        base = ["firewall-cmd", *scope, "--zone=" + ZONE]
        if not matches(command(*base, "--list-all"), command(*base, "--list-rich-rules"), peer, web):
            return False
    return True


if __name__ == "__main__":
    try:
        sys.exit(0 if inspect(*sys.argv[1:]) else 1)
    except (ValueError, KeyError, OSError, subprocess.SubprocessError):
        sys.exit(1)
