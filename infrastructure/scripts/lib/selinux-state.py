"""Vérifie des types SELinux et les paramètres de démarrage du lab."""
import re
import sys


def context_type(label):
    parts = label.strip().split(":", 3)
    return parts[2] if len(parts) == 4 and all(parts) else None


def enforcing_config(text, cmdline):
    settings = [line.split("=", 1)[1].strip() for raw in text.splitlines()
                if (line := raw.split("#", 1)[0].strip()).startswith("SELINUX=")]
    return settings == ["enforcing"] and not any(arg in {"selinux=0", "enforcing=0"} for arg in cmdline.split())


def ports(output, kind, proto, port):
    for line in output.splitlines():
        fields = line.strip().split(maxsplit=2)
        if len(fields) != 3 or fields[:2] != [kind, proto]:
            continue
        for item in fields[2].split(","):
            match = re.fullmatch(r"([0-9]+)(?:-([0-9]+))?", item.strip())
            if match:
                low, high = map(int, (match[1], match[2] or match[1]))
                if low <= port <= high:
                    return True
    return False


if __name__ == "__main__":
    action, *options = sys.argv[1:]
    if action == "boot":
        with open("/etc/selinux/config", encoding="utf-8") as file, open("/proc/cmdline", encoding="ascii") as cmdline:
            matches = enforcing_config(file.read(), cmdline.read())
    elif action == "type":
        matches = context_type(sys.stdin.read()) == options[0]
    else:
        matches = ports(sys.stdin.read(), options[0], options[1], int(options[2]))
    sys.exit(0 if matches else 1)
