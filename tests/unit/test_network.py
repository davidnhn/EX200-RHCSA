"""Vérifie le profil P00 avec des réponses iproute2 synthétiques."""
import ipaddress
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NET = runpy.run_path(str(ROOT / "infrastructure/scripts/lib/network-check.py"))


class NetworkTests(unittest.TestCase):
    def test_exact_interface_and_mac(self):
        mac = "08:00:27:11:22:33"
        links = [{"ifname": "lo"}, {"ifname": "enp0s3", "address": mac}]
        NET["verify_links"](links, "enp0s3", mac)
        with self.assertRaisesRegex(ValueError, "supplémentaire"):
            NET["verify_links"](links + [{"ifname": "enp0s8"}], "enp0s3", mac)

    def test_routes_both_families(self):
        for v in ("10.200.10.11/24", "fd52:4853:4100:10::11/64"):
            with self.subTest(v=v):
                address = ipaddress.ip_interface(v)
                route = {"dst": str(address.network), "dev": "enp0s3"}
                NET["verify_routes"]([route], "enp0s3", address)
                with self.assertRaisesRegex(ValueError, "hors inventaire"):
                    NET["verify_routes"]([dict(route, table=201)], "enp0s3", address)
                with self.assertRaisesRegex(ValueError, "passerelle"):
                    NET["verify_routes"]([dict(route, dst="default")], "enp0s3", address)
                with self.assertRaisesRegex(ValueError, "passerelle"):
                    NET["verify_routes"]([dict(route, gateway=str(address.ip))], "enp0s3", address)

    def test_policy_routing_and_extra_address(self):
        rules = [{"priority": p, "table": t, "src": "all"}
                 for p, t in ((0, "local"), (32766, "main"), (32767, "default"))]
        NET["verify_rules"](rules, 4)
        with self.assertRaisesRegex(ValueError, "ensemble"):
            NET["verify_rules"](rules + [{"priority": 50, "table": "101", "src": "all"}], 4)
        entry = {"local": "10.200.10.11", "prefixlen": 24, "scope": "global"}
        expected = ipaddress.ip_interface("10.200.10.11/24")
        NET["verify_addresses"]([{"addr_info": [entry]}], expected)
        with self.assertRaisesRegex(ValueError, "supplémentaire"):
            NET["verify_addresses"]([{"addr_info": [entry, dict(entry, local="10.200.10.12")]}], expected)
