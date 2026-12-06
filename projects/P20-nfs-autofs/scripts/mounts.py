"""Vérifie la table réelle de montages sans déclencher de parcours de répertoire."""
import json
import sys


def matches(entries, target, source, persistent=False, required=None):
    mounts = [row for row in entries if row["target"] == target and row["fstype"] != "autofs"]
    if len(mounts) != 1:
        return False
    row = mounts[0]
    if required is None:
        required = {"vers=4.2", "proto=tcp", "hard", "rw", "nodev", "nosuid"}
    options = set(row["options"].split(","))
    if persistent and ("_netdev" not in options or options & {"noauto", "x-systemd.automount"}):
        return False
    return (row["source"] == source and row["fstype"] in {"nfs", "nfs4"}
            and required <= options)


def unmounted(entries, target):
    return not any(row["target"] == target and row["fstype"] != "autofs" for row in entries)


if __name__ == "__main__":
    action, target = sys.argv[1:3]
    rows = json.load(sys.stdin)["filesystems"]
    if action in {"mounted", "fstab"}:
        valid = matches(rows, target, sys.argv[3], persistent=action == "fstab")
    else:
        valid = unmounted(rows, target)
    sys.exit(0 if valid else 1)
