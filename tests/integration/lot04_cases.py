#!/usr/bin/env python3
"""Cas du lot 4 exécutables hors VM. Aucun gestionnaire système n'est modifié."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from http.client import HTTPConnection
from http.server import HTTPServer
from pathlib import Path
import os
import runpy
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2] / "projects"


def load(project, file):
    return runpy.run_path(str(ROOT / project / "scripts" / file))


def process_identity():
    project = "P11-process-performance"
    program = load(project, "workload.py")
    own = program["read_process"](os.getpid())
    assert own[0].isdigit() and own[3] == os.getuid()
    path = os.fsencode(program["SELF"])
    args = [b"python3", path, b"worker", b"guided", b"cpu", b"0123456789abcdef"]
    record = ("401", "R", 7, 45501, args)
    matches = program["matches"]
    assert matches(record, "401", "guided", "0123456789abcdef", 45501, "cpu")
    assert not matches(record, "402", "guided", "0123456789abcdef", 45501, "cpu")
    assert not matches(record, "401", "guided", "0123456789abcdef", 45502, "cpu")
    assert not matches(record, "401", "guided", "0123456789abcdef", 45501, "memory")


@contextmanager
def http_server(handler):
    with HTTPServer(("127.0.0.1", 0), handler) as server, ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(server.serve_forever)
        try:
            yield server.server_port
        finally:
            server.shutdown()
            future.result(timeout=3)


def http_health():
    handler = load("P12-systemd-services", "service.py")["handler"]
    with tempfile.TemporaryDirectory() as temporary:
        witness = Path(temporary) / "ready"
        handler.__globals__["directory"] = lambda _scenario: witness.parent
        with http_server(handler("guided", "ex200p12")) as port:
            peer = HTTPConnection("127.0.0.1", port, timeout=3)
            try:
                peer.request("GET", "/health")
                response = peer.getresponse()
                assert response.status == 503
                response.read()
                witness.write_text("EX200 guided\n", encoding="ascii")
                peer.request("GET", "/health")
                response = peer.getresponse()
                assert response.status == 200 and response.read() == b"EX200 guided user=ex200p12\n"
                peer.request("GET", "/unavailable")
                response = peer.getresponse()
                assert response.status == 404
                response.read()
            finally:
                peer.close()


def journal_fields():
    matches = load("P13-system-logging", "journal-match.py")["matches"]
    boot = "01234567-aaaa-bbbb-cccc-0123456789ab"
    event = {"_BOOT_ID": boot.replace("-", ""), "_SYSTEMD_UNIT": "ex200-p13-guided-123.service",
             "MESSAGE": "EX200 P13 guided 123", "PRIORITY": "5"}
    assert matches([event], boot, event["_SYSTEMD_UNIT"], event["MESSAGE"], "5")
    for field in ("_BOOT_ID", "_SYSTEMD_UNIT", "MESSAGE", "PRIORITY"):
        altered = {**event, field: "foreign"}
        assert not matches([altered], boot, event["_SYSTEMD_UNIT"], event["MESSAGE"], "5")


def windows():
    occurrences = load("P15-scheduled-maintenance", "window.py")["occurrences"]
    lines = "\n".join(("100\tfirst\tcron\tmark", "101\tsecond\tcron\tmark", "120\tsecond\tcron\tother",
                       "160\tsecond\tcron\tmark", "160\tsecond\tcron\tmark", "170\tsecond\ttimer\tmark",
                       "200\tsecond\tcron\tmark", "oops\tsecond\tcron\tmark"))
    assert occurrences(lines, "cron", "mark", "second", 101, 160) == [101, 160]
    assert occurrences(lines, "cron", "mark", "second", 102, 159) == []
    assert occurrences(lines, "timer", "mark", "second", 101, 160) == []
    assert occurrences(lines, "cron", "mark", "foreign", 100, 200) == []


def time_sources():
    module = load("P16-time-synchronization", "chrony-match.py")
    source = module["source_matches"]
    tracking = module["tracking_matches"]
    row = ["^", "*", "fd52:4853:4100:10:0:0:0:10", "10", "6", "377", "23", "-0.001", "-0.001", "0.001"]
    assert source([row], "fd52:4853:4100:10::10")
    assert not source([row], "10.200.10.10")
    for index, value in ((1, "?"), (5, "0"), (5, "898"), (6, "131")):
        bad = row.copy()
        bad[index] = value
        assert not source([bad], "fd52:4853:4100:10::10")
    assert not source([row, row], "fd52:4853:4100:10::10")
    status = ["ABCD1020", "10.200.10.10", "11", "1600012345.00", "0.001", "0", "0",
              "0", "0", "0", "0", "0", "64", "Normal"]
    assert tracking([status])
    assert not tracking([status[:-1] + ["Not synchronised"]])
    for correction in ("nan", "0.1", "-0.100001"):
        changed = status.copy()
        changed[4] = correction
        assert not tracking([changed])


CASES = {"process": process_identity, "http": http_health, "journal": journal_fields,
         "windows": windows, "chrony": time_sources}
if __name__ == "__main__":
    CASES[sys.argv[1]]()
