"""Vérifie un événement par identité et champs structurés de journald."""
import json
import sys


def matches(entries, boot, unit, marker, priority):
    expected = {"_BOOT_ID": boot.replace("-", ""), "_SYSTEMD_UNIT": unit,
                "MESSAGE": marker, "PRIORITY": priority}
    return any(all(entry.get(key) == value for key, value in expected.items()) for entry in entries)


def main():
    try:
        boot, unit, marker, priority = sys.argv[1:]
        entries = [json.loads(row) for row in sys.stdin]
        return 0 if matches(entries, boot, unit, marker, priority) else 1
    except (ValueError, AttributeError):
        return 1


if __name__ == "__main__":
    sys.exit(main())
