"""Sondes bornées vers les rôles et services de formation définis."""
import http.client
import re
import socket
import sys

PEERS = {
    "server01": ("10.200.10.11", "fd52:4853:4100:10::11"),
    "server02": ("10.200.10.12", "fd52:4853:4100:10::12"),
    "infra01": ("10.200.10.10", "fd52:4853:4100:10::10"),
    "local": ("127.0.0.1", "::1"),
}


def address(role, family):
    return PEERS[role][{"4": 0, "6": 1}[family]]


def ssh_banner(host):
    with socket.create_connection((host, 22), timeout=3) as sock:
        sock.settimeout(3)
        with sock.makefile("rb") as stream:
            return re.fullmatch(rb"SSH-2\.0-OpenSSH[^\r\n]*\r?\n", stream.readline(257)) is not None


def http_observe(host, port, path, status, marker=None):
    connection = http.client.HTTPConnection(host, int(port), timeout=3)
    try:
        connection.request("GET", path, headers={"Connection": "close"})
        reply = connection.getresponse()
        return reply.status == int(status) and (marker is None or reply.read(257) == (marker + "\n").encode())
    finally:
        connection.close()


if __name__ == "__main__":
    try:
        mode, role, family, *args = sys.argv[1:]
        host = address(role, family)
        if mode == "ssh" and not args:
            ok = ssh_banner(host)
        elif mode == "http" and len(args) in {3, 4}:
            ok = http_observe(host, *args)
        else:
            sys.exit(2)
        sys.exit(0 if ok else 1)
    except (OSError, ValueError, KeyError, http.client.HTTPException):
        sys.exit(1)
