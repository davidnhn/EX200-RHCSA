"""Contexte attesté des deux profils VirtualBox, indépendant des énoncés."""
import ipaddress
import json
import os
from pathlib import Path
import re
import stat
import subprocess
from uuid import UUID

COURSE = Path("/usr/local/libexec/ex200/course")
LIMIT = 1024 * 1024
PROFILES = {
    "training": ("rhcsa-lab", "server01", "10.200.10", "fd52:4853:4100:10", "11"),
    "exam": ("rhcsa-exam", "exam01", "10.200.20", "fd52:4853:4100:20", "21"),
}
ROLES = ("infra01", "server02")
MAC = re.compile(r"(?:[a-fA-F0-9]{2}:){5}[a-fA-F0-9]{2}")
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{11,63}")


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def private_json(path):
    pathname = Path(path)
    require(pathname.is_absolute() and pathname.parent.resolve() == pathname.parent,
            "Chemin privé absolu sans parent redirigé requis")
    fd = os.open(pathname, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as stream:
        props = os.fstat(stream.fileno())
        require(stat.S_ISREG(props.st_mode) and props.st_uid == props.st_gid == 0
                and stat.S_IMODE(props.st_mode) == 0o600 and props.st_nlink == 1, "Preuve privée root:root 0600 requise")
        payload = stream.read(LIMIT + 1)
    require(len(payload) <= LIMIT, "Preuve privée trop volumineuse")
    return json.loads(payload, object_pairs_hook=unique_keys)


def unique_keys(pairs):
    fields = dict(pairs)
    require(len(fields) == len(pairs), "Clé JSON dupliquée")
    return fields


def expected_addresses(mode, role):
    segment, target, ip4, ip6, last = PROFILES[mode]
    suffix = {target: last, "infra01": "10", "server02": "12"}[role]
    return (segment, f"{ip4}.{suffix}/24", f"{ip6}::{suffix}/64")


def uuid(value):
    return str(UUID(value))


def validated_context(context, expected_mode=None, exam=None):
    mode = context["mode"]
    require(context["schema"] == (2 if mode == "exam" else 1) and mode in PROFILES
            and (expected_mode is None or mode == expected_mode),
            "Mode de lab incorrect")
    profile, target, *_ = PROFILES[mode]
    require(context["profile"] == profile and context["role"] == target and LABEL.fullmatch(context["lab_id"]),
            "Profil, rôle ou lab incompatible")
    if mode == "exam":
        require(re.fullmatch(r"EX0[1-8]", context["exam"]) and (exam is None or context["exam"] == exam)
                and LABEL.fullmatch(context["attempt"]) and context["policy"] in {"learning", "exam"}
                and type(context["seed"]) is int and 0 <= context["seed"] < 2**31, "Identité de tentative non valide")
        start, end = context["window"]["start"], context["window"]["end"]
        require(re.fullmatch(r"[a-f0-9]{40}", context["course_commit"])
                and re.fullmatch(r"\d{4}\.\d{2}\.\d{2}\.\d+", context["subject_version"])
                and set(context["window"]) == {"start", "end"} and type(start) is type(end) is int
                and 0 < start < end and end - start <= 7 * 86400, "Version ou fenêtre de tentative non attestée")
    elif any(key in context for key in ("exam", "attempt", "seed", "policy")):
        raise ValueError("Identité d’examen dans un contexte de formation")
    require(set(context["peers"]) == set(ROLES), "Identités des deux pairs requises")
    all_ids, all_macs = set(), set()
    for role, record in ((target, context["target"]), *context["peers"].items()):
        _, ipv4, ipv6 = expected_addresses(mode, role)
        require(ipaddress.ip_interface(record["ipv4"]) == ipaddress.ip_interface(ipv4)
                and ipaddress.ip_interface(record["ipv6"]) == ipaddress.ip_interface(ipv6), "Adresse interprofil refusée")
        require(re.fullmatch(r"[a-zA-Z0-9_.-]{1,15}", record["interface"]) and record["interface"] != "lo"
                and MAC.fullmatch(record["mac"]), "Carte inventoriée requise")
        dmi = uuid(record["dmi"])
        mac = record["mac"].lower()
        require(dmi not in all_ids and mac not in all_macs, "Identités ou MAC de pairs en double")
        all_ids.add(dmi)
        all_macs.add(mac)
        snap = record["snapshot"]
        require(snap["verified"] is True and snap["name"].strip() and uuid(snap["uuid"]), "Snapshot attesté requis")
    storage = context.get("storage")
    if storage is not None:
        require(Path(storage).is_absolute(), "Inventaire de stockage privé requis")
    return context


def guard_role(context, role, course=COURSE, *, network=True):
    record = context["target"] if role == context["role"] else context["peers"][role]
    lib = course / "infrastructure/scripts/lib"
    env = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"}
    identity = subprocess.run(
        ["/usr/bin/bash", "-c", 'source "$1"; source "$2"; source "$3"; lab_require_trusted_code "$7" && lab_require_target "$4" "$5" "$6"',
         "bash", str(lib / "common.sh"), str(lib / "environment.sh"), str(lib / "trusted-root.sh"),
         context["lab_id"], role, record["dmi"], str(course)], timeout=15, env=env)
    if identity.returncode != 0:
        return False
    if not network:
        return True
    return network_status(context, role, course) == 0


def network_status(context, role, course=COURSE):
    record = context["target"] if role == context["role"] else context["peers"][role]
    script = course / "infrastructure/scripts/lib/network-check.py"
    result = subprocess.run(
        ["/usr/bin/python3", "-Es", str(script), "--classify", record["interface"], record["mac"],
         record["ipv4"], record["ipv6"]], timeout=20, env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"})
    return result.returncode


def attempt_binding(context, storage_id):
    return {"exam": context["exam"], "attempt": context["attempt"], "seed": context["seed"],
            "policy": context["policy"], "lab_id": context["lab_id"], "dmi": uuid(context["target"]["dmi"]),
            "profile": context["profile"], "snapshot": uuid(context["target"]["snapshot"]["uuid"]),
            "subject_version": context["subject_version"], "course_commit": context["course_commit"],
            "window": context["window"],
            "peers": {role: {"dmi": uuid(item["dmi"]), "snapshot": uuid(item["snapshot"]["uuid"]),
                             "mac": item["mac"].lower(), "ipv4": item["ipv4"], "ipv6": item["ipv6"]}
                      for role, item in context["peers"].items()}, "storage_id": storage_id}
