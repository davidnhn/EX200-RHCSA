#!/usr/bin/env python3
"""Service HTTP interne P12. Un seul client à la fois, aucune lecture de fichiers distants."""
import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import os
import pwd

PORTS = {"guided": 18081, "autonomous": 18082, "challenge": 18083}
ADDRESS = "10.200.10.11"


def directory(scenario):
    return Path("/run") / f"ex200-p12-{scenario}"


def prepare(scenario):
    # Le RuntimeDirectory est préparé par systemd sous l'identité du service.
    (directory(scenario) / "ready").write_text(f"EX200 {scenario}\n", encoding="ascii")


def handler(scenario, account):
    class Health(BaseHTTPRequestHandler):
        def setup(self):
            self.request.settimeout(3)
            super().setup()

        def do_GET(self):
            if self.path != "/health":
                self.send_error(404)
                return
            try:
                ready = (directory(scenario) / "ready").read_text(encoding="ascii")
            except OSError:
                ready = ""
            if ready != f"EX200 {scenario}\n":
                self.send_error(503)
                return
            body = f"EX200 {scenario} user={account}\n".encode("ascii")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return Health


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "serve"))
    parser.add_argument("scenario", choices=PORTS)
    args = parser.parse_args()
    uid = os.geteuid()
    account = pwd.getpwuid(uid).pw_name
    if uid == 0 or account != "ex200p12":
        parser.error("compte dédié ex200p12 requis")
    if args.action == "prepare":
        prepare(args.scenario)
        return
    with HTTPServer((ADDRESS, PORTS[args.scenario]), handler(args.scenario, account)) as server:
        server.serve_forever()


if __name__ == "__main__":
    main()
