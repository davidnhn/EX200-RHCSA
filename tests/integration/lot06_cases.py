#!/usr/bin/env python3
"""Lot 6: comparateurs et HTTP local. Aucun service géré ni privilège requis."""
from http.server import BaseHTTPRequestHandler
from pathlib import Path
import runpy
import shlex
import sys
import tempfile

from lot04_cases import http_server

ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / "infrastructure/scripts/lib"
sys.path.insert(0, str(LIB))

from storage_model import identifiers_unique
from storage_outcomes import preserved_fstab


def load(relative):
    return runpy.run_path(str(ROOT / relative))


def network():
    state = load("projects/P21-network-configuration/scripts/network-state.py")
    fields = {**state["FIELDS"], "connection.id": "ex200-p21-guided",
              "connection.interface-name": "enp0s3", "802-3-ethernet.mac-address": "08:00:27:00:00:01"}
    compare = state["profile_matches"]
    arguments = ("guided", "enp0s3", "08:00:27:00:00:01")
    assert compare(fields, *arguments)
    for field, value in (("ipv4.gateway", "10.200.10.1"), ("ipv6.addresses", "fd52::22/64"),
                         ("connection.autoconnect", "no"), ("ipv6.dns", "fd52::ff")):
        assert not compare({**fields, field: value}, *arguments)
    assert state["one_address"]("fd52:4853:4100:10:0:0:0:11\n", "fd52:4853:4100:10::11")
    assert not state["one_address"]("10.200.10.12\n", "10.200.10.11")
    assert state["hosts_contains"]("10.200.10.9  P21-guided.lab.test. # stale", "p21-guided.lab.test")
    assert not state["hosts_contains"]("127.0.0.1 localhost # p21-guided.lab.test", "p21-guided.lab.test")


def firewall():
    match = load("projects/P22-ssh-firewall/scripts/firewall-policy.py")["matches"]
    fields = "\n".join(("ex200-p22 (active)", "  target: DROP", "  services:", "  ports:", "  sources:",
                        "  protocols:", "  forward-ports:", "  source-ports:", "  icmp-blocks:",
                        "  masquerade: no", "  forward: no"))
    ipv4 = 'rule family="ipv4" source address="10.200.10.12/32" service name="ssh" accept'
    ipv6 = 'rule family="ipv6" source address="fd52:4853:4100:10::12/128" service name="ssh" accept'
    assert match(fields, f"{ipv4}\n{ipv6}", "server02")
    assert not match(fields, ipv4, "server02")
    assert not match(fields, f"{ipv4}\n{ipv6}", "infra01")
    assert not match(fields.replace("services:", "services: ssh"), f"{ipv4}\n{ipv6}", "server02")
    assert not match(fields, f"{ipv4}\n{ipv6}\n{ipv4}", "server02")
    cfg = [f"rule family=ipv{family} source address={ip} port port=18183 protocol=tcp accept"
           for family, ip in (("4", "10.200.10.12/32"), ("6", "fd52:4853:4100:10::12/128"))]
    rules = "\n".join((ipv4, ipv6, *cfg))
    assert match(fields, rules, "server02", "18183")
    assert not match(fields, rules, "server02")
    assert not match(fields, rules.replace("18183", "18184"), "server02", "18183")
    assert shlex.split(ipv4)[-1] == "accept"


def pin():
    match = load("projects/P22-ssh-firewall/scripts/ssh-peer.py")["pin_matches"]
    proof = "SHA256:" + "A" * 43
    pin_line = "10.200.10.11,fd52:4853:4100:10::11 ssh-ed25519 fixture"
    keygen = f"256 {proof} test (ED25519)"
    assert match(pin_line, keygen, proof)
    assert not match(pin_line.replace("10.200.10.11", "10.200.10.99"), keygen, proof)
    assert not match(f"{pin_line}\n{pin_line}", keygen, proof)
    assert not match(pin_line, keygen, "SHA256:" + "B" * 43)


def selinux():
    check = load("infrastructure/scripts/lib/selinux-state.py")
    context = check["context_type"]
    assert context("system_u:system_r:httpd_t:s0:c1,c2") == "httpd_t"
    assert context("system_u:object_r:httpd_sys_content_t:s0") != "httpd_t"
    assert context("unconfined") is None
    assert check["enforcing_config"]("# nominal\nSELINUX=enforcing\nSELINUXTYPE=targeted", "ro quiet")
    assert not check["enforcing_config"]("SELINUX=enforcing", "ro enforcing=0")
    assert not check["enforcing_config"]("SELINUX=permissive", "ro")
    assert not check["enforcing_config"]("SELINUX=enforcing\nSELINUX=permissive", "ro")
    listing = "http_port_t tcp 80, 18181-18183\nother_port_t udp 18181\n"
    assert check["ports"](listing, "http_port_t", "tcp", 18182)
    assert not check["ports"](listing, "http_port_t", "tcp", 18184)
    assert not check["ports"](listing, "http_port_t", "udp", 18181)


def http():
    observe = load("infrastructure/scripts/lib/network-observation.py")["http_observe"]

    class Fixture(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/holdback":
                self.send_error(403)
                return
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"EX200 test\n")

    with http_server(Fixture) as port:
        assert observe("127.0.0.1", port, "/probe", 200, "EX200 test")
        assert not observe("127.0.0.1", port, "/probe", 200, "EX200 other")
        assert observe("127.0.0.1", port, "/holdback", 403)
        assert not observe("127.0.0.1", port, "/holdback", 200)


def storage():
    nodes = {"8:1": {"uuid": "A1B2", "label": "shared", "partuuid": "F001"}, "8:2": {"uuid": "CD12"}}
    identifiers_unique(nodes, {"8:1"})
    for field, duplicate in (("uuid", "a1b2"), ("label", "shared"), ("partuuid", "f001")):
        try:
            identifiers_unique({**nodes, "8:2": {field: duplicate}}, {"8:1"})
        except ValueError:
            pass
        else:
            raise AssertionError(f"duplicate {field}")
    before = "UUID=system / xfs defaults 0 0\nUUID=other none swap sw 0 0\n"
    current = before + "UUID=stage /mnt/ex200-p19-base ext4 rw,nodev,nosuid 0 2\nUUID=lab none swap sw 0 0\n"
    args = ({"/mnt/ex200-p19-base"}, "UUID=lab")
    assert preserved_fstab(before, current, *args)
    assert not preserved_fstab(before, current.replace("defaults", "noauto"), *args)
    assert not preserved_fstab(before, current.replace("UUID=other none swap sw 0 0\n", ""), *args)
    assert not preserved_fstab(before, "# comment\n" + current + "UUID=extra /unrelated ext4 defaults 0 0\n", *args)


def nfs():
    state = load("projects/P20-nfs-autofs/scripts/session.py")
    current = ["lab-id", "dmi-id", "boot-id", "guided", "a" * 16]
    proof = "\t".join(["P20_autofs", *current, "1600000000"])
    assert state["session_matches"](proof, current, 1600000045)
    assert not state["session_matches"](proof, current, 1600000044)
    assert not state["session_matches"](proof, current, 1600000901)
    assert not state["session_matches"](proof.replace("boot-id", "new-boot"), current, 1600000050)
    maps = ("\nMount point: /mnt/ex200-p20-auto\n  map: /etc/auto.ex200-p20-indirect\n"
            "Mount point: /-\n  map: /etc/auto.ex200-p20-direct\n")
    assert state["maps_match"](maps)
    assert not state["maps_match"](maps + "Mount point: /-\n  map: /foreign\n  /mnt/ex200-p20-direct\n")
    exports = "".join(f"/srv/ex200-nfs/guided/{end}\n\t10.200.10.11(sync,wdelay,rw,root_squash)\n"
                      for end in ("shared", "direct"))
    assert state["exports_match"](exports, "guided")
    assert not state["exports_match"](exports.replace("root_squash", "no_root_squash", 1), "guided")
    probe = load("projects/P20-nfs-autofs/scripts/io-probe.py")["write_probe"]
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        dev = root.stat().st_dev
        from os import major, minor
        value = f"{major(dev)}:{minor(dev)}"
        side = root / "outside"
        side.mkdir()
        (root / "probe").symlink_to(side, target_is_directory=True)
        assert probe(value, root) == 2 and list(side.iterdir()) == []
        (root / "probe").unlink()
        (root / "probe").mkdir()
        assert probe("999:999", root) == 2
        assert probe(value, root) == 0 and list((root / "probe").iterdir()) == []


CASES = {"network": network, "firewall": firewall, "pin": pin, "selinux": selinux, "http": http,
         "storage": storage, "nfs": nfs}
if __name__ == "__main__":
    CASES[sys.argv[1]]()
