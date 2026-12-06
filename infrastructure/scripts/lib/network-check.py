"""Vérifie une VM P00 à interface unique avec le profil de référence."""
import ipaddress
import json
import re
import subprocess
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verify_links(links, interface, mac):
    require(interface != "lo" and re.fullmatch(r"[a-zA-Z0-9_.-]{1,15}", interface)
            and re.fullmatch(r"(?:[a-fA-F0-9]{2}:){5}[a-fA-F0-9]{2}", mac), "interface ou MAC invalide")
    require(len(links) == 2 and {entry["ifname"] for entry in links} == {"lo", interface},
            "interface supplémentaire, manquante ou inattendue")
    observed = next(entry for entry in links if entry["ifname"] == interface)
    require(observed.get("address", "").lower() == mac.lower(), "MAC différent de l’inventaire")


def verify_rules(rules, version):
    observed = set()
    for entry in rules:
        require(entry.keys() <= {"priority", "src", "table", "protocol"}
                and entry.get("protocol", "kernel") == "kernel" and entry.get("src") == "all",
                f"IPv{version} : règle de routage non standard")
        observed.add((entry.get("priority"), entry.get("table")))
    standard = {(0, "local"), (32766, "main")}
    allowed = standard | {(32767, "default")}
    require(len(observed) == len(rules) and standard <= observed <= allowed
            and (version != 4 or observed == allowed),
            f"IPv{version} : ensemble de règles inattendu")


def verify_routes(routes, interface, address):
    version = address.version
    connected = {address.network}
    loopback = ipaddress.ip_network("127.0.0.0/8" if version == 4 else "::1/128")
    if version == 6:
        connected.add(ipaddress.ip_network("fe80::/64"))
    for entry in routes:
        destination = entry.get("dst", "default")
        require(destination != "default" and not any(k in entry for k in ("gateway", "via", "multipath", "nhid", "encap")),
                f"IPv{version} : défaut, passerelle ou route indirecte")
        network = ipaddress.ip_network(destination)
        table, nic = entry.get("table", "main"), entry.get("dev")
        kind = entry.get("type", "unicast")
        if table == "main":
            allowed = (nic == interface and network in connected or nic == "lo" and network.subnet_of(loopback)) and kind == "unicast"
        elif table == "local":
            allowed = (
                nic == "lo" and network.subnet_of(loopback) and kind in ("local", "broadcast")
                or nic == interface and any(network.subnet_of(prefix) for prefix in connected) and kind in ("local", "broadcast")
                or version == 6 and nic == interface and network == ipaddress.ip_network("ff00::/8") and kind == "multicast"
            )
        else:
            allowed = False
        require(allowed, f"IPv{version} : route, table ou interface hors inventaire")


def verify_addresses(interfaces, address):
    observed = [ipaddress.ip_interface(f"{entry['local']}/{entry['prefixlen']}")
                for interface in interfaces for entry in interface["addr_info"]
                if entry.get("scope") == "global"]
    require(observed == [address], "adresse globale manquante ou supplémentaire")


def snapshot(*args):
    return json.loads(subprocess.check_output(["ip", "-j", *args], text=True, timeout=5))


def main(argv):
    classify = argv[:1] == ["--classify"]
    if classify:
        argv = argv[1:]
    if len(argv) != 4:
        return 2
    interface, mac, ipv4, ipv6 = argv
    try:
        verify_links(snapshot("link", "show"), interface, mac)
        networks = []
        for version, value in ((4, ipv4), (6, ipv6)):
            address = ipaddress.ip_interface(value)
            require(address.version == version, f"Adresse de profil IPv{version} invalide")
            verify_rules(snapshot(f"-{version}", "rule", "show"), version)
            routes = snapshot(f"-{version}", "route", "show", "table", "all")
            require(not any(row.get("dst", "default") == "default" or
                            {"gateway", "via", "multipath", "nhid", "encap"} & row.keys() for row in routes),
                    f"IPv{version} : défaut, passerelle ou route indirecte")
            networks.append((version, address, routes))
        # Le noyau expose aussi les deux états de routage de paquets entrants.
        for key in ("ipv4/ip_forward", "ipv6/conf/all/forwarding", f"ipv6/conf/{interface}/forwarding"):
            with open(f"/proc/sys/net/{key}", encoding="ascii") as control:
                require(control.read().strip() == "0", "transfert IP actif")
        for version, address, routes in networks:
            interfaces = snapshot(f"-{version}", "address", "show", "dev", interface)
            try:
                verify_addresses(interfaces, address)
            except ValueError as error:
                if classify:
                    print(f"FAIL réseau : {error}", file=sys.stderr)
                    return 1
                raise
            verify_routes(routes, interface, address)
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError, KeyError, TypeError) as error:
        print(f"INFRA réseau : {error}", file=sys.stderr)
        return 5 if classify else 3
    except ValueError as error:
        print(f"REFUS réseau : {error}", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
