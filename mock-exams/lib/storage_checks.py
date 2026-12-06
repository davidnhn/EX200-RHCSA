"""Critères indépendants pour deux VDI déjà qualifiés sur exam01."""
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import time

from checks import COURSE, InfraError, actor, command, output, read_payload
from evidence import inside
from grading import digest, result
from storage_model import identifiers_unique, require
from storage_outcomes import GPT_BASIC, GPT_LINUX, GPT_LVM, GPT_SWAP, MIB, fstab_mount_matches, preserved_fstab

PART_TYPES = {"exchange": GPT_BASIC, "keep": GPT_LINUX, "data": GPT_LINUX, "swap": GPT_SWAP, "pv1": GPT_LVM, "pv2": GPT_LVM}


def partition(nodes, parent, index, size, label):
    choices = [(key, node) for key, node in nodes.items() if node["type"] == "part"
               and node["parents"] == [parent] and node["number"] == index]
    if len(choices) != 1:
        return None
    devno, node = choices[0]
    if (node["bytes"] != size * MIB or node["parttype"] != PART_TYPES[label] or
            not node["partuuid"] or not node["start_bytes"] or node["start_bytes"] % MIB):
        return None
    return devno


def filesystem_id(nodes, device, filesystem):
    found = [sig["uuid"] for sig in nodes[device]["signatures"] if sig["type"] == filesystem and sig["uuid"]]
    return found[0] if len(found) == len(nodes[device]["signatures"]) == 1 else None


def storage_graph(observed, hardware, plan):
    nodes = observed["nodes"]
    slots = {(hardware[role], number): label for label, (role, number, _) in plan["parts"].items()}
    devices = {}
    extras = []
    for devno, node in nodes.items():
        if node["type"] == "part" and len(node["parents"]) == 1 and node["parents"][0] in hardware.values():
            label = slots.get((node["parents"][0], node["number"]))
            if label and label not in devices:
                devices[label] = devno
            else:
                extras.append(node["partuuid"])
    by_device = {key: label for label, key in devices.items()}
    partitions = {label: node_signature(nodes[key]) for label, key in devices.items()}
    pvs = {by_device[row["devno"]]: row["uuid"] for row in observed["pvs"] if row["devno"] in by_device}
    groups = [row for row in observed["vgs"] if row["name"] == plan["group"]]
    group = None
    lv = None
    if len(groups) == 1:
        group = {key: groups[0][key] for key in ("uuid", "pv_count", "missing", "pe_bytes")}
        group["members"] = sorted([by_device.get(row["devno"], ""), row["uuid"], row["vg_uuid"]]
                                  for row in observed["pvs"] if row["vg"] == plan["group"])
        work = [row for row in observed["lvs"] if row["name"] == "work" and row["vg"] == plan["group"]]
        if len(work) == 1 and work[0]["devno"] in nodes:
            row = work[0]
            node = nodes[row["devno"]]
            lv = {**node_signature(node), "uuid": row["uuid"], "vg_uuid": row["vg_uuid"],
                  "segments": sorted(row["segments"]), "members": sorted(by_device.get(parent, "") for parent in node["parents"])}
            devices["lv"] = row["devno"]
    return ({"partitions": partitions, "pvs": pvs, "vg": group, "lv": lv, "extras": sorted(extras),
             "tables": {role: nodes[key]["table"] for role, key in hardware.items()}}, devices)


def node_signature(node):
    return {"partuuid": node.get("partuuid", ""), "bytes": node["bytes"], "type": node.get("parttype", ""),
            "start": node.get("start_bytes"), "signatures": sorted([s["type"], s["uuid"]] for s in node.get("signatures", []))}


def criterion_view(graph, action):
    parts = graph["partitions"]
    labels = {"filesystems": ("keep", "exchange", "data"), "persist": ("keep",), "swap": ("keep", "swap"),
              "pv": ("pv1", "pv2"), "vg": ("pv1", "pv2"), "lv": ("pv1", "pv2"), "grow": ("pv1", "pv2")}
    if action == "gpt":
        return ({name: {key: value for key, value in part.items() if key != "signatures"}
                 for name, part in parts.items()}, graph["tables"], graph["extras"])
    subset = {name: parts.get(name) for name in labels[action]}
    if action in {"pv", "vg", "lv", "grow"}:
        subset["pvs"] = graph["pvs"]
    if action in {"vg", "lv", "grow"}:
        subset["vg"] = graph["vg"]
    if action in {"lv", "grow"}:
        subset["lv"] = graph["lv"]
    return subset


def stable_storage(observed, hardware, criteria):
    states = {}
    for row in criteria:
        if row["probe"] == "storage":
            plan = row["parameters"]
            graph, _ = storage_graph(observed, hardware, plan)
            states[row["id"]] = digest(criterion_view(graph, plan["kind"]))
    return states


def mount_matches(mounts, device, point, filesystem, options=("nodev", "nosuid")):
    matches = [row for row in mounts if row["target"] == point]
    return (len(matches) == 1 and matches[0]["devno"] == device and matches[0]["type"] == filesystem
            and matches[0]["root"] == "/" and set(options) <= set(matches[0]["options"]))


def fstab_rows():
    return json.loads(output("findmnt", "--fstab", "--json", "--list",
                             "--output", "SOURCE,TARGET,FSTYPE,OPTIONS"))["filesystems"]


def local_fstab(point, source):
    rows = fstab_rows()
    selected = [row for row in rows if row["target"] == point]
    if len(selected) != 1:
        return False
    return fstab_mount_matches(selected[0], f"UUID={source}", "ext4")


def witness_digest(point, device):
    try:
        mode = Path(point).stat()
        actual = f"{os.major(mode.st_dev)}:{os.minor(mode.st_dev)}"
        if actual == device:
            return hashlib.sha256(read_payload(point, "witness.txt")).hexdigest()
    except (OSError, ValueError):
        pass
    return None


def data_intact(point, device, expected):
    return expected is not None and witness_digest(point, device) == expected


def bounded_fstab():
    return read_payload(Path("/etc"), "fstab").decode("utf-8")


def ext4_capacity(node, devno):
    observed = Path(node["path"]).stat()
    if devno != f"{os.major(observed.st_rdev)}:{os.minor(observed.st_rdev)}":
        raise InfraError("Le périphérique a changé durant la mesure ext4")
    text = output("dumpe2fs", "-h", node["path"])
    count = re.findall(r"(?m)^Block count:\s+([1-9]\d*)\s*$", text)
    size = re.findall(r"(?m)^Block size:\s+([1-9]\d*)\s*$", text)
    if len(count) != 1 or len(size) != 1:
        raise InfraError("Capacité du superbloc ext4 indisponible")
    blocks, block_size = int(count[0]), int(size[0])
    return blocks * block_size, block_size


def initial_witness(observed, device, paths):
    choices = [item["target"] for item in observed["mounts"] if item["devno"] == device and item["target"] in paths
               and item["root"] == "/" and item["type"] == "ext4"]
    require(len(choices) == 1, "Point de montage initial du témoin ext4 non attesté")
    value = witness_digest(choices[0], device)
    require(value is not None, "Témoin original absent du véritable support")
    return value


def initial_lv(observed, devices, graph, p):
    devno = devices["lv"]
    lv = graph["lv"]
    require(lv["bytes"] == 512 * MIB and filesystem_id(observed["nodes"], devno, "ext4"),
            "Le LV initial ext4 de 512 Mio est requis")
    capacity, _ = ext4_capacity(observed["nodes"][devno], devno)
    return {"uuid": lv["uuid"], "filesystem": lv["signatures"], "vg_uuid": lv["vg_uuid"],
            "bytes": lv["bytes"], "fs_bytes": capacity,
            "sha256": initial_witness(observed, devno, {p["mounts"]["lv"]})}


def capture_initial(state):
    plan = next(item["parameters"] for item in state.rubric["criteria"] if item["probe"] == "storage")
    observed, disks = state.storage()
    graph, devices = storage_graph(observed, disks, plan)
    expected = state.spec["baseline"]["storage"]
    require(set(graph["partitions"]) == set(expected["partitions"]) and not graph["extras"],
            "Partitions présentes à la baseline différentes du scénario")
    require(sorted(graph["pvs"]) == sorted(expected["pvs"]), "PV de départ différents du scénario")
    require(bool(graph["lv"]) is expected["initial_lv"] and bool(graph["vg"]) is expected["initial_lv"],
            "VG ou LV déjà présent ou manquant dans la baseline")
    for label, devno in devices.items():
        if label == "lv":
            continue
        role, index, size = plan["parts"][label]
        require(partition(observed["nodes"], disks[role], index, size, label) == devno,
                "Partition de départ hors géométrie autorisée")
    keep = devices["keep"]
    require(filesystem_id(observed["nodes"], keep, "ext4") is not None, "A1 doit contenir l’ext4 d’origine")
    witness = initial_witness(observed, keep, {plan["mounts"]["keep"], "/mnt/ex200-initial-keep"})
    growth = initial_lv(observed, devices, graph, plan) if expected["initial_lv"] else None
    if growth is not None:
        require(graph["vg"]["members"] == [["pv1", graph["pvs"]["pv1"], graph["vg"]["uuid"]]],
                "Le VG de départ doit contenir uniquement B1")
    return {"graph": graph, "witness": witness, "growth": growth, "fstab": bounded_fstab()}


def volume_through(p, observed, pv, vg):
    devices = [row for row in observed["lvs"] if row["name"] == "work" and row["vg"] == p["group"]]
    if len(devices) != 1 or devices[0]["devno"] is None or vg is None:
        return None
    row = devices[0]
    observed_node = observed["nodes"][row["devno"]]
    if row["segments"] != {"linear"} or row["vg_uuid"] != vg["uuid"] or not set(observed_node["parents"]) <= pv:
        return None
    if not observed_node["parents"] or observed_node["bytes"] != p["lv_mib"] * MIB:
        return None
    return row["devno"]


def storage(state, p):
    observed, hardware = state.storage()
    action = p["kind"]
    nodes = observed["nodes"]
    before = state.baseline["storage"] if state.baseline else None
    graph, devices = storage_graph(observed, hardware, p)
    if state.previous_boot:
        key = p["criterion"]
        if not state.storage_prior or key not in state.storage_prior:
            return result("NOT_TESTED", "Identifiants stables de la remise indisponibles")
        if state.storage_prior[key] != state.storage_state[key]:
            return result("FAIL", "Identité, taille ou topologie du critère divergente après reboot")
    if before and not preserve_initial(before["graph"], graph, action):
        return result("FAIL", "Identité initiale modifiée hors des évolutions autorisées")
    ports = {label: partition(nodes, hardware[role], n, size, label)
             for label, (role, n, size) in p["parts"].items()}
    targets = {device for device in ports.values() if device}
    try:
        identifiers_unique(nodes, targets | ({devices["lv"]} if "lv" in devices else set()))
    except ValueError:
        return result("FAIL", "Identifiant de partition ou de système de fichiers dupliqué")
    def mount_ok(label, filesystem):
        device = ports[label]
        return device is not None and filesystem_id(nodes, device, filesystem) is not None and mount_matches(
            observed["mounts"], device, p["mounts"][label], filesystem, ("rw", "nodev", "nosuid"))
    if action == "gpt":
        return (all(nodes[key]["table"] == "gpt" for key in hardware.values()) and all(ports.values())
                and len(targets) == len(ports) and not graph["extras"])
    if action == "filesystems":
        return all(mount_ok(label, kind) for label, kind in (("exchange", "vfat"), ("keep", "ext4"), ("data", "xfs")))
    if action == "persist":
        return (mount_ok("keep", "ext4") and fstab_preserved(before, p, nodes, ports) and
                local_fstab(p["mounts"]["keep"], filesystem_id(nodes, ports["keep"], "ext4")))
    if action == "swap":
        dev = ports["swap"]
        if not before:
            return result("NOT_TESTED", "Baseline externe du témoin A1 absente")
        swap_id = filesystem_id(nodes, dev, "swap") if dev else None
        return (swap_id is not None and dev in observed["swaps"] and fstab_preserved(before, p, nodes, ports)
                and persistent_swap(swap_id, nodes[dev]["path"]) and mount_ok("keep", "ext4")
                and data_intact(p["mounts"]["keep"], ports["keep"], before["witness"]))
    pv = {ports[label] for label in ("pv1", "pv2")}
    found = [entry for entry in observed["pvs"] if entry["devno"] in pv]
    if None in pv or len(found) != 2 or len({row["uuid"] for row in found if row["uuid"]}) != 2:
        return False
    if action == "pv":
        return all(has_signature(nodes[key], "LVM2_member") for key in pv)
    group = [row for row in observed["vgs"] if row["name"] == p["group"]]
    vg = group[0] if len(group) == 1 else None
    members = [r for r in observed["pvs"] if r["vg"] == p["group"]]
    actual = {row["devno"] for row in members}
    complete_group = "D05.03" in state.spec["objective_ids"]
    expected = actual == pv if complete_group else ports["pv1"] in actual <= pv
    valid_group = (vg is not None and vg["pv_count"] == len(actual) and vg["missing"] == 0 and expected
                   and all(row["vg_uuid"] == vg["uuid"] for row in members))
    if action == "vg":
        return valid_group
    device = volume_through(p, observed, pv, vg) if valid_group else None
    if action == "lv":
        return device is not None
    if not device or not filesystem_id(nodes, device, "ext4") or not mount_matches(
            observed["mounts"], device, p["mounts"]["lv"], "ext4"):
        return False
    growth = before["growth"] if before else None
    if growth is None:
        if state.previous_boot:
            growth = state.growth_witnesses.get(p["criterion"])
        else:
            row = state.receipts.get(p["criterion"], {}).get("exam01", {})
            checkpoint = row.get("details", {}).get("growth_checkpoint") if row.get("status") == "PASS" else None
            if (type(checkpoint) is dict and checkpoint.get("binding") == state.binding
                    and checkpoint.get("boot") == state.boot and checkpoint.get("criterion") == p["criterion"]
                    and checkpoint.get("operation") == "grow"
                    and inside(checkpoint.get("observed_at"), state.session["window"])
                    and checkpoint["observed_at"] <= row["observed_at"]):
                growth = checkpoint.get("growth")
        if not valid_growth(growth):
            return result("NOT_TESTED", "Mesure indépendante du LV avant extension absente")
        state.growth_witnesses[p["criterion"]] = growth
    capacity, block = ext4_capacity(nodes[device], device)
    return growth_matches(growth, graph["lv"], capacity, block,
                          witness_digest(p["mounts"]["lv"], device))


def valid_growth(value):
    return (type(value) is dict and set(value) == {"uuid", "filesystem", "vg_uuid", "bytes", "fs_bytes", "sha256"}
            and all(type(value[key]) is str and value[key] for key in ("uuid", "vg_uuid", "sha256"))
            and re.fullmatch(r"[a-f0-9]{64}", value["sha256"])
            and value["bytes"] == 512 * MIB and type(value["fs_bytes"]) is int and 0 < value["fs_bytes"] <= value["bytes"]
            and type(value["filesystem"]) is list and len(value["filesystem"]) == 1
            and type(value["filesystem"][0]) is list and len(value["filesystem"][0]) == 2
            and value["filesystem"][0][0] == "ext4" and bool(value["filesystem"][0][1]))


def growth_matches(before, lv, capacity, block, witness):
    return (valid_growth(before) and lv["uuid"] == before["uuid"] and lv["vg_uuid"] == before["vg_uuid"]
            and lv["signatures"] == before["filesystem"] and before["fs_bytes"] < capacity
            and 0 <= lv["bytes"] - capacity < block and before["sha256"] == witness)


def preserve_initial(before, after, action):
    old = criterion_view(before, action)
    new = criterion_view(after, action)
    if action == "gpt":
        return all(new[0].get(label) == entry for label, entry in old[0].items())
    for label, part in before["partitions"].items():
        if label in new and (new[label] is None or any(part[key] != new[label][key]
                                                     for key in ("partuuid", "bytes", "type", "start"))
                             or part["signatures"] and part["signatures"] != new[label]["signatures"]):
            return False
    if "pvs" in new and any(new["pvs"].get(label) != ident for label, ident in before["pvs"].items()):
        return False
    if "vg" in new and before["vg"] and (not new["vg"] or new["vg"]["uuid"] != before["vg"]["uuid"]
                                          or not all(row in new["vg"]["members"] for row in before["vg"]["members"])):
        return False
    if "lv" in new and before["lv"] and (not new["lv"] or any(
        before["lv"][key] != new["lv"][key] for key in ("uuid", "vg_uuid", "segments", "signatures")
    )):
        return False
    return True


def fstab_preserved(before, p, nodes, ports):
    if not before:
        return True
    swap_id = filesystem_id(nodes, ports["swap"], "swap") if ports["swap"] else None
    return preserved_fstab(before["fstab"], bounded_fstab(), set(p["mounts"].values()),
                           f"UUID={swap_id}" if swap_id else None, baseline_has_lab=True)


def persistent_swap(swap_id, path):
    sources = {f"UUID={swap_id}", f"/dev/disk/by-uuid/{swap_id}"}
    found = [row for row in fstab_rows() if row["fstype"] == "swap" and row["source"] in sources]
    if found:
        return len(found) == 1 and "noauto" not in found[0]["options"].split(",")
    unit = output("systemd-escape", "--path", "--suffix=swap", path).strip()
    return command("systemctl", "is-enabled", unit).stdout.strip() == "enabled"


def has_signature(node, filesystem):
    return any(s["type"] == filesystem and s["uuid"] for s in node["signatures"])


def live_mounts():
    return json.loads(output("findmnt", "--json", "--list", "--output", "TARGET,SOURCE,FSTYPE,OPTIONS"))["filesystems"]


def mount_map_matches(masters, mapping, root, source, required, timeout):
    def fields(text):
        return [line.split("#", 1)[0].split() for line in text.splitlines() if line.split("#", 1)[0].strip()]
    master, entries = fields(masters), fields(mapping)
    if len(master) != 1 or len(master[0]) != 3 or master[0][0] != root or master[0][2] != f"--timeout={timeout}":
        return False
    if len(entries) != 1 or len(entries[0]) != 3 or entries[0][0] != "share" or entries[0][2] != source:
        return False
    options = set(entries[0][1].removeprefix("-").split(","))
    allowed = required | {"fstype=nfs", "fstype=nfs4", "proto=tcp", "rw", "ro"}
    return required <= options <= allowed and len(options & {"fstype=nfs", "fstype=nfs4"}) == 1


def private_map(path):
    info = path.lstat()
    require(info.st_uid == info.st_gid == 0 and not info.st_mode & 0o022, "Carte autofs non maîtrisée")
    return read_payload(path.parent, path.name).decode()


def approved_indirect(root, source, required, timeout):
    try:
        original = private_map(Path("/etc/auto.master"))
        switch = read_payload(Path("/etc"), "nsswitch.conf").decode()
        lookups = [record.strip() for record in re.findall(r"(?m)^automount:[ \t]*([^#\n]+)", switch)]
        if lookups not in ([], ["files"]):
            return False
        location = Path("/etc/auto.master.d")
        if location.is_symlink() or location.stat().st_uid != 0 or location.stat().st_mode & 0o022:
            return False
        active = [row.split("#", 1)[0].strip() for row in original.splitlines() if row.split("#", 1)[0].strip()]
        if "+dir:/etc/auto.master.d" in active:
            for master in location.glob("*.autofs"):
                active.extend(row.split("#", 1)[0].strip() for row in private_map(master).splitlines()
                              if row.split("#", 1)[0].strip())
        entries = [row for row in active if row not in {"+dir:/etc/auto.master.d", "+auto.master"}]
        if len(entries) != 1:
            return False
        fields = entries[0].split()
        if len(fields) != 3 or fields[0] != root or not re.fullmatch(r"/etc/auto\.[a-zA-Z0-9_-]+", fields[1]):
            return False
        path = Path(fields[1])
        if not mount_map_matches(entries[0], private_map(path), root, source, required, timeout):
            return False
        report = output("automount", "-m")
    except (OSError, ValueError):
        return False
    blocks = re.split(r"(?m)^\s*Mount point:\s*", report)[1:]
    matching = [block for block in blocks if block.splitlines() and block.splitlines()[0].strip() == root]
    return len(matching) == 1 and re.findall(r"(?m)^\s*map:\s*(\S+)", matching[0]) == [str(path)]


def auto_cycle(read, mounted, idle, wait):
    if not idle() and not wait(idle):
        return "Le montage de départ reste occupé ou n’expire pas"
    if not read() or not mounted():
        return "Déclenchement initial ou lecture NFS divergents"
    if not wait(idle):
        return "Expiration autofs absente"
    if not read() or not mounted():
        return "Le nouveau déclenchement ou le témoin diverge"
    return None


def nfs(state, p):
    implementation = runpy.run_path(str(COURSE / "projects/P20-nfs-autofs/scripts/mounts.py"))
    matches, unmounted = implementation["matches"], implementation["unmounted"]
    source = state.ip("infra01", 4) + ":/srv/ex200-nfs/" + state.spec["exam"].lower()
    target = p["path"]
    required = {"vers=4.2", "hard", "nodev", "nosuid"}

    def mounted():
        return matches(live_mounts(), target, source, required=required)

    def read():
        active = actor("/usr/bin/cat", "--", target + "/witness.txt")
        if active.returncode in {124, 137}:
            raise InfraError("Lecture NFS bloquée")
        return active.returncode == 0 and active.stdout == p["marker"] + "\n"

    if p["kind"] != "autofs":
        return mounted() and matches(fstab_rows(), target, source, persistent=True, required=required) and read()
    root = str(Path(target).parent)
    timeout = p["timeout"]
    if (command("systemctl", "is-enabled", "autofs.service").stdout.strip() != "enabled"
            or command("systemctl", "is-active", "autofs.service").stdout.strip() != "active"
            or not any(row["target"] == root and row["fstype"] == "autofs" for row in live_mounts())
            or not approved_indirect(root, source, required, timeout)):
        return result("FAIL", "Service, carte indirecte ou source autofs approuvée absente")

    def wait(predicate):
        deadline = time.monotonic() + 2 * timeout + 10
        while time.monotonic() < deadline:
            if predicate():
                return True
            time.sleep(2)
        return predicate()

    problem = auto_cycle(read, mounted, lambda: unmounted(live_mounts(), target), wait)
    return result("FAIL" if problem else "PASS", problem or "État inactif, deux lectures et expiration observés")


def storage_checkpoint(state, key):
    rows = [item for item in state.rubric["criteria"] if item["id"] == key and item["probe"] == "storage"]
    require(len(rows) == 1, "Opération bloc non prévue par ce barème")
    p = rows[0]["parameters"]
    observed, disks = state.storage()
    graph, devices = storage_graph(observed, disks, p)
    if graph["extras"]:
        raise InfraError("Partition étrangère aux opérations du scénario")
    identifiers_unique(observed["nodes"], set(disks.values()) | set(devices.values()))
    for label, devno in devices.items():
        if label == "lv":
            continue
        role, index, size = p["parts"][label]
        require(partition(observed["nodes"], disks[role], index, size, label) == devno,
                "Partition hors plan, confirmer l’état sans écrire")
    require(not graph["vg"] or all(member[0] in {"pv1", "pv2"} for member in graph["vg"]["members"]),
            "VG partagé avec un support hors du périmètre")
    scopes = {"gpt": {"storage_a", "storage_b"}, "filesystems": {"storage_a"},
              "persist": {"storage_a"}, "swap": {"storage_a"}, "pv": {"storage_b"},
              "vg": {"storage_b"}, "lv": {"storage_b"}, "grow": {"storage_b"}}
    disks = {role: state.inventory["disks"][role]["by_id"] for role in sorted(scopes[p["kind"]])}
    growth = initial_lv(observed, devices, graph, p) if p["kind"] == "grow" and "lv" in devices else None
    return {"binding": state.binding, "boot": state.boot, "observed_at": int(time.time()),
            "operation": p["kind"], "criterion": key, "disks": disks, "state": graph, "growth": growth}
