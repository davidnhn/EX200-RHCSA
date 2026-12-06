#!/usr/bin/env python3
"""Read-only models and replayed records. No block device is used."""
import copy
import errno
import hashlib
import os
from pathlib import Path
import runpy
import socket
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "infrastructure/scripts/lib"))

from storage_model import BYTES, validate
from storage_outcomes import GPT_BASIC, GPT_LINUX, MIB, fstab_mount_matches, p17, witness

LAB = "ex200-fixture-lab"
DMI = "08000000-0000-4000-8000-000000000001"
SNAP = ["08000000-0000-4000-8000-000000000002", "08000000-0000-4000-8000-000000000003"]
PART = "08000000-0000-4000-8000-000000000004"


def node(kind="disk", parents=(), size=BYTES, signatures=(), **kw):
    return {"type": kind, "parents": list(parents), "holders": [], "bytes": size, "signatures": list(signatures),
            "table": "", "path": "/dev/test-only", **kw}


def obj(ref, kind="disk", size=BYTES, signatures=(), mount=None, swap=False, **kw):
    return {"ref": ref, "kind": kind, "bytes": size, "signatures": list(signatures),
            "mount": mount, "swap": swap, **kw}


def disk(role, idx, devno):
    return {"media_uuid": SNAP[idx - 1], "controller": "SATA", "port": idx, "bytes": BYTES, "devno": devno,
            "serial": f"EX200-{role}", "id_path": f"pci-fixture-ata-{idx+1}", "by_id": f"/dev/disk/by-id/test-{role}"}


def blank():
    disks = {"storage_a": disk("a", 1, "8:16"), "storage_b": disk("b", 2, "8:32")}
    stage = {"name": "blank test fixture", "objects": [obj(ref, table="") for ref in disks], "pvs": [], "vgs": []}
    inv = {"schema": 1, "lab_id": LAB, "role": "server01", "dmi_uuid": DMI, "disks": disks, "stage": stage,
           "snapshot": {"name": "fixture snapshot", "media_uuids": SNAP.copy(), "restore_tested": True}}
    observed = {"nodes": {"8:0": node(), "8:1": node("part", ("8:0",))},
                "by_id": {}, "system": ["8:1"], "pvs": [], "lvs": [], "vgs": [], "mounts": [], "swaps": set()}
    for value in disks.values():
        observed["nodes"][value["devno"]] = node(serial=value["serial"], id_path=value["id_path"])
        observed["by_id"][value["by_id"]] = value["devno"]
    return inv, observed


def rejected(inventory, observed, idle=None):
    try:
        validate(inventory, observed, LAB, DMI, idle)
    except (ValueError, KeyError, TypeError):
        return
    raise AssertionError("A prohibited storage identity or state was accepted")


def identity():
    inv, obs = blank()
    assert set(validate(inv, obs, LAB, DMI, "storage_a")) == {"storage_a", "storage_b"}
    for devno in ("8:0", "8:1", "8:32"):
        altered = copy.deepcopy(inv)
        actual = copy.deepcopy(obs)
        target = altered["disks"]["storage_a"]
        target["devno"] = devno
        actual["by_id"][target["by_id"]] = devno
        rejected(altered, actual)
    for key, value in (("role", "server02"), ("dmi_uuid", PART), ("lab_id", "ex200-foreign")):
        rejected({**inv, key: value}, obs)
    for key, value in (("bytes", 200), ("port", 3), ("serial", "vm-foreign"), ("id_path", "pci-other-ata-3"),
                       ("media_uuid", PART), ("devno", "9:9"), ("by_id", "/dev/sdb")):
        altered = copy.deepcopy(inv)
        altered["disks"]["storage_a"][key] = value
        rejected(altered, obs)
    for field in ("snapshot", "disks", "stage"):
        altered = dict(inv)
        del altered[field]
        rejected(altered, obs)
    extra = copy.deepcopy(obs)
    extra["nodes"]["8:16"]["signatures"] = [{"type": "xfs", "uuid": PART}]
    rejected(inv, extra)
    extra["nodes"]["8:16"]["signatures"] = [{"type": "crypto_LUKS", "uuid": PART}]
    rejected(inv, extra)
    extra = copy.deepcopy(obs)
    extra["nodes"]["8:17"] = node("part", ("8:16",))
    rejected(inv, extra)
    extra = copy.deepcopy(inv)
    extra["snapshot"]["restore_tested"] = False
    rejected(extra, obs)


def partitioned(kind="ext4"):
    inv, obs = blank()
    signature = [{"type": "gpt", "uuid": ""}, {"type": "PMBR", "uuid": ""}]
    obs["nodes"]["8:16"].update(table="gpt", signatures=signature)
    inv["stage"]["objects"][0].update(table="gpt", signatures=signature)
    sig = [{"type": kind, "uuid": PART}]
    obs["nodes"]["8:17"] = node("part", ("8:16",), 512 * MIB, sig, number=1, partuuid=PART, parttype=GPT_LINUX,
                                start_bytes=MIB)
    inv["stage"]["objects"].append(obj("ex200-data", "part", 512 * MIB, sig, disk="storage_a", number=1, partuuid=PART))
    return inv, obs


def mounts_and_swap():
    inv, obs = partitioned()
    assert validate(inv, obs, LAB, DMI, "ex200-data")["ex200-data"]["bytes"] == 512 * MIB
    changed = copy.deepcopy(obs)
    changed["nodes"]["8:17"]["partuuid"] = DMI
    rejected(inv, changed)
    mount = {"devno": "8:17", "target": "/mnt/ex200-proof", "type": "ext4", "options": ["rw", "nodev"], "root": "/"}
    obs["mounts"] = [mount]
    rejected(inv, obs)
    inv["stage"]["objects"][-1]["mount"] = {"target": "/mnt/ex200-proof", "type": "ext4", "options": ["nodev"]}
    assert validate(inv, obs, LAB, DMI)["ex200-data"]["mounts"]
    rejected(inv, obs, "ex200-data")
    rejected(inv, {**obs, "mounts": [mount, {**mount, "devno": "8:1"}]})
    rejected(inv, {**obs, "mounts": [{**mount, "root": "/foreign"}]})
    inv, obs = partitioned("swap")
    obs["swaps"] = {"8:17"}
    rejected(inv, obs)
    inv["stage"]["objects"][-1]["swap"] = True
    assert validate(inv, obs, LAB, DMI)["ex200-data"]["swap"]
    rejected(inv, obs, "ex200-data")


def lvm():
    inv, obs = blank()
    vg = "ex200-lab"
    pvs = []
    inv["stage"]["vgs"] = [{"name": vg, "uuid": "fixture-vg", "pe_bytes": 4 * MIB}]
    obs["vgs"] = [{**inv["stage"]["vgs"][0], "pv_count": 2, "lv_count": 1, "missing": 0}]
    lvs = [{"devno": "253:5", "uuid": "fixture-lv", "name": "data", "vg": vg, "vg_uuid": "fixture-vg", "segments": {"linear"}}]
    obs["lvs"] = lvs
    obs["nodes"]["253:5"] = node("lvm", ("8:16", "8:32"), MIB)
    for devno, ref, item in zip(("8:16", "8:32"), ("storage_a", "storage_b"), inv["stage"]["objects"]):
        signature = [{"type": "LVM2_member", "uuid": f"fixture-uuid-{ref}"}]
        item["signatures"] = signature
        obs["nodes"][devno]["signatures"] = signature
        obs["nodes"][devno]["holders"] = ["253:5"]
        approved = {"ref": ref, "uuid": f"fixture-uuid-{ref}", "vg": vg}
        inv["stage"]["pvs"].append(approved)
        pvs.append({**approved, "devno": devno, "vg_uuid": "fixture-vg"})
    obs["pvs"] = pvs
    inv["stage"]["objects"].append(obj("ex200-data", "lvm", MIB, vg=vg, name="data", lv_uuid="fixture-lv"))
    assert validate(inv, obs, LAB, DMI)["ex200-data"]["type"] == "lvm"
    rejected(inv, obs, "storage_a")
    for raw, mutator in (("pvs", lambda rows: rows[0].update(vg="foreign")),
                         ("pvs", lambda rows: rows.append({**rows[0], "devno": "8:1"})),
                         ("vgs", lambda rows: rows[0].update(pv_count=3)),
                         ("vgs", lambda rows: rows[0].update(missing=1)),
                         ("lvs", lambda rows: rows[0].update(segments={"thin"})),
                         ("lvs", lambda rows: rows[0].update(uuid="other-lv")),
                         ("lvs", lambda rows: rows[0].update(devno=None))):
        altered = copy.deepcopy(obs)
        mutator(altered[raw])
        rejected(inv, altered)
    altered = copy.deepcopy(obs)
    altered["nodes"]["253:5"]["parents"] = ["8:16", "8:1"]
    rejected(inv, altered)


def filesystem():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "witness.txt"
        path.write_bytes(b"fixture")
        device = path.stat().st_dev
        record = {"devno": f"{os.major(device)}:{os.minor(device)}"}
        expected = hashlib.sha256(b"fixture").hexdigest()
        witness(record, folder, expected)
        path.write_bytes(b"altered")
        try:
            witness(record, folder, expected)
        except ValueError:
            pass
        else:
            raise AssertionError("Changed witness accepted")
        path.unlink()
        path.symlink_to("/dev/null")
        try:
            witness(record, folder, expected)
        except OSError:
            pass
        else:
            raise AssertionError("Redirected witness accepted")


def filesystem_layout():
    inv, obs = blank()
    state = {"storage_a": {**obs["nodes"]["8:16"], "table": "gpt", "devno": "8:16"}, "storage_b": obs["nodes"]["8:32"],
             "vgs": [], "pvs": [], "objects": inv["stage"]["objects"]}
    sizes = 256, 512, 768
    expected = zip(("ex200-fat", "ex200-docs", "ex200-data"), sizes, ("vfat", "ext4", "xfs"))
    start = MIB
    for i, (ref, size, kind) in enumerate(expected, 1):
        state[ref] = node("part", ("8:16",), size * MIB, ({"type": kind, "uuid": f"fixture-{i}"},), number=i,
                          parttype=GPT_BASIC if i == 1 else GPT_LINUX, start_bytes=start, mounts=[])
        start += size * MIB
    for check in ("geometry", "formats", "mounts"):
        p17(state, sizes, check, "unmounted")
    state["ex200-data"]["start_bytes"] += 512
    try:
        p17(state, sizes, "geometry", "unmounted")
    except ValueError:
        pass
    else:
        raise AssertionError("Non-aligned partition accepted")


def fstab():
    row = {"source": "UUID=fixture", "fstype": "ext4", "options": "rw,nodev,nosuid"}
    assert fstab_mount_matches(row, "UUID=fixture", "ext4")
    assert not fstab_mount_matches(row, "LABEL=other", "ext4")
    assert not fstab_mount_matches({**row, "fstype": "xfs"}, "UUID=fixture", "ext4")
    for extra in ("noauto", "ro", "x-systemd.automount"):
        assert not fstab_mount_matches({**row, "options": row["options"] + "," + extra}, "UUID=fixture", "ext4")


def nfs():
    match = runpy.run_path(str(ROOT / "projects/P20-nfs-autofs/scripts/mounts.py"))["matches"]
    root = "/mnt/ex200-p20-direct"
    src = "10.200.10.10:/srv/ex200-nfs/guided/direct"
    node = {"source": src, "target": root, "fstype": "nfs4", "options": "vers=4.2,proto=tcp,hard,rw,nodev,nosuid"}
    stub = {**node, "source": "trigger", "fstype": "autofs", "options": "rw"}
    assert match([node, stub], root, src)
    assert not match([node], root, src, persistent=True)
    assert match([{**node, "options": node["options"] + ",_netdev"}], root, src, persistent=True)
    for entries in ([stub], [node, node], [{**node, "source": "10.200.10.11:/other"}],
                    [{**node, "options": node["options"].replace("hard", "soft")}],
                    [{**node, "options": node["options"].replace("4.2", "3")}]):
        assert not match(entries, root, src)


def tcp():
    scripts = ROOT / "projects/P12-systemd-services/scripts"
    classify = runpy.run_path(str(scripts / "tcp-check.py"))["classify"]
    shell = 'source "$1"; p12_connection_refused "$2" 127.0.0.1 "$3"'
    with socket.socket() as server:
        # Le socket est réservé sans listen(). La connexion doit être refusée.
        server.bind(("127.0.0.1", 0))
        probe = ["bash", "-c", shell, "bash", str(scripts / "observations.sh"), str(scripts / "tcp-check.py"),
                 str(server.getsockname()[1])]
        refused = subprocess.run(probe, capture_output=True, text=True, timeout=7)
        assert refused.returncode == 0 and refused.stdout.strip() == "TCP refused"
        server.listen(1)
        connected = subprocess.run(probe, capture_output=True, text=True, timeout=7)
        assert connected.returncode == 1 and connected.stdout.strip() == "TCP connected"

    def failure(error):
        def connect(_address, timeout):
            assert timeout == 4
            raise error
        return connect

    for error, expected in ((ConnectionRefusedError(), "refused"), (TimeoutError(), "timeout"),
                            (OSError(errno.ENETUNREACH, "no route"), "unreachable"),
                            (PermissionError(errno.EACCES, "denied"), "denied")):
        assert classify(failure(error), "127.0.0.1", 1) == expected


CASES = {"identity": identity, "mounts": mounts_and_swap, "lvm": lvm, "witness": filesystem, "nfs": nfs,
         "tcp": tcp, "layout": filesystem_layout, "fstab": fstab}
if __name__ == "__main__":
    CASES[sys.argv[1]]()
