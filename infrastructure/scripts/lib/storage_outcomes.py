#!/usr/bin/env python3
"""Résultats attendus des scénarios P17 à P19, distincts des identités approuvées."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys

from storage_model import require
from storage_probe import command, load_private

MIB = 1024**2
GPT_LINUX = "0fc63daf-8483-4772-8e79-3d69d8477de4"
GPT_BASIC = "ebd0a0a2-b9e5-4433-87c0-68b6b72699c7"
GPT_LVM = "e6d6d379-f507-44c2-a23c-238f2a3df928"
GPT_SWAP = "0657fd6d-a4ab-43c4-84e5-0933c84b4f4f"
LAYOUT = {
    "guided": {"p17": (256, 512, 768), "p18": (512, 768, 1024, 1536), "p19": (512, 512, 1024, 256)},
    "autonomous": {"p17": (384, 640, 1024), "p18": (768, 768, 1536, 2048), "p19": (768, 640, 1536, 384)},
    "challenge": {"p17": (512, 768, 1536), "p18": (1024, 1024, 2048, 2560), "p19": (1024, 768, 2048, 512)},
}


def one_fs(node, kind):
    found = [sig["uuid"] for sig in node["signatures"] if sig["type"] == kind and sig["uuid"]]
    require(len(found) == 1 and len(node["signatures"]) == 1, f"Signature {kind} et UUID uniques requis")
    return found[0]


def partition(node, number, size, kind):
    require(node["type"] == "part" and node["number"] == number and node["parttype"] == kind
            and node["bytes"] == size * MIB and node["start_bytes"] >= MIB and node["start_bytes"] % MIB == 0,
            "Numéro, GUID de type, alignement ou taille de partition inattendus")


def mounted_as(node, target, kind, opts):
    entries = node["mounts"]
    require(len(entries) == 1 and entries[0]["target"] == target and entries[0]["type"] == kind
            and set(opts) <= set(entries[0]["options"]), "Montage exact et options manquants")


def witness(node, target, expected):
    require(len(expected) == 64 and all(char in "0123456789abcdef" for char in expected), "SHA-256 de référence requis")
    path = Path(target) / "witness.txt"
    fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(stream.fileno())
        device = f"{os.major(info.st_dev)}:{os.minor(info.st_dev)}"
        require(stat.S_ISREG(info.st_mode) and info.st_size <= MIB and device == node["devno"],
                "Témoin d’un autre système de fichiers ou type inattendu")
        data = stream.read(MIB + 1)
    require(len(data) <= MIB and hashlib.sha256(data).hexdigest() == expected, "Empreinte témoin divergente")


def p17(state, sizes, test, phase):
    refs = ("ex200-fat", "ex200-docs", "ex200-data")
    kinds = ("vfat", "ext4", "xfs")
    if test == "geometry":
        require(set(state) == {"storage_a", "storage_b", "vgs", "pvs", "objects", *refs}, "Topologie P17 inattendue")
        require(state["storage_a"]["table"] == "gpt" and not state["storage_b"]["signatures"], "GPT A et B vierge attendus")
        previous_end = MIB
        for idx, (ref, size, kind) in enumerate(zip(refs, sizes, (GPT_BASIC, GPT_LINUX, GPT_LINUX)), 1):
            node = state[ref]
            partition(node, idx, size, kind)
            require(node["parents"] == [state["storage_a"]["devno"]] and node["start_bytes"] >= previous_end,
                    "Partition d’un autre disque ou chevauchement de zones")
            previous_end = node["start_bytes"] + node["bytes"]
        require(previous_end < state["storage_a"]["bytes"], "Partition au-delà du dernier espace GPT")
    elif test == "formats":
        uuids = [one_fs(state[ref], kind).lower() for ref, kind in zip(refs, kinds)]
        require(len(set(uuids)) == len(uuids), "UUID de FS dupliqué")
    else:
        for ref, kind in zip(refs, kinds):
            node = state[ref]
            if phase == "unmounted":
                require(not node["mounts"], "Partition toujours montée")
            else:
                mounted_as(node, f"/mnt/ex200-p17-{kind}", kind, ("rw", "nodev", "nosuid"))


def p18(state, sizes, test, before, scenario):
    refs = ("ex200-xfs", "ex200-ext4")
    vg = f"ex200-p18-{scenario}"
    if test == "topology":
        require(set(state) == {"storage_a", "storage_b", "pvs", "vgs", "objects", *refs}, "LV en trop ou manquant")
        require({row["ref"] for row in state["pvs"]} == {"storage_a", "storage_b"}
                and {row["vg"] for row in state["pvs"]} == {vg}, "Deux PV de lab dans le groupe attendu requis")
        require(len(state["vgs"]) == 1 and state["vgs"][0]["pe_bytes"] == 4 * MIB, "VG ou tailles d’extent inattendus")
    elif test == "sizes":
        for ref, size in zip(refs, sizes[2:]):
            require(state[ref]["type"] == "lvm" and state[ref]["bytes"] == size * MIB, "Taille LV différente de la cible")
    else:
        for ref, kind, initial, final in zip(refs, ("xfs", "ext4"), sizes[:2], sizes[2:]):
            node, target = state[ref], f"/mnt/ex200-p18-{kind}"
            one_fs(node, kind)
            mounted_as(node, target, kind, ("rw", "nodev", "nosuid"))
            if test == "witness":
                witness(node, target, before[ref]["sha256"])
            else:
                fs = os.statvfs(target)
                fs_bytes = fs.f_frsize * fs.f_blocks
                previous = before[ref]["fs_bytes"]
                require(initial * MIB * 0.85 <= previous <= initial * MIB and
                        final * MIB * 0.9 <= fs_bytes <= node["bytes"] and fs_bytes > previous,
                        "Croissance du système de fichiers non observable")


def fstab_index(prefix):
    table = json.loads(command("findmnt", "--fstab", "--json", "--list",
                               "--output", "SOURCE,TARGET,FSTYPE,OPTIONS"))
    result = {}
    for entry in table["filesystems"]:
        target = entry["target"]
        if not (target and target.startswith(prefix) or entry["fstype"] == "swap"):
            continue
        key = entry["source"] if entry["fstype"] == "swap" else target
        require(key not in result, "Entrée fstab dupliquée")
        result[key] = entry
    return result


def fstab_mount_matches(row, source, kind):
    opts = set(row["options"].split(","))
    return (row["source"] == source and row["fstype"] == kind and {"nodev", "nosuid"} <= opts
            and not opts & {"noauto", "ro", "x-systemd.automount"})


def preserved_fstab(baseline, current, targets, swap_source, *, baseline_has_lab=False):
    def entries(document, ignore_lab):
        result = []
        for line in document.splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            fields = line.split()
            require(len(fields) >= 4, "Entrée fstab illisible")
            belongs = fields[1] in targets or (fields[0] == swap_source and fields[2] == "swap")
            if ignore_lab and belongs:
                continue
            result.append(fields)
        return result
    return entries(baseline, baseline_has_lab) == entries(current, True)


def load_fstab_baseline(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(stream.fileno())
        require(stat.S_ISREG(info.st_mode) and info.st_uid == info.st_gid == 0
                and stat.S_IMODE(info.st_mode) == 0o600 and info.st_size <= 65536,
                "Référence fstab initiale privée et bornée requise")
        data = stream.read(65537)
        require(len(data) <= 65536, "Référence fstab trop volumineuse")
    return data.decode("utf-8")


def p19(state, sizes, test, before, scenario):
    base, extra, lv, swap = (state[ref] for ref in ("ex200-base", "ex200-extra", "ex200-volume", "ex200-swap"))
    pv = state["ex200-pv"]
    targets = ("/mnt/ex200-p19-base", "/mnt/ex200-p19-extra", "/mnt/ex200-p19-lv")
    options = ("nodev", "nosuid", "rw")
    if test == "topology":
        require(set(state) == {"storage_a", "storage_b", "vgs", "pvs", "objects",
                               "ex200-base", "ex200-extra", "ex200-pv", "ex200-volume", "ex200-swap"}, "Objets P19 inattendus")
        require(state["storage_a"]["table"] == state["storage_b"]["table"] == "gpt", "Deux tables GPT attendues")
        partition(base, 1, sizes[0], GPT_LINUX)
        partition(extra, 2, sizes[1], GPT_LINUX)
        require(base["parents"] == extra["parents"] == [state["storage_a"]["devno"]], "Partitions A divergentes")
        partition(pv, 1, 4096, GPT_LVM)
        require(pv["parents"] == [state["storage_b"]["devno"]], "PV du disque B requis")
        require(lv["type"] == "lvm" and lv["bytes"] == sizes[2] * MIB and lv["parents"] == [pv["devno"]],
                "LV ajouté incompatible")
        require([row["name"] for row in state["vgs"]] == [f"ex200-p19-{scenario}"], "VG de scénario requis")
        if scenario == "guided":
            partition(swap, 2, sizes[3], GPT_SWAP)
            require(swap["parents"] == [state["storage_b"]["devno"]], "Swap hors du disque B")
        else:
            require(swap["type"] == "lvm" and swap["bytes"] == sizes[3] * MIB
                    and swap["parents"] == [pv["devno"]], "Swap LV incompatible")
    elif test == "mounts":
        for node, target, kind in zip((base, extra, lv), targets, ("ext4", "xfs", "ext4")):
            one_fs(node, kind)
            mounted_as(node, target, kind, options)
            fs = os.statvfs(target)
            require(node["bytes"] * 0.9 <= fs.f_frsize * fs.f_blocks <= node["bytes"],
                    "Capacité du système de fichiers différente du stockage livré")
    elif test == "swap":
        one_fs(swap, "swap")
        require(swap["swap"], "Swap non activée")
    elif test == "witness":
        witness(base, targets[0], before["ex200-base"]["sha256"])
    else:
        table = fstab_index("/mnt/ex200-p19-")
        label = f"E19{scenario[0].upper()}EXTRA"
        require(command("blkid", "-p", "-s", "LABEL", "-o", "value", "--", extra["path"]).strip() == label,
                "Label XFS inattendu")
        sources = (f"UUID={one_fs(base, 'ext4')}", f"LABEL={label}", f"UUID={one_fs(lv, 'ext4')}")
        for target, source, kind in zip(targets, sources, ("ext4", "xfs", "ext4")):
            row = table[target]
            require(fstab_mount_matches(row, source, kind), "Déclaration fstab incompatible")
        key = f"UUID={one_fs(swap, 'swap')}"
        require(table[key]["fstype"] == "swap" and "noauto" not in table[key]["options"].split(","),
                "Swap fstab incompatible")
        require(preserved_fstab(load_fstab_baseline(before["fstab_baseline"]),
                                Path("/etc/fstab").read_text(encoding="utf-8"), set(targets), key),
                "Entrée fstab préexistante modifiée, manquante ou déplacée")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", choices=("p17", "p18", "p19"))
    parser.add_argument("scenario", choices=tuple(LAYOUT))
    parser.add_argument("test")
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--phase", choices=("mounted", "unmounted"), default="mounted")
    args = parser.parse_args()
    state = json.load(sys.stdin)
    inv = load_private(args.inventory)
    sizes = LAYOUT[args.scenario][args.project]
    if args.project == "p17":
        p17(state, sizes, args.test, args.phase)
    elif args.project == "p18":
        p18(state, sizes, args.test, inv["stage"].get("before", {}), args.scenario)
    else:
        p19(state, sizes, args.test, inv["stage"].get("before", {}), args.scenario)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Contrôle stockage : {error}", file=sys.stderr)
        sys.exit(1)
