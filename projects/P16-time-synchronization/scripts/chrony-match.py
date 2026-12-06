"""Évalue la source NTP réellement sélectionnée et l'état stable du client."""
import csv
import ipaddress
import math
import sys


def source_matches(rows, address):
    expected = ipaddress.ip_address(address)
    selected = [row for row in rows if len(row) >= 7 and row[1] == "*"]
    if len(selected) != 1 or selected[0][0] != "^":
        return False
    row = selected[0]
    try:
        return (ipaddress.ip_address(row[2]) == expected and row[3] == "10"
                and 0 < int(row[5], 8) <= 0o377 and 0 <= int(row[6]) <= 130)
    except ValueError:
        return False


def tracking_matches(rows):
    if len(rows) != 1 or len(rows[0]) != 14:
        return False
    row = rows[0]
    try:
        correction = float(row[4])
        return (row[2] == "11" and row[-1] == "Normal"
                and math.isfinite(correction) and abs(correction) < 0.1)
    except ValueError:
        return False


if __name__ == "__main__":
    rows = list(csv.reader(sys.stdin))
    ok = source_matches(rows, sys.argv[2]) if sys.argv[1] == "source" else tracking_matches(rows)
    sys.exit(0 if ok else 1)
