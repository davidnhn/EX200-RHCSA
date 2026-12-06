"""Associer un refus audit à l'objet de la séance et à son événement PATH."""
import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys
import time

STAMP = re.compile(r"msg=audit\((\d+(?:\.\d+)?):(\d+)\)")
FIELDS = re.compile(r'(\w+)=(?:"([^"]*)"|([^\s]+))')


def matches(records, path, inode, start, end):
    grouped = defaultdict(list)
    for line in records.splitlines():
        stamp = STAMP.search(line)
        if stamp and start <= float(stamp[1]) <= end:
            values = {key: quoted or bare for key, quoted, bare in FIELDS.findall(line)}
            grouped[stamp.group(0)].append((line, values))
    for event in grouped.values():
        for line, row in event:
            if (row.get("type") != "AVC" or not re.search(r"avc:\s+denied\s+\{[^}]*\b(?:read|open|getattr)\b", line)
                    or ":httpd_t:" not in row.get("scontext", "") or ":user_home_t:" not in row.get("tcontext", "")
                    or row.get("permissive") != "0" or row.get("tclass") != "file"):
                continue
            if row.get("ino") == str(inode) and row.get("path") == path:
                return True
            if row.get("ino") != str(inode) or row.get("name") != Path(path).name:
                continue
            if any(other.get("type") == "PATH" and other.get("name") == path and other.get("inode") == str(inode)
                   and (not row.get("dev") or not other.get("dev") or same_device(row["dev"], other["dev"]))
                   for _, other in event):
                return True
    return False


def same_device(avc, path):
    # Le format brut AVC peut utiliser un nom de bloc. PATH consigne major:minor en hexadécimal.
    if ":" not in avc:
        return True
    try:
        return tuple(int(part, 16) for part in avc.split(":")) == tuple(int(part, 16) for part in path.split(":"))
    except ValueError:
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("boot")
    parser.add_argument("since", type=int)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    now = time.time()
    if args.boot != boot or not now - 180 <= args.since <= now or args.path.is_symlink():
        return 2
    return int(not matches(sys.stdin.read(8 * 1024 * 1024), str(args.path), args.path.stat().st_ino, args.since, now))


if __name__ == "__main__":
    sys.exit(main())
