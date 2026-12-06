"""Vérifie le profil local et distingue la résolution NSS des deux chemins DNS."""
import ipaddress
import re
import subprocess
import sys

IP4 = "10.200.10.11"
IP6 = "fd52:4853:4100:10::11"
DNS4 = "10.200.10.10"
DNS6 = "fd52:4853:4100:10::10"

FIELDS = {
    "connection.id": None, "connection.interface-name": None, "802-3-ethernet.mac-address": None,
    "connection.autoconnect": "yes", "ipv4.method": "manual", "ipv6.method": "manual",
    "ipv4.addresses": IP4 + "/24", "ipv6.addresses": IP6 + "/64",
    "ipv4.gateway": "", "ipv6.gateway": "", "ipv4.never-default": "yes", "ipv6.never-default": "yes",
    "ipv4.dns": DNS4, "ipv6.dns": DNS6, "ipv4.dns-search": "lab.test", "ipv6.dns-search": "lab.test",
}


def run(*args):
    return subprocess.check_output(args, timeout=6, text=True)


def profile_matches(observed, scenario, interface, mac):
    expected = {**FIELDS, "connection.id": f"ex200-p21-{scenario}", "connection.interface-name": interface,
                "802-3-ethernet.mac-address": mac.upper()}
    normalized = {**observed, "802-3-ethernet.mac-address": observed.get("802-3-ethernet.mac-address", "").upper()}
    for key in ("ipv4.gateway", "ipv6.gateway"):
        if normalized.get(key) == "--":
            normalized[key] = ""
    return normalized == expected


def profile(scenario, interface, mac, uuid):
    values = run("nmcli", "--escape", "no", "--get-values", ",".join(FIELDS), "connection", "show", "uuid", uuid).splitlines()
    return len(values) == len(FIELDS) and profile_matches(dict(zip(FIELDS, values)), scenario, interface, mac)


def hosts_contains(text, name):
    return any(name.rstrip(".").lower() in (cell.rstrip(".").lower() for cell in line.split("#", 1)[0].split()[1:])
               for line in text.splitlines())


def one_address(output, expected):
    return {ipaddress.ip_address(line) for line in output.splitlines() if line} == {ipaddress.ip_address(expected)}


def resolve(name):
    with open("/etc/hosts", encoding="utf-8") as file:
        if hosts_contains(file.read(), name):
            print("Entrée /etc/hosts recouvrant le nom DNS de lab", file=sys.stderr)
            return False
    for rr, expected, getent in (("A", IP4, "ahostsv4"), ("AAAA", IP6, "ahostsv6")):
        nss = run("getent", getent, name)
        addresses = "\n".join(line.split()[0] for line in nss.splitlines())
        if not one_address(addresses, expected):
            return False
        for server in ([], ["@" + DNS4], ["@" + DNS6]):
            result = run("dig", "+short", "+time=2", "+tries=1", *server, name + ".", rr)
            if not one_address(result, expected):
                return False
    return True


if __name__ == "__main__":
    try:
        kind, *args = sys.argv[1:]
        if kind == "profile" and re.fullmatch(r"[a-fA-F0-9-]{36}", args[3]):
            result = profile(*args)
        elif kind == "dns":
            result = resolve(*args)
        else:
            result = False
        sys.exit(0 if result else 1)
    except (OSError, ValueError, IndexError, subprocess.SubprocessError):
        sys.exit(1)
