"""Corrèle les relevés autofs, la configuration résolue et les exports effectifs."""
import re
import sys


def session_matches(before, current, now):
    fields = before.split("\t")
    if (len(fields) != 7 or fields[0] != "P20_autofs" or fields[1:6] != current
            or not re.fullmatch(r"[1-9][0-9]{0,10}", fields[-1])):
        return False
    return 45 <= now - int(fields[-1]) <= 900


def maps_match(text):
    blocks = re.split(r"(?m)^\s*Mount point:\s*", text)[1:]
    indirect, direct = [], []
    for block in blocks:
        root = block.splitlines()[0].strip()
        names = re.findall(r"(?m)^\s*map:\s*(\S+)", block)
        if root == "/mnt/ex200-p20-auto":
            indirect.append(names)
        if root == "/-" and ("/mnt/ex200-p20-direct" in block or "/etc/auto.ex200-p20-direct" in names):
            direct.append(names)
    return indirect == [["/etc/auto.ex200-p20-indirect"]] and direct == [["/etc/auto.ex200-p20-direct"]]


def exports_match(text, scenario):
    wanted = {f"/srv/ex200-nfs/{scenario}/{suffix}" for suffix in ("shared", "direct")}
    exports = {}
    current = None
    for line in text.splitlines():
        if line.startswith("/"):
            current, _, line = line.partition(" ")
            if "\t" in current:
                current, _, line = current.partition("\t")
            exports.setdefault(current, [])
        if current in wanted:
            exports[current].extend(re.findall(r"([^\s(]+)\(([^)]+)\)", line))
    for root in wanted:
        rules = exports.get(root, [])
        if len(rules) != 1 or rules[0][0] not in {"10.200.10.11", "10.200.10.11/32"}:
            return False
        options = set(rules[0][1].split(","))
        if not {"rw", "sync", "root_squash"} <= options or "no_root_squash" in options:
            return False
    return True


if __name__ == "__main__":
    action, *args = sys.argv[1:]
    if action == "proof":
        result = session_matches(args[0], args[1:-1], int(args[-1]))
    elif action == "exports":
        result = exports_match(sys.stdin.read(), args[0])
    else:
        result = maps_match(sys.stdin.read())
    sys.exit(0 if result else 1)
