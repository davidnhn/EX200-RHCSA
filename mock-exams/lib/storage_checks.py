"""Critères indépendants pour deux VDI déjà qualifiés sur exam01."""
import hashlib
import json
import os
from pathlib import Path

from checks import InfraError, actor, output, read_payload
from storage_model import identifiers_unique
from storage_outcomes import GPT_BASIC, GPT_LINUX, GPT_LVM, GPT_SWAP, MIB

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


def stable_storage(observed, hardware):
    nodes = observed["nodes"]
    partitions = {}
    for role, parent in hardware.items():
        partitions[role] = sorted(
            (node["number"], node["partuuid"], node["bytes"],
             sorted([record["type"], record["uuid"]] for record in node["signatures"]))
            for node in nodes.values() if node["type"] == "part" and node["parents"] == [parent])
    return digest_storage(partitions)


def digest_storage(partitions):
    return hashlib.sha256(json.dumps(partitions, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def mount_matches(mounts, device, point, filesystem, options=("nodev", "nosuid")):
    matches = [row for row in mounts if row["target"] == point]
    return (len(matches) == 1 and matches[0]["devno"] == device and matches[0]["type"] == filesystem
            and matches[0]["root"] == "/" and set(options) <= set(matches[0]["options"]))


def local_fstab(point, source):
    rows = json.loads(output("findmnt", "--fstab", "--json", "--list",
                             "--output", "SOURCE,TARGET,FSTYPE,OPTIONS"))["filesystems"]
    selected = [row for row in rows if row["target"] == point]
    if len(selected) != 1:
        return False
    row = selected[0]
    flags = set(row["options"].split(","))
    return row["source"] == f"UUID={source}" and row["fstype"] == "ext4" and {"nodev", "nosuid"} <= flags and "noauto" not in flags


def data_intact(point, device, digest):
    try:
        mode = Path(point).stat()
        actual = f"{os.major(mode.st_dev)}:{os.minor(mode.st_dev)}"
        return actual == device and hashlib.sha256(read_payload(point, "witness.txt")).hexdigest() == digest
    except (OSError, ValueError):
        return False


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
    ports = {label: partition(nodes, hardware[role], n, size, label)
             for label, (role, n, size) in p["parts"].items()}
    targets = {device for device in ports.values() if device}
    identifiers_unique(nodes, targets)
    def mount_ok(label, filesystem):
        device = ports[label]
        return device is not None and filesystem_id(nodes, device, filesystem) is not None and mount_matches(
            observed["mounts"], device, p["mounts"][label], filesystem, ("rw", "nodev", "nosuid"))
    if action == "gpt":
        return (all(nodes[key]["table"] == "gpt" for key in hardware.values()) and all(ports.values())
                and len(targets) == len(ports))
    if action == "filesystems":
        return all(mount_ok(label, kind) for label, kind in (("exchange", "vfat"), ("keep", "ext4"), ("data", "xfs")))
    if action == "persist":
        return (mount_ok("keep", "ext4") and
                local_fstab(p["mounts"]["keep"], filesystem_id(nodes, ports["keep"], "ext4")))
    if action == "swap":
        dev = ports["swap"]
        expected = hashlib.sha256(state.spec["witness"].encode()).hexdigest()
        return (dev is not None and bool(filesystem_id(nodes, dev, "swap")) and dev in observed["swaps"] and
                mount_ok("keep", "ext4") and data_intact(p["mounts"]["keep"], ports["keep"], expected))
    pv = {ports[label] for label in ("pv1", "pv2")}
    found = [entry for entry in observed["pvs"] if entry["devno"] in pv]
    if None in pv or len(found) != 2 or any(not row["uuid"] for row in found):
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
    fs = os.statvfs(p["mounts"]["lv"])
    capacity = fs.f_frsize * fs.f_blocks
    expected = hashlib.sha256(state.spec["volume_witness"].encode()).hexdigest()
    return (p["lv_mib"] * MIB * 0.9 <= capacity <= p["lv_mib"] * MIB and
            data_intact(p["mounts"]["lv"], device, expected))


def has_signature(node, filesystem):
    return any(s["type"] == filesystem and s["uuid"] for s in node["signatures"])


def nfs(state, p):
    source = state.ip("infra01", 4) + ":/srv/ex200-nfs/" + state.spec["exam"].lower()
    target, app = p["path"], p["kind"]
    def rows():
        return json.loads(output("findmnt", "--json", "--list", "--output", "TARGET,SOURCE,FSTYPE,OPTIONS"))["filesystems"]

    def is_mount(record):
        return (record["target"] == target and record["source"] == source and record["fstype"] in {"nfs", "nfs4"}
                and {"vers=4.2", "hard", "nodev", "nosuid"} <= set(record["options"].split(",")))

    if app == "autofs":
        if not any(row["target"] == str(Path(target).parent) and row["fstype"] == "autofs" for row in rows()):
            return False
        # Cette lecture autorisée déclenche l'automontage depuis le compte de l'exercice.
        active = actor("/usr/bin/cat", "--", target + "/witness.txt")
        if active.returncode in {124, 137}:
            raise InfraError("Lecture NFS bloquée, rétablir d’abord l’infrastructure")
        if active.returncode or active.stdout != p["marker"] + "\n":
            return False
    if not any(is_mount(row) for row in rows()):
        return False
    active = actor("/usr/bin/cat", "--", target + "/witness.txt")
    if active.returncode in {124, 137}:
        raise InfraError("Lecture NFS bloquée")
    return active.returncode == 0 and active.stdout == p["marker"] + "\n"
