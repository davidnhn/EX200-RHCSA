#!/usr/bin/env python3
"""Mesure en lecture seule l’état des deux médias d’exercice d’une VM inscrite."""
import argparse
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys

COMMAND_ENV = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"}

# Le lanceur direct du prévol suit la même chaîne que les validateurs Bash.
if __name__ == "__main__" and getattr(os, "geteuid", lambda: -1)() == 0:
    directory = Path(__file__).resolve().parent
    course = Path("/usr/local/libexec/ex200/course")
    if directory != course / "infrastructure/scripts/lib" or subprocess.run(
        ["/usr/bin/bash", "-c", 'source "$1"; lab_require_trusted_code "$2"', "bash",
         str(directory / "trusted-root.sh"), str(course)], check=False, timeout=15, env=COMMAND_ENV
    ).returncode != 0:
        sys.exit(3)

from storage_model import BY_ID, closure, hardware, require, validate

SYS = Path("/sys/class/block")


def command(*args):
    return subprocess.check_output(args, timeout=15, text=True, env=COMMAND_ENV)


def decimal(value):
    text = str(value).strip()
    require(re.fullmatch(r"[0-9]+(?:[.]0+)?", text), "Valeur de taille ou de décompte illisible")
    return int(text.split(".")[0])


def stable_device(path):
    info = os.stat(path)
    require(stat.S_ISBLK(info.st_mode), "Référence de bloc requise")
    return f"{os.major(info.st_rdev)}:{os.minor(info.st_rdev)}"


def kernel_dev(sysnode):
    return (sysnode / "dev").read_text(encoding="ascii").strip()


def kernel_graph():
    fields = "KNAME,PATH,TYPE,SIZE,MAJ:MIN,UUID,LABEL,PARTUUID,PARTTYPE,PTTYPE,START"
    output = json.loads(command("lsblk", "--list", "--json", "--bytes", "--output", fields))
    nodes = {}
    for entry in output["blockdevices"]:
        kernel = Path(entry["kname"]).name
        sysnode = SYS / kernel
        devno = kernel_dev(sysnode)
        require(devno == entry["maj:min"] and stable_device(entry["path"]) == devno,
                "Graphe bloc instable ou incomplet")
        number_file = sysnode / "partition"
        slaves = sysnode / "slaves"
        parents = [kernel_dev(path) for path in slaves.iterdir()] if slaves.is_dir() else []
        if number_file.is_file():
            parents.append(kernel_dev(sysnode.resolve(strict=True).parent))
        nodes[devno] = {
            "path": entry["path"], "type": entry["type"], "bytes": decimal(entry["size"]),
            "uuid": entry.get("uuid") or "", "label": entry.get("label") or "",
            "partuuid": entry.get("partuuid") or "", "parttype": entry.get("parttype") or "",
            "table": entry.get("pttype") or "", "number": int(number_file.read_text()) if number_file.is_file() else None,
            "logical_sector": int((sysnode / "queue/logical_block_size").read_text()) if entry["type"] == "disk" else None,
            "start_bytes": int((sysnode / "start").read_text()) * 512 if number_file.is_file() else None,
            "parents": sorted(parents), "holders": [kernel_dev(path) for path in (sysnode / "holders").iterdir()],
        }
    require(all(set(node["parents"] + node["holders"]) <= nodes.keys() for node in nodes.values()),
            "Ascendance ou dépendance absente du graphe")
    for devno, node in nodes.items():
        require(all(devno in nodes[key]["parents"] for key in node["holders"]), "Dépendance du noyau incohérente")
    return nodes


def mounted():
    raw = json.loads(command("findmnt", "--json", "--list", "--output", "MAJ:MIN,TARGET,SOURCE,FSTYPE,OPTIONS,FSROOT"))
    return [{"devno": row["maj:min"], "target": row["target"], "source": row["source"],
             "type": row["fstype"], "options": row["options"].split(","), "root": row["fsroot"]}
            for row in raw["filesystems"]]


def swap_devices():
    rows = Path("/proc/swaps").read_text().splitlines()
    result = set()
    for line in rows[1:]:
        field = line.split()[0]
        path = re.sub(r"\\([0-7]{3})", lambda match: chr(int(match.group(1), 8)), field)
        info = os.stat(path)
        # Une swapfile consomme aussi le périphérique de son système de fichiers.
        device = info.st_rdev if stat.S_ISBLK(info.st_mode) else info.st_dev
        result.add(f"{os.major(device)}:{os.minor(device)}")
    return result


def signatures(path):
    data = json.loads(command("wipefs", "--no-act", "--json", "--output", "TYPE,UUID", "--", path))
    return [{"type": row["type"], "uuid": row["uuid"] or ""} for row in data["signatures"]]


def lvm_report(tool, fields, key, *, segments=False):
    mode = ["--segments"] if segments else []
    report = json.loads(command(tool, "--readonly", "--nohints", "--reportformat", "json",
                                "--units", "b", "--nosuffix", *mode, "--options", fields))
    return [row for section in report["report"] for row in section[key]]


def lvm_reports():
    pvs = []
    for row in lvm_report("pvs", "pv_name,pv_uuid,vg_name,vg_uuid", "pv"):
        path = row["pv_name"]
        devno = None if path in {"", "[unknown]", "unknown device"} else stable_device(path)
        pvs.append({"devno": devno, "uuid": row["pv_uuid"], "vg": row["vg_name"], "vg_uuid": row["vg_uuid"]})
    vgs = [{"name": row["vg_name"], "uuid": row["vg_uuid"], "pv_count": decimal(row["pv_count"]),
            "lv_count": decimal(row["lv_count"]), "pe_bytes": decimal(row["vg_extent_size"]),
            "missing": decimal(row["vg_missing_pv_count"])}
           for row in lvm_report("vgs", "vg_name,vg_uuid,pv_count,lv_count,vg_extent_size,vg_missing_pv_count", "vg")]
    lvs = {}
    for row in lvm_report("lvs", "lv_name,lv_uuid,lv_path,vg_name,vg_uuid,segtype", "seg", segments=True):
        path = row["lv_path"]
        devno = stable_device(path) if path and Path(path).exists() else None
        entry = lvs.setdefault(row["lv_uuid"], {"devno": devno, "uuid": row["lv_uuid"], "name": row["lv_name"],
                                               "vg": row["vg_name"], "vg_uuid": row["vg_uuid"], "segments": set()})
        require(entry["devno"] == devno and entry["vg_uuid"] == row["vg_uuid"], "Rapport LV contradictoire")
        entry["segments"].add(row["segtype"])
    return pvs, vgs, list(lvs.values())


def concurrent_uses(exercise, mounts):
    """Refuse les montages supplémentaires visibles et les accès bruts ouverts."""
    expected = {(row["devno"], row["root"], row["target"]) for row in mounts}
    namespaces = set()
    for process in Path("/proc").iterdir():
        if not process.name.isdecimal():
            continue
        try:
            namespace = (process / "ns/mnt").stat().st_ino
            if namespace not in namespaces:
                records = (process / "mountinfo").read_text(errors="surrogateescape").splitlines()
                for record in records:
                    _, _, devno, root, target, *_ = record.split()
                    if devno in exercise:
                        require((devno, root, target) in expected, "Montage étranger dans un espace de noms")
                namespaces.add(namespace)
            for fd in (process / "fd").iterdir():
                try:
                    info = fd.stat()
                except FileNotFoundError:
                    continue
                if stat.S_ISBLK(info.st_mode):
                    devno = f"{os.major(info.st_rdev)}:{os.minor(info.st_rdev)}"
                    require(devno not in exercise, "Descripteur bloc ouvert sur un média d’exercice")
        except (FileNotFoundError, ProcessLookupError):
            # Un processus ou son descripteur peut disparaître durant la lecture.
            continue


def observe_storage(inventory, lab, dmi, role="server01"):
    nodes, mounts = kernel_graph(), mounted()
    system_targets = {"/", "/boot", "/boot/efi", "/usr", "/var", "/home"}
    system = [row["devno"] for row in mounts if row["target"] in system_targets]
    require(any(row["target"] == "/" and row["devno"] in nodes for row in mounts), "Source réelle de / indéterminée")
    aliases = {}
    for disk in inventory["disks"].values():
        path = disk["by_id"]
        require(BY_ID.fullmatch(path) and Path(path).is_symlink(), "Lien by-id réel requis")
        devno = stable_device(path)
        aliases[path] = devno
        props = dict(line.split("=", 1) for line in command("udevadm", "info", "--query=property",
                                                         f"--name={nodes[devno]['path']}").splitlines() if "=" in line)
        nodes[devno].update(serial=props.get("ID_SERIAL_SHORT", ""), id_path=props.get("ID_PATH", ""))

    observed = {"nodes": nodes, "system": system, "by_id": aliases, "mounts": mounts}
    devices, _, children = hardware(inventory, observed, lab, dmi, role)
    exercise = closure(devices.values(), children)
    for devno in exercise:
        nodes[devno]["signatures"] = signatures(nodes[devno]["path"])
    observed["pvs"], observed["vgs"], observed["lvs"] = lvm_reports()
    observed["swaps"] = swap_devices()
    concurrent_uses(exercise, mounts)
    return observed, devices


def inspect(inventory, lab, dmi, idle):
    observed, _ = observe_storage(inventory, lab, dmi)
    result = validate(inventory, observed, lab, dmi, idle)
    for row in result.values():
        require(stable_device(row["path"]) == row["devno"], "Référence bloc modifiée durant la lecture")
    require(mounted() == observed["mounts"] and swap_devices() == observed["swaps"],
            "Montage ou swap modifié durant la lecture")
    result["vgs"] = [row for row in observed["vgs"] if row["name"] in {v["name"] for v in inventory["stage"]["vgs"]}]
    result["pvs"] = inventory["stage"]["pvs"]
    result["objects"] = inventory["stage"]["objects"]
    return result


def load_private(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(stream.fileno())
        require(stat.S_ISREG(info.st_mode) and info.st_uid == 0 and info.st_gid == 0 and stat.S_IMODE(info.st_mode) == 0o600,
                "Inventaire privé root:root, mode 0600 requis")
        data = stream.read(128 * 1024 + 1)
        require(len(data) <= 128 * 1024, "Inventaire trop volumineux")
        return json.loads(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("lab")
    parser.add_argument("dmi")
    parser.add_argument("--idle", metavar="OBJET")
    args = parser.parse_args()
    try:
        # Garde obligatoire même lorsque l'entrée Python est appelée directement.
        lib = Path(__file__).resolve().parent
        subprocess.run(["bash", "-c", 'source "$1"; source "$2"; lab_require_target "$3" server01 "$4"',
                        "bash", str(lib / "common.sh"), str(lib / "environment.sh"), args.lab, args.dmi],
                       check=True, timeout=10, env=COMMAND_ENV)
        state = inspect(load_private(args.inventory), args.lab, args.dmi, args.idle)
        print(json.dumps(state))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.SubprocessError) as error:
        print(f"REFUS stockage : {error}", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
