"""Scénarios d’audit sur fixtures et commandes ordinaires de WSL/CI."""
import copy
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
from unittest.mock import patch

from lot07_cases import ROOT, context, identity, rejects, session

import checks
from engine import State
from evidence import connected_receipt, phase_session, receipts, valid_baseline
import grading
from lab_context import attempt_binding, unique_keys
import storage_checks as disk


def item(key="EX04-C01", **kwargs):
    return {"id": key, "objective": "D08.03", "method": "peer", "probe": None,
            "parameters": {}, "roles": ["server02"], "persistent": True, "depends": [], "points": 270, **kwargs}


def evidence():
    now = int(time.time())
    binding = attempt_binding(context("exam"), None)
    a = session(binding, "before", 20, now - 100, now - 10)
    b = session(binding, "after", 21, now - 5, now + 30)
    key = item()
    cdn = item("EX04-C02", scope="cdn", persistent=False, points=30)
    rubric = [key, cdn]
    row = dict(criterion=key["id"], role="server02", status="PASS", observation="fixture", observed_at=now - 15,
               observed_dmi=binding["peers"]["server02"]["dmi"], observed_boot=identity(23), details={})
    assert phase_session(a, binding, "before") == a
    rejects(lambda: phase_session(a, binding, "after"))
    rejects(lambda: phase_session({**a, "peer_boots": {"server02": identity(23)}}, binding, "before"))
    envelope = dict(schema=2, session=a, items=[row])
    assert receipts(envelope, a, rubric, now)[key["id"]]["server02"] == row
    for changed in ({"observed_at": now - 110}, {"observed_at": now + 20}, {"observed_boot": identity(42)},
                    {"observed_dmi": identity(42)}, {"role": "infra01"}, {"criterion": "missing"},
                    {"status": "NO"}, {"observation": ""}, {"details": []}):
        rejects(lambda: receipts({**envelope, "items": [{**row, **changed}]}, a, rubric, now))
    rejects(lambda: receipts({**envelope, "items": [row, row]}, a, rubric, now))
    rejects(lambda: receipts(envelope, b, rubric, now))
    rejects(lambda: unique_keys([("boot", 1), ("boot", 2)]))
    rows = grading.grade(rubric, lambda c: grading.result("NOT_TESTED" if c.get("scope") else "PASS", "fixture"))
    report = {"schema": 2, "binding": binding, "phase": "before", "session": a, "boot": a["target_boot"],
              "previous_boot": None, "rubric_sha256": grading.digest(rubric), "baseline_sha256": "b" * 64,
              "storage_state": None, "growth_witnesses": {}, "criteria": rows, "created_at": now - 15,
              "task": None, **grading.scorecard(rows)}
    assert report["score"]["pending"] == 300 and report["offline"]["total"] == 270 and report["cdn"]["total"] == 30
    assert "Atelier CDN distinct" in grading.markdown(report) and "budget_hors_ligne,budget_cdn" in grading.as_csv(report)
    for malformed in ({"score": {}}, {"created_at": now - 120}, {"boot": identity(21)}, {"criteria": rows[:-1]},
                      {"criteria": [{**rows[0], "points": 50}, rows[1]]}, {"phase": "after"}, {"growth_witnesses": []}):
        rejects(lambda: grading.verify_prior({**report, **malformed}, binding, grading.digest(rubric),
                                             b, rubric, "b" * 64, None))
    prior = grading.verify_prior(report, binding, grading.digest(rubric), b, rubric, "b" * 64, None)
    final = grading.grade(rubric, lambda c: grading.result("NOT_TESTED" if c.get("scope") else "PASS", "fixture"), prior)
    totals = grading.scorecard(final)
    assert totals["offline"]["complete"] and totals["score"]["possible"] == [270, 300]
    witness = dict(schema=2, binding=binding, criterion=cdn["id"], status="PASS", observed_at=now,
                   connected_boot=identity(90), observation="version et canal confirmés", package="test-rpm",
                   version="2.0", repository="approved-cdn")
    assert connected_receipt(witness, binding, cdn["id"], now) == witness
    rejects(lambda: connected_receipt({**witness, "criterion": "other"}, binding, cdn["id"], now))
    for before_status in grading.CODES.values():
        for after_status in grading.CODES.values():
            old = grading.grade([key], lambda c: grading.result(before_status, "avant"))
            new = grading.grade([key], lambda c: grading.result(after_status, "après"), {key["id"]: old[0]})
            assert new[0]["status"] == (after_status if before_status == "PASS" else before_status)


def storage():
    p = {"parts": {"keep": ["storage_a", 1, 1000], "pv1": ["storage_b", 1, 4096], "pv2": ["storage_b", 2, 1024]},
         "group": "vg"}
    hardware = {"storage_a": "8:0", "storage_b": "8:16"}
    nodes = {
        "8:0": {"table": "gpt", "type": "disk"},
        "8:16": {"table": "gpt", "type": "disk"},
        "8:1": {"type": "part", "parents": ["8:0"], "number": 1, "partuuid": "keep", "bytes": 1000 * disk.MIB,
                "signatures": [{"type": "ext4", "uuid": "fs-keep"}]},
        "8:17": {"type": "part", "parents": ["8:16"], "number": 1, "partuuid": "part-pv-a", "bytes": 4096 * disk.MIB,
                 "signatures": [{"type": "LVM2_member", "uuid": "signature-a"}]},
        "8:18": {"type": "part", "parents": ["8:16"], "number": 2, "partuuid": "part-pv-b", "bytes": 1024 * disk.MIB,
                 "signatures": [{"type": "LVM2_member", "uuid": "signature-b"}]},
        "253:1": {"type": "lvm", "parents": ["8:17"], "bytes": 1024 * disk.MIB,
                  "signatures": [{"type": "ext4", "uuid": "fs-work"}]},
    }
    observed = {"nodes": nodes, "pvs": [
        {"devno": "8:17", "uuid": "pv-a", "vg": "vg", "vg_uuid": "vg-id"},
        {"devno": "8:18", "uuid": "pv-b", "vg": "vg", "vg_uuid": "vg-id"}],
        "vgs": [{"name": "vg", "uuid": "vg-id", "pv_count": 2, "missing": 0, "pe_bytes": 4 * disk.MIB}],
        "lvs": [{"name": "work", "uuid": "lv-id", "devno": "253:1", "vg": "vg", "vg_uuid": "vg-id", "segments": {"linear"}}]}
    reference, _ = disk.storage_graph(observed, hardware, p)
    assert disk.preserve_initial(reference, reference, "grow")
    for piece, number, field, role in (("lvs", 0, "uuid", "grow"), ("vgs", 0, "uuid", "vg"),
                                        ("pvs", 0, "uuid", "pv"), ("pvs", 1, "vg_uuid", "vg")):
        modified = copy.deepcopy(observed)
        modified[piece][number][field] = "foreign"
        changed, _ = disk.storage_graph(modified, hardware, p)
        assert disk.criterion_view(reference, role) != disk.criterion_view(changed, role)
    modified = copy.deepcopy(observed)
    modified["nodes"]["8:1"]["partuuid"] = "substitute"
    changed, _ = disk.storage_graph(modified, hardware, p)
    assert not disk.preserve_initial(reference, changed, "persist")
    assert disk.criterion_view(reference, "lv") == disk.criterion_view(changed, "lv")
    lv = reference["lv"]
    content = hashlib.sha256(b"witness").hexdigest()
    old = dict(uuid=lv["uuid"], filesystem=lv["signatures"], vg_uuid=lv["vg_uuid"], sha256=content,
               bytes=512 * disk.MIB, fs_bytes=512 * disk.MIB)
    assert disk.growth_matches(old, lv, 1024 * disk.MIB, 4096, content)
    for space, witness in ((512 * disk.MIB, content), (1000 * disk.MIB, content), (1024 * disk.MIB, "other")):
        assert not disk.growth_matches(old, lv, space, 4096, witness)
    assert not disk.growth_matches(old, {**lv, "signatures": [["ext4", "different"]]}, 1024 * disk.MIB, 4096, content)
    assert disk.preserved_fstab("UUID=root / ext4 defaults 0 1\n", "UUID=root / ext4 defaults 0 1\nUUID=lab none swap defaults 0 0\n",
                                {"/mnt/lab"}, "UUID=lab")
    assert not disk.preserved_fstab("UUID=root / ext4 defaults 0 1\n", "UUID=wrong / ext4 defaults 0 1\n", set(), None)
    with patch.object(disk, "fstab_rows", return_value=[dict(source="UUID=lab", fstype="swap", options="noauto")]):
        assert not disk.persistent_swap("lab", "/dev/by-id/virtual")


def automount():
    root = "/mnt/ex200-ex05-auto"
    source = "10.200.20.10:/srv/ex200-nfs/ex05"
    master = f"{root} /etc/auto.exam --timeout=30\n"
    mapping = f"share -fstype=nfs,vers=4.2,hard,nodev,nosuid {source}\n"
    required = {"vers=4.2", "hard", "nodev", "nosuid"}
    assert disk.mount_map_matches(master, mapping, root, source, required, 30)
    for invalid in (mapping.replace("10.200.20.10", "10.200.10.10"), mapping.replace("hard", "soft"), mapping + mapping):
        assert not disk.mount_map_matches(master, invalid, root, source, required, 30)
    assert not disk.mount_map_matches(master.replace("30", "15"), mapping, root, source, required, 30)
    for expirations, reads, expected in (([True], [True, True], None), ([False], [True], "Expiration autofs absente"),
                                          ([True], [True, False], "Le nouveau déclenchement ou le témoin diverge")):
        wait, read = iter(expirations), iter(reads)
        assert disk.auto_cycle(lambda: next(read), lambda: True, lambda: True, lambda _: next(wait)) == expected


def packages():
    name = "ex200-charlie-agent"
    repo = "ex200-ex05-updates"
    history = f"Transaction ID : 34\nReturn-Code : Success\nPackages Altered:\n    Upgrade {name}-2.0-1.noarch @{repo}\n    Upgrade ex200-charlie-common-2.0-1.noarch @{repo}\n"
    assert checks.dnf_transaction_matches(history, 34, name, "2.0-1", repo, "Upgrade")
    for false in (history.replace(repo, "elsewhere"), history.replace("Upgrade", "Install"),
                  history.replace("2.0-1", "3.0-1"), history.replace("Success", "Failure")):
        assert not checks.dnf_transaction_matches(false, 34, name, "2.0-1", repo, "Upgrade")
    fp = "AB12" * 10
    sig = f"RSA/SHA256, fixture, Key ID {fp[-16:].lower()}\n"
    assert checks.installed_signatures(sig * 2, fp) and not checks.installed_signatures(sig + "(none)\n", fp)
    state = SimpleNamespace(baseline={"rpm_history": 34})
    row = dict(status="PASS", details=dict(transaction_id=34, artifact_signatures="verified"))
    assert checks.transaction_evidence(state, row, name, "2.0-1", repo, "Upgrade")["status"] == "FAIL"


def sudo():
    delegate = "/usr/bin/systemctl --no-pager status sshd.service"
    listing = f"User operator may run the following commands on lab:\n    (root) {delegate}\n"
    statuses = lambda status, stdout="": SimpleNamespace(returncode=status, stdout=stdout)
    real = checks.command

    def fake(*args, deadline=8):
        if args[0] == "/usr/bin/bash":
            return real(*args, deadline=deadline)
        if args[0] == "id":
            return statuses(0, fake.groups)
        if args[0] == "visudo":
            return statuses(0)
        if args[-1] == "operator":
            return statuses(0, fake.listing)
        return statuses(int(args[-1] == "/usr/bin/id"))

    parameters = dict(name="operator", unit="sshd.service", groups=["operator", "team"])
    with patch.object(checks, "command", side_effect=fake):
        fake.groups, fake.listing = "operator team\n", listing
        assert checks.sudo_rules(None, parameters)
        for extra in ("    (root) /usr/bin/df\n", "    (ALL) ALL\n", "    (root) NOPASSWD: /usr/bin/bash\n"):
            fake.listing = listing + extra
            assert not checks.sudo_rules(None, parameters)
        fake.listing, fake.groups = listing, "operator team wheel\n"
        assert not checks.sudo_rules(None, parameters)


def scripts():
    seed = context("exam")
    parameters = {"objective": "D03.03", "path": "enumerate.sh"}
    with tempfile.TemporaryDirectory() as root:
        path = Path(root) / "enumerate.sh"
        path.write_text('(($#)) || exit 64\nn=0\nfor argument do\n  n=$((n+1))\n  printf "%s:%s\\n" "$n" "$argument"\ndone\n')
        state = SimpleNamespace(context=seed, work=path.parent)

        def real_actor(*args, isolated):
            assert isolated is True
            return subprocess.run(args, capture_output=True, text=True, timeout=5)

        with patch.object(checks, "actor", side_effect=real_actor):
            assert checks.script_case(state, parameters)
            path.write_text('(($#)) || exit 64\nn=0\nfor argument in $*; do\n  n=$((n+1))\n  printf "%s:%s\\n" "$n" "$argument"\ndone\n')
            assert not checks.script_case(state, parameters)
        inputs = list(checks.script_inputs(seed, {}, "D03.01", path.parent))
        for bad in ([], ["-1", "3"], ["", "2"], ["1", "3", "7"]):
            assert (bad, 64, "") in inputs


def network():
    test = runpy.run_path(str(ROOT / "infrastructure/scripts/lib/network-check.py"))["main"]
    args = ["--classify", "enp0s3", "08:00:27:00:00:01", "10.200.20.21/24", "fd52:4853:4100:20::21/64"]
    rules = [{"priority": 0, "table": "local", "src": "all"}, {"priority": 32766, "table": "main", "src": "all"}]
    link = [{"ifname": "lo"}, {"ifname": "enp0s3", "address": args[2]}]

    def snapshot(*args):
        if args[0] == "link":
            return link
        if args[1] == "rule":
            return rules + ([{"priority": 32767, "table": "default", "src": "all"}] if args[0] == "-4" else [])
        if args[1] == "route":
            return [{"dst": "default"}] if snapshot.unsafe else []
        ip, length = ("10.200.20.22", 24) if args[0] == "-4" else ("fd52:4853:4100:20::21", 64)
        return [{"addr_info": [{"scope": "global", "local": ip, "prefixlen": length}]}]

    snapshot.unsafe = False
    from unittest.mock import mock_open
    with patch("builtins.open", mock_open(read_data="0")), patch.dict(test.__globals__, {"snapshot": snapshot}):
        assert test(args) == 1
        snapshot.unsafe = True
        assert test(args) == 3
    with patch.dict(test.__globals__, {"snapshot": lambda *args: (_ for _ in ()).throw(FileNotFoundError("ip"))}):
        assert test(args) == 5
    grader = State.__new__(State)
    grader.domain = None
    grader.network_safe = False
    local = item(method="local", probe="network")
    for status, expected in ((1, "FAIL"), (3, "GUARD_REFUSED"), (5, "INFRA_ERROR")):
        grader.network_status = status
        assert grader.observe(local)["status"] == expected
    grader.network_status = 1
    assert grader.observe({**local, "probe": "nfs"})["status"] == "NOT_TESTED"


def baseline():
    state = State.__new__(State)
    state.context = context("exam")
    state.spec = dict(exam="EX04", fixture="fixture", reference_text="base\n", witness="A1\n", volume_witness="LV\n",
                      storage=False, objective_ids=[], baseline={"allowed_initial": []})
    state.rubric = {"criteria": [item(method="local", probe="exact_file")]}
    state.binding = attempt_binding(state.context, None)
    state.boot = identity(20)
    state.readiness = lambda: None
    state.observe = lambda _: grading.result("PASS", "Déjà livré")
    with tempfile.TemporaryDirectory() as root:
        state.input, state.work = Path(root) / "input", Path(root) / "work"
        state.input.mkdir()
        state.work.mkdir()
        for filename, contents in state.fixtures().items():
            (state.input / filename).write_text(contents)
        for filename in ("incoming.txt", "links-source.txt"):
            (state.work / filename).write_text("base\n")
        report = state.capture_baseline()
        assert report["ready"] is False
        rejects(lambda: valid_baseline(report, state.binding, report["rubric_sha256"], report["captured_at"], []))
        state.spec["baseline"]["allowed_initial"] = ["EX04-C01"]
        report = state.capture_baseline()
        assert report["ready"] and valid_baseline(report, state.binding, report["rubric_sha256"], report["captured_at"], ["EX04-C01"])
        (state.input / "events.log").write_text("other")
        rejects(state.capture_baseline)


if __name__ == "__main__":
    globals()[sys.argv[1]]()
