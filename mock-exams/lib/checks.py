"""Observations du correcteur. Les exécutables et les destinations sont imposés par le cours."""
from contextlib import contextmanager
import hashlib
import io
import ipaddress
import json
import os
from pathlib import Path
import random
import re
import stat
import subprocess
import tarfile
import tempfile

ENV = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"}
DRILL_USER = "exam-candidate"
LIMIT = 128 * 1024


class InfraError(RuntimeError):
    pass


def command(*args, deadline=8):
    try:
        return subprocess.run(args, timeout=deadline, text=True, capture_output=True, env=ENV)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise InfraError(f"Outil absent, indisponible ou délai dépassé : {args[0]}") from error


def output(*args):
    status = command(*args)
    if status.returncode != 0:
        raise InfraError(f"Lecture système indisponible : {args[0]} (code {status.returncode})")
    return status.stdout


def actor(*command_args):
    return command("/usr/sbin/runuser", "-u", DRILL_USER, "--", "/usr/bin/timeout", "-k", "1s", "5s", *command_args,
                   deadline=9)


def choices(context, parameters, objective):
    width = max(1, int(parameters.get("width", 7)))
    rng = random.Random(f"{context['seed']}:{objective}:{context['exam']}")
    return [rng.randrange(0, 60) for _ in range(width)]


@contextmanager
def directory(root, relative):
    parts = Path(relative).parts
    if not parts or Path(relative).is_absolute() or any(p in {".", ".."} for p in parts):
        raise ValueError("Chemin de correction hors du dossier")
    flags = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW
    fd = os.open(root, flags)
    try:
        for folder in parts[:-1]:
            child = os.open(folder, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd, parts[-1]
    finally:
        os.close(fd)


def read_payload(root, relative):
    with directory(root, relative) as (parent, name):
        fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=parent)
        with os.fdopen(fd, "rb") as stream:
            info = os.fstat(stream.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_size > LIMIT:
                raise ValueError("Objet de travail non ordinaire ou trop volumineux")
            payload = stream.read(LIMIT + 1)
            if len(payload) > LIMIT:
                raise ValueError("Objet de travail trop volumineux")
            return payload


def info(root, relative):
    with directory(root, relative) as (parent, name):
        return os.stat(name, dir_fd=parent, follow_symlinks=False)


def symlink_value(root, relative):
    with directory(root, relative) as (parent, name):
        return os.readlink(name, dir_fd=parent)


def exact_file(state, p):
    expected = p["text"].encode("utf-8")
    return read_payload(state.work, p["path"]) == expected


def event_fixture(spec, seed):
    return (f"2026-01-03 INFO {spec['fixture']}\n2026-01-03 ERROR turbine-{seed % 79}\n"
            f"2026-01-04 WARNING capteur\n2026-01-04 ERROR {spec['fixture']}\n")


def text_report(state, p):
    expected = "".join(line for line in event_fixture(state.spec, state.context["seed"]).splitlines(keepends=True)
                       if " ERROR " in line)
    return read_payload(state.work, p["path"]) == expected.encode()


def archive(state, p):
    try:
        return archive_matches(read_payload(state.work, p["path"]), {
            "source.txt": state.spec["reference_text"],
            "events.log": event_fixture(state.spec, state.context["seed"]),
        }, p["compression"])
    except (tarfile.TarError, EOFError):
        return False


def layout(state, p):
    if read_payload(state.work, p["path"]) != p["text"].encode():
        return False
    if "absent" in p:
        try:
            info(state.work, p["absent"])
        except FileNotFoundError:
            return True
        return False
    return True


def links(state, p):
    original = info(state.work, p["path"])
    hard = info(state.work, p["hard"])
    return (stat.S_ISREG(original.st_mode) and original.st_dev == hard.st_dev and original.st_ino == hard.st_ino
            and symlink_value(state.work, p["symbolic"]) == p["path"])


def permissions(state, p):
    props = info(state.work, p["path"])
    expected_type = stat.S_ISDIR if p.get("kind") == "dir" else stat.S_ISREG
    return (stat.S_IMODE(props.st_mode) == int(p["mode"], 8)
            and expected_type(props.st_mode)
            and (p.get("gid") is None or props.st_gid == p["gid"]))


def archive_matches(payload, expected, compression):
    with tarfile.open(fileobj=io.BytesIO(payload), mode=f"r:{compression}") as bundle:
        remaining = dict(expected)
        for member in bundle:
            if not member.isfile() or member.name not in remaining or not 0 <= member.size <= 32768:
                return False
            with bundle.extractfile(member) as stream:
                if stream.read(32769) != remaining.pop(member.name).encode():
                    return False
    return not remaining


def account(_state, p):
    entry = command("getent", "passwd", p["name"])
    values = entry.stdout.strip().split(":")
    if len(values) != 7:
        return False
    return (values[2] == str(p["uid"]) and values[5] == "/home/" + p["name"] and values[6] == "/bin/bash"
            and command("getent", "passwd", p["absent"]).returncode == 2)


def aging(_state, p):
    # Lire uniquement les champs numériques de la politique. Le hash reste privé.
    with open("/etc/shadow", encoding="utf-8") as file:
        for line in file:
            cells = line.strip().split(":")
            if cells[0] == p["name"]:
                return cells[1] not in {"", "!", "!!", "*"} and not cells[1].startswith("!") and cells[3:6] == ["1", "60", "7"]
    return False


def group(_state, p):
    active = command("getent", "group", p["name"]).stdout.strip().split(":")
    return len(active) == 4 and active[2] == str(p["gid"]) and active[3].split(",") == [p["member"]]


def sudo_rules(_state, p):
    accept = command("sudo", "-n", "-l", "-U", p["name"], "--", "/usr/bin/systemctl", "status", p["unit"])
    refuse = command("sudo", "-n", "-l", "-U", p["name"], "--", "/usr/bin/id")
    return accept.returncode == 0 and refuse.returncode == 1


def umask(_state, p):
    command_line = ("set -e; temp=$(/usr/bin/mktemp -d); trap '/usr/bin/rm -r -- \"$temp\"' EXIT; "
                    ": >\"$temp/file\"; /usr/bin/mkdir -- \"$temp/dir\"; umask; "
                    "/usr/bin/stat -c '%a' -- \"$temp/file\" \"$temp/dir\"")
    active = actor("/usr/bin/bash", "--login", "-c", command_line)
    return active.returncode == 0 and active.stdout.splitlines() == [p["value"], "640", "750"]


def script_case(state, p):
    objective = p["objective"]
    # Le script apprenant ne s'exécute jamais sous l'UID du correcteur.
    path = state.work / p["path"]
    if not stat.S_ISREG(info(state.work, p["path"]).st_mode):
        return False
    values = choices(state.context, p, objective)
    alternative = [0, 12, 12, 19, 60, 2]
    for iteration, (values, threshold) in enumerate(((values, 20 + state.context["seed"] % 20), (alternative, 12))):
        if objective == "D03.01":
            for value in (values[0], threshold, max(0, threshold - 1)):
                expect = "OK" if value >= threshold else "LOW"
                out = actor("/usr/bin/bash", "--noprofile", "--norc", str(path), str(value), str(threshold))
                if out.returncode != 0 or out.stdout != expect + "\n":
                    return False
        elif objective == "D03.03":
            words = [f"part {values[0]}", f"zone {values[-1]}", "état", "part final"]
            out = actor("/usr/bin/bash", "--noprofile", "--norc", str(path), *words)
            if out.returncode or out.stdout != "".join(f"{n}:{word}\n" for n, word in enumerate(words, 1)):
                return False
        else:
            with tempfile.NamedTemporaryFile(mode="w", encoding="ascii") as fixture:
                final_newline = iteration == 0
                fixture.write("\n".join(map(str, values)) + ("\n" if final_newline else ""))
                fixture.flush()
                os.fchmod(fixture.fileno(), 0o644)
                out = actor("/usr/bin/bash", "--noprofile", "--norc", str(path), fixture.name)
                expect = str(sum(values)) if objective == "D03.02" else str(len(values) - int(not final_newline))
                if out.returncode or out.stdout != expect + "\n":
                    return False
    invalid = {"D03.01": ["non-numeric", "12"], "D03.02": ["/missing-ex200-data"], "D03.03": [],
               "D03.04": ["/missing-ex200-data"]}[objective]
    invalid_call = actor("/usr/bin/bash", "--noprofile", "--norc", str(path), *invalid)
    return invalid_call.returncode == 64 and not invalid_call.stdout


def rpm_matches(output_text, name, version):
    return output_text.splitlines() == [f"{name}|{version}"]


def installed(_state, p):
    query = command("rpm", "-q", "--queryformat", "%{NAME}|%{VERSION}-%{RELEASE}\\n", p["name"])
    if query.returncode != 0:
        return False
    if not rpm_matches(query.stdout, p["name"], p["version"]):
        return False
    companion = p["name"].removesuffix("-agent") + "-common"
    common = command("rpm", "-q", "--queryformat", "%{NAME}|%{VERSION}-%{RELEASE}\\n", companion)
    return (common.returncode == 0 and rpm_matches(common.stdout, companion, p["version"])
            and ("absent" not in p or command("rpm", "-q", p["absent"]).returncode == 1))


def parse_repo(document, identity, url, key):
    import configparser
    parser = configparser.ConfigParser(interpolation=None)
    try:
        parser.read_string(document)
        return (parser.sections() == [identity] and not parser.defaults()
                and parser[identity].get("baseurl") == url and parser[identity].get("enabled") == "1"
                and parser[identity].get("gpgcheck") == parser[identity].get("repo_gpgcheck") == "1"
                and parser[identity].get("gpgkey") == key and
                not {"mirrorlist", "metalink"} & parser[identity].keys())
    except (configparser.Error, KeyError):
        return False


def repo(state, p):
    cfg = Path("/etc/yum.repos.d") / p["file"]
    if not cfg.is_file() or cfg.is_symlink() or cfg.stat().st_size > 16384:
        return False
    host = state.ip("infra01", 4)
    url = f"http://{host}/lab/rpm/base"
    if not parse_repo(cfg.read_text(encoding="utf-8"), p["name"], url, p["key"]):
        return False
    keypath = Path(p["key"].removeprefix("file://"))
    require = state.context.get("rpm_fingerprint")
    if not require:
        raise InfraError("Empreinte de préparation du dépôt RPM absente")
    with tempfile.TemporaryDirectory(prefix="ex200-exam-gpg-") as home:
        gpg = ("gpg", "--no-options", "--batch", "--homedir", home)
        if not keypath.is_file() or keypath.is_symlink() or keypath.stat().st_size > 65536:
            return False
        key = command(*gpg, "--with-colons", "--show-keys", str(keypath))
        fingerprints = [row.split(":")[9] for row in key.stdout.splitlines() if row.startswith("fpr:")]
        if key.returncode or fingerprints != [require]:
            return False
        for suffix, limit in (("", 65536), (".asc", 8192)):
            path = "/lab/rpm/base/repodata/repomd.xml" + suffix
            code, data = state.http("infra01", 4, 80, path, max_bytes=limit)
            if code != 200 or not data or len(data) > limit:
                raise InfraError("Métadonnée ou signature de préparation absente")
            (Path(home) / ("repomd.xml" + suffix)).write_bytes(data)
        output(*gpg, "--import", str(keypath))
        signature = command(*gpg, "--verify", str(Path(home) / "repomd.xml.asc"), str(Path(home) / "repomd.xml"))
        if signature.returncode:
            raise InfraError("Signature de la métadonnée préparée invalide")
    return True


def flatpak_remote(state, p):
    expected = state.context.get("flatpak_fingerprint")
    if not expected:
        raise InfraError("Empreinte de préparation Flatpak absente")
    result = command("flatpak", "remotes", "--system", "--columns=name,url,options")
    rows = [fields for line in result.stdout.splitlines() if (fields := line.split()) and fields[0] == p["remote"]]
    url = f"http://{state.ip('infra01', 4)}/lab/flatpak/v1"
    if (result.returncode or len(rows) != 1 or len(rows[0]) < 2 or rows[0][1] != url
            or {"no-gpg-verify", "disabled"} & set(re.split(r"[,\s]+", " ".join(rows[0][2:])))):
        return False
    listing = output("ostree", "--repo=/var/lib/flatpak/repo", "remote", "gpg-list-keys", p["remote"])
    return re.findall(r"(?m)^\s*Key:\s+([A-F0-9]{40})\s*$", listing) == [expected]


def flatpak_app(_state, p):
    result = command("flatpak", "info", "--system", "--show-runtime", p["app"])
    origin = command("flatpak", "info", "--system", "--show-origin", p["app"])
    removable = command("flatpak", "list", "--system", "--app", "--columns=application")
    if (result.returncode or removable.returncode or origin.returncode or origin.stdout.strip() != p["remote"]
            or not result.stdout.strip().endswith("org.example.Ex200.Platform/x86_64/1")
            or p["remove"] in removable.stdout.splitlines()):
        return False
    app = actor("/usr/bin/flatpak", "run", "--system", p["app"])
    return app.returncode == 0 and app.stdout.strip() == f"EX200 {p['app'].split('.')[-1]} 1"


def service_matches(enabled, active, functional):
    return enabled == "enabled" and active == "active" and functional


def service(state, p):
    unit = p["unit"]
    active = command("systemctl", "is-active", unit).stdout.strip()
    enabled = command("systemctl", "is-enabled", unit).stdout.strip()
    if p.get("marker"):
        status = state.http("target", 4, p["port"], p.get("path", "/status.txt"))
        functional = status == (200, (p["marker"] + "\n").encode())
    elif "oneshot" in p:
        try:
            readable = Path(p["oneshot"])
            boot = next(int(line.split()[1]) for line in Path("/proc/stat").read_text().splitlines() if line.startswith("btime "))
            status = command("systemctl", "show", "-p", "Result", "-p", "ExecMainStatus",
                             "-p", "ExecMainStartTimestampMonotonic", unit)
            reported = dict(line.split("=", 1) for line in status.stdout.splitlines() if "=" in line)
            recorded = (reported.get("Result") == "success" and reported.get("ExecMainStatus") == "0"
                        and int(reported.get("ExecMainStartTimestampMonotonic", "0")) > 0)
            functional = (recorded and readable.stat().st_mtime >= boot and
                          readable.read_text(encoding="utf-8").strip() == p["value"])
        except OSError:
            functional = False
        return enabled == "enabled" and functional
    else:
        functional = True
    if p.get("enabled"):
        return service_matches(enabled, active, functional)
    return active == "active" and functional


def timer(state, p):
    unit = p["unit"]
    timer_unit = unit + ".timer"
    if not service(state, {"unit": timer_unit, "enabled": True}):
        return False
    configured = output("systemctl", "show", "-p", "TimersCalendar", "--value", timer_unit)
    if re.search(rf"\*:\*:{p['second']} UTC\b", configured) is None:
        return False
    record = command("journalctl", "--no-pager", "-b", state.boot, "-o", "cat", "-n", "25", "-u", unit + ".service")
    return record.returncode == 0 and p["message"] in record.stdout.splitlines()


def journal(state, p):
    boot = state.previous_boot if p.get("previous") and state.previous_boot else state.boot
    events = command("journalctl", "--no-pager", "-o", "json", "-n", "10", "-b", boot,
                     "MESSAGE=" + p["message"], "SYSLOG_IDENTIFIER=" + p["identifier"])
    if events.returncode != 0:
        return False
    identifier = boot.replace("-", "")
    return any(row.get("_BOOT_ID") == identifier and row.get("MESSAGE") == p["message"]
               for line in events.stdout.splitlines() if (row := json.loads(line)))


def tune(_state, p):
    return (command("tuned-adm", "active").stdout.strip() == f"Current active profile: {p['profile']}"
            and command("tuned-adm", "verify").returncode == 0)


def boot_target(_state, p):
    return (output("systemctl", "get-default").strip() == p["target"]
            and command("systemctl", "is-active", p["target"]).stdout.strip() == "active")


def kernel_arg(state, p):
    configured = output("grubby", "--info=DEFAULT")
    args = re.findall(r'(?m)^args="([^"]*)"', configured)
    return (len(args) == 1 and p["arg"] in args[0].split() and
            (not state.previous_boot or p["arg"] in Path("/proc/cmdline").read_text().split()))


def time_peer(state, _p):
    source = state.ip("infra01", 4)
    rows = [line.split(",") for line in output("chronyc", "-n", "-c", "sources").splitlines()]
    tracking = output("chronyc", "-n", "-c", "tracking").strip().split(",")
    return (sum(row[:4] == ["^", "*", source, "10"] and len(row) >= 7 and int(row[5], 8) > 0
                and 0 <= int(row[6]) <= 130 for row in rows) == 1
            and len(tracking) == 14 and tracking[2] == "11" and tracking[-1] == "Normal"
            and abs(float(tracking[4])) < 0.1)


def profile_matches(values, expected_uuid, interface, ipv4, ipv6, name):
    return (values.get("active") == f"{expected_uuid}:{interface}" and values.get("id") == name
            and values.get("autoconnect") == "yes" and values.get("method4") == values.get("method6") == "manual"
            and values.get("ipv4") == ipv4 and values.get("ipv6") == ipv6
            and values.get("default4") == values.get("default6") == "yes")


def network(state, p):
    record = state.context["target"]
    interface = record["interface"]
    active = [line for line in output("nmcli", "-t", "--escape", "no", "-f", "UUID,DEVICE",
                                      "connection", "show", "--active").splitlines() if line.endswith(":" + interface)]
    if len(active) != 1:
        return False
    uuid = active[0].split(":")[0]
    fields = ("connection.id", "connection.autoconnect", "ipv4.method", "ipv6.method", "ipv4.addresses",
              "ipv6.addresses", "ipv4.never-default", "ipv6.never-default")
    props = output("nmcli", "--escape", "no", "-g", ",".join(fields), "con", "show", "uuid", uuid).splitlines()
    values = dict(zip(("id", "autoconnect", "method4", "method6", "ipv4", "ipv6", "default4", "default6"), props))
    values["active"] = active[0]
    return profile_matches(values, uuid, interface, record["ipv4"], record["ipv6"], p["profile"])


def dns(state, p):
    name = p["name"]
    for row in Path("/etc/hosts").read_text(encoding="utf-8").splitlines():
        if name in row.split("#", 1)[0].split()[1:]:
            return False
    for family, rr in ((4, "A"), (6, "AAAA")):
        expected = ipaddress.ip_address(state.ip("target", family))
        nss = command("getent", f"ahostsv{family}", name)
        if nss.returncode or {ipaddress.ip_address(row.split()[0]) for row in nss.stdout.splitlines()} != {expected}:
            return False
        for ns in ([], ["@" + state.ip("infra01", family)]):
            direct = output("dig", "+short", "+time=2", "+tries=1", *ns, name + ".", rr).splitlines()
            if {ipaddress.ip_address(line) for line in direct if line} != {expected}:
                return False
    return output("hostnamectl", "--static").strip() == name


def firewall(state, p):
    interface = state.context["target"]["interface"]
    zone = command("firewall-cmd", "--get-zone-of-interface=" + interface)
    if zone.returncode != 0 or zone.stdout.strip() != p["zone"]:
        return False
    scope = ["--zone=" + p["zone"], "--query-port=" + str(p["port"]) + "/tcp"]
    seen = [command("firewall-cmd", *flags, *scope).returncode for flags in ([], ["--permanent"])]
    return seen == [0, 0]


def selinux_mode(_state, _p):
    return (output("getenforce").strip() == "Enforcing" and
            re.findall(r"(?m)^SELINUX=(\w+)\s*$", Path("/etc/selinux/config").read_text()) == ["enforcing"] and
            not {"selinux=0", "enforcing=0"} & set(Path("/proc/cmdline").read_text().split()))


def selinux_context(_state, p):
    actual = command("stat", "-c", "%C", "--", p["path"]).stdout.strip().split(":")
    if len(actual) < 4 or actual[2] != "httpd_sys_content_t":
        return False
    if p.get("policy"):
        return command("matchpathcon", "-V", p["path"]).returncode == 0
    return httpd_confined()


def httpd_confined():
    pid = command("systemctl", "show", "--property=MainPID", "--value", "httpd.service").stdout.strip()
    return bool(re.fullmatch(r"[1-9][0-9]*", pid) and ":httpd_t:" in Path(f"/proc/{pid}/attr/current").read_text())


def port_label(rows, port):
    for line in rows.splitlines():
        parts = line.split(maxsplit=2)
        if len(parts) != 3 or parts[:2] != ["http_port_t", "tcp"]:
            continue
        for value in parts[2].replace(" ", "").split(","):
            start, _, end = value.partition("-")
            if start.isdecimal() and (end.isdecimal() or not end) and int(start) <= port <= int(end or start):
                return True
    return False


def selinux_port(state, p):
    return selinux_mode(state, p) and httpd_confined() and port_label(
        output("semanage", "port", "-l", "-C"), p["port"]) and state.http(
        "target", 4, p["port"], "/probe.txt") == (200, (p["marker"] + "\n").encode())


def persistent_relay(policy):
    return any(re.match(r"\s*httpd_can_network_relay\s+\(\s*on\s*,\s*on\s*\)", row)
               for row in policy.splitlines())


def selinux_relay(state, p):
    enabled = output("getsebool", "httpd_can_network_relay", "httpd_can_network_connect")
    persistent = output("semanage", "boolean", "-l", "-C")
    return (selinux_mode(state, p) and httpd_confined()
            and "httpd_can_network_relay --> on" in enabled and "httpd_can_network_connect --> off" in enabled
            and persistent_relay(persistent)
            and state.http("target", 4, p["port"], "/relay/probe.txt") == (200, (p["backend"] + "\n").encode())
            and state.http("target", 4, p["port"], "/holdback.txt")[0] == 403)
