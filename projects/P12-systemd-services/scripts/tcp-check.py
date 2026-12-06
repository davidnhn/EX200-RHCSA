#!/usr/bin/env python3
"""Distingue les résultats TCP observés, indépendamment de la santé HTTP."""
import errno
import socket
import sys


def classify(connect, address, port):
    try:
        with connect((address, port), timeout=4):
            return "connected"
    except ConnectionRefusedError:
        return "refused"
    except TimeoutError:
        return "timeout"
    except OSError as error:
        if error.errno in {errno.ENETUNREACH, errno.EHOSTUNREACH}:
            return "unreachable"
        if error.errno in {errno.EACCES, errno.EPERM}:
            return "denied"
        return "error"


if __name__ == "__main__":
    result = classify(socket.create_connection, sys.argv[1], int(sys.argv[2]))
    print(f"TCP {result}")
    sys.exit(0 if result == "refused" else 1)
