"""Fixtures de décision du lot 7 sur un système Linux générique."""
import copy
import hashlib
import io
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tarfile
import tempfile
import time
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "mock-exams/lib"), str(ROOT / "infrastructure/scripts/lib")]
import checks
from engine import State, storage_binding
from evidence import receipts
from grading import as_csv, digest, grade, markdown, result, scorecard, summary, verify_prior
from lab_context import attempt_binding, expected_addresses, validated_context
import storage_checks as storage


def identity(index):
    return f"08000000-0000-4000-8000-{index:012d}"


def context(mode, exam="EX04"):
    profile, target = ("rhcsa-exam", "exam01") if mode == "exam" else ("rhcsa-lab", "server01")
    roles = {}
    for index, role in enumerate((target, "infra01", "server02"), 1):
        _, ipv4, ipv6 = expected_addresses(mode, role)
        roles[role] = dict(ipv4=ipv4, ipv6=ipv6, interface="enp0s3", mac=f"08:00:27:00:00:0{index}",
                           dmi=identity(index), snapshot=dict(name="fixture", uuid=identity(index+3), verified=True))
    out = dict(schema=1, mode=mode, role=target, profile=profile, lab_id="training-fixture", target=roles.pop(target),
               peers=roles, storage=None)
    if mode == "exam":
        now = int(time.time())
        out.update(schema=2, exam=exam, attempt="exercise-fixture", seed=29, policy="exam",
                   course_commit="a" * 40, subject_version="2026.12.06.3",
                   window={"start": now - 1000, "end": now + 1000})
    return out


def session(binding, phase, boot, begin, end):
    return dict(schema=2, binding=binding, phase=phase, window={"start": begin, "end": end},
                target_boot=identity(boot), peer_boots={"infra01": identity(22), "server02": identity(23)})


def rejects(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("Une preuve divergente a été acceptée")


def grading():
    criteria = [dict(id=str(n), objective="D01.01", method="local", probe="exact_file", points=p, persistent=stable, depends=[])
                for n, (p, stable) in enumerate(((110, True), (65, False), (80, False), (45, True)))]
    statuses = ["PASS", "PASS", "FAIL", "INFRA_ERROR"]
    observe = lambda item: result(statuses[int(item["id"])], "fixture")
    before = grade(criteria, observe)
    status = summary(before)
    assert status == dict(gained=65, lost=80, pending=155, evaluable=145, possible=[65, 220],
                          complete=False, target_reached=None)
    binding = attempt_binding(context("exam"), "disk-state")
    now = int(time.time())
    first = session(binding, "before", 20, now - 300, now - 90)
    second = session(binding, "after", 21, now - 60, now + 500)
    report = dict(schema=2, phase="before", binding=binding, boot=identity(20), rubric_sha256=digest(criteria),
                  baseline_sha256="b" * 64, session=first, created_at=now - 95, previous_boot=None,
                  criteria=before, task=None, storage_state=None, growth_witnesses={}, **scorecard(before))
    assert "incomplète" in markdown(report) and "65,80,155" in as_csv(report)
    for conflict in [dict(exam="EX03"), dict(attempt="other-attempt"), dict(storage_id="other-disks"), dict(peers={})]:
        rejects(lambda: verify_prior(report, {**binding, **conflict}, digest(criteria), second, criteria, "b" * 64, None))
    rejects(lambda: verify_prior(report, binding, digest(criteria), {**second, "target_boot": identity(20)},
                                 criteria, "b" * 64, None))
    prior = verify_prior(report, binding, digest(criteria), second, criteria, "b" * 64, None)
    after = grade(criteria, observe, prior)
    assert summary(after)["possible"] == [175, 220]
    statuses[0] = "FAIL"
    assert summary(grade(criteria, observe, prior))["possible"] == [65, 110]
    statuses[:] = ["PASS"] * 4
    before = grade(criteria, observe)
    after = grade(criteria, observe, {item["id"]: item for item in before})
    assert summary(after)["target_reached"] is True


def guards():
    train, exam = context("training"), context("exam")
    assert validated_context(train, "training") and validated_context(exam, "exam", "EX04")
    rejects(lambda: validated_context(exam, "training"))
    rejects(lambda: validated_context(train, "exam"))
    rejects(lambda: validated_context(exam, "exam", "EX03"))
    for field, value in (("role", "server01"), ("profile", "rhcsa-lab")):
        rejects(lambda: validated_context({**exam, field: value}, "exam"))
    for key, value in (("ipv4", train["target"]["ipv4"]), ("dmi", exam["peers"]["infra01"]["dmi"]),
                       ("snapshot", {**exam["target"]["snapshot"], "verified": False})):
        rejects(lambda: validated_context({**exam, "target": {**exam["target"], key: value}}, "exam"))
    hardware = {name: dict(media_uuid=identity(i + 10), controller="SATA", port=i, serial=f"SERIAL{i}",
                           id_path=f"path-{i}", by_id=f"/dev/disk/by-id/disk-{i}", bytes=8589934592)
                for i, name in enumerate(("storage_a", "storage_b"), 1)}
    inv = dict(schema=1, lab_id=exam["lab_id"], role="exam01", dmi_uuid=exam["target"]["dmi"], disks=hardware,
               snapshot=dict(uuid=exam["target"]["snapshot"]["uuid"], restore_tested=True,
                             media_uuids=[row["media_uuid"] for row in hardware.values()]))
    assert len(storage_binding(exam, inv)) == 64
    rejects(lambda: storage_binding(exam, {**inv, "role": "server01"}))
    rejects(lambda: storage_binding(exam, {**inv, "dmi_uuid": identity(99)}))
    state = State.__new__(State)
    state.context, state.boot, state.domain = exam, identity(20), None
    state.binding = attempt_binding(exam, None)
    row = dict(criterion="EX04-C01", role="server02", status="PASS", observation="fixture", observed_at=int(time.time()),
               observed_dmi=exam["peers"]["server02"]["dmi"], observed_boot=identity(23), details={})
    phase = session(state.binding, "before", 20, row["observed_at"] - 30, row["observed_at"] + 30)
    item = dict(id="EX04-C01", objective="D08.03", method="peer", roles=["server02"], probe=None,
                parameters={}, persistent=True)
    envelope = dict(schema=2, session=phase, items=[row])
    state.receipts = receipts(envelope, phase, [item], row["observed_at"])
    assert state.observe(item)["status"] == "PASS"
    filtering = {**item, "objective": "D08.04"}
    with patch.object(checks, "command", return_value=SimpleNamespace(returncode=0, stdout="running\n")):
        assert state.observe(filtering)["status"] == "PASS"
    with patch.object(checks, "command", return_value=SimpleNamespace(returncode=1, stdout="not running\n")):
        assert state.observe(filtering)["status"] == "FAIL"
    rejects(lambda: receipts({**envelope, "session": {**phase, "target_boot": identity(22)}}, phase, [item], row["observed_at"]))


def probes():
    assert checks.service_matches("enabled", "active", True)
    assert not checks.service_matches("disabled", "active", True)
    assert not checks.service_matches("enabled", "active", False)
    assert checks.persistent_relay("httpd_can_network_relay  (on  ,  on)  Allow")
    assert not checks.persistent_relay("httpd_can_network_relay  (on  ,  off)  Allow")
    before = SimpleNamespace(previous_boot=None)
    after = SimpleNamespace(previous_boot="boot-before")
    with patch.object(checks, "output", return_value='args="ex200.intent=fixture"\n'):
        assert checks.kernel_arg(before, {"arg": "ex200.intent=fixture"})
        with patch.object(Path, "read_text", return_value="quiet"):
            assert not checks.kernel_arg(after, {"arg": "ex200.intent=fixture"})
    assert checks.port_label("http_port_t tcp 80, 18204-18206", 18204)
    assert not checks.port_label("ssh_port_t tcp 18204", 18204)
    with patch.object(checks, "command", side_effect=[SimpleNamespace(returncode=0, stdout="lab\n"),
                                                    SimpleNamespace(returncode=0), SimpleNamespace(returncode=1)]):
        assert not checks.firewall(SimpleNamespace(context={"target": {"interface": "enp0s3"}}), {"zone": "lab", "port": 18204})
    valid = "[lab]\nbaseurl=http://10.200.20.10/lab\nenabled=1\ngpgcheck=1\nrepo_gpgcheck=1\ngpgkey=file:///key"
    assert checks.parse_repo(valid, "lab", "http://10.200.20.10/lab", "file:///key")
    assert not checks.parse_repo(valid.replace("repo_gpgcheck=1", "repo_gpgcheck=0"), "lab", "http://10.200.20.10/lab", "file:///key")
    assert checks.rpm_matches("example|1-1\n", "example", "1-1")
    assert not checks.rpm_matches("example|1-2\n", "example", "1-1")
    bundle = io.BytesIO()
    with tarfile.open(fileobj=bundle, mode="w:gz") as archive:
        file = tarfile.TarInfo("source.txt")
        file.size = 3
        archive.addfile(file, io.BytesIO(b"ok\n"))
    assert checks.archive_matches(bundle.getvalue(), {"source.txt": "ok\n"}, "gz")
    assert not checks.archive_matches(bundle.getvalue(), {"source.txt": "changed"}, "gz")
    point = "/mnt/fixture"
    mounts = [{"target": point, "source": "UUID=wrong", "devno": "8:4", "type": "ext4", "root": "/",
               "options": ["rw", "nodev", "nosuid"]}]
    assert storage.mount_matches(mounts, "8:4", point, "ext4")
    assert not storage.mount_matches(mounts, "8:3", point, "ext4")
    config = {"target": point, "source": "UUID=good", "options": "rw,nodev,nosuid", "fstype": "ext4"}
    for rows, outcome in (([], False), ([config], True), ([{**config, "source": "UUID=wrong"}], False)):
        with patch.object(storage, "output", return_value=json.dumps({"filesystems": rows})):
            assert storage.local_fstab(point, "good") is outcome
    tree = {"8:4": {"type": "part", "parents": ["8:0"], "number": 4, "bytes": 352 * storage.MIB,
                    "parttype": storage.PART_TYPES["swap"], "partuuid": "fixture", "start_bytes": storage.MIB}}
    assert storage.partition(tree, "8:0", 4, 352, "swap") == "8:4"
    assert storage.partition(tree, "8:0", 4, 351, "swap") is None
    lv = dict(lvs=[dict(name="work", vg="group", uuid="lv-id", devno="253:0", segments={"linear"}, vg_uuid="vg")],
              nodes={"253:0": {"parents": ["8:4"], "bytes": 1024 * storage.MIB}})
    assert storage.volume_through({"group": "group", "lv_mib": 1024}, lv, {"8:4"}, {"uuid": "vg"}) == "253:0"
    assert storage.volume_through({"group": "group", "lv_mib": 1023}, lv, {"8:4"}, {"uuid": "vg"}) is None
    with tempfile.TemporaryDirectory() as work:
        state = SimpleNamespace(work=Path(work), context=context("exam"))
        exact = state.work / "witness.txt"
        exact.write_bytes(b"fixture\n")
        modes = {"path": "witness.txt", "mode": "0640"}
        exact.chmod(0o640)
        assert checks.permissions(state, modes)
        exact.chmod(0o666)
        assert not checks.permissions(state, modes)
        lookalike = state.work / "directory"
        lookalike.mkdir()
        lookalike.chmod(0o640)
        assert not checks.permissions(state, {"path": "directory", "mode": "0640"})
        fs = exact.stat().st_dev
        dev = f"{os.major(fs)}:{os.minor(fs)}"
        fingerprint = hashlib.sha256(b"fixture\n").hexdigest()
        assert storage.data_intact(work, dev, fingerprint)
        exact.write_bytes(b"other\n")
        assert not storage.data_intact(work, dev, fingerprint)
        script = state.work / "check.sh"
        args = {"path": "check.sh", "objective": "D03.01"}
        script.write_text('[[ $# == 2 && $1 =~ ^[0-9]+$ && $2 =~ ^[0-9]+$ ]] || exit 64\n'
                          'if ((10#$1 >= 10#$2)); then printf "OK\\n"; else printf "LOW\\n"; fi\n')
        with patch.object(checks, "actor", side_effect=lambda *cmd, isolated: subprocess.run(cmd, capture_output=True, text=True)):
            assert checks.script_case(state, args)
            script.write_text('printf "OK\\n"\n')
            assert not checks.script_case(state, args)
    with patch.object(checks, "command", side_effect=[SimpleNamespace(stdout="system_u:object_r:httpd_sys_content_t:s0"),
                                                     SimpleNamespace(returncode=1)]):
        assert not checks.selinux_context(None, {"path": "/test", "policy": True})


def peers():
    import socket
    probes = runpy.run_path(str(ROOT / "projects/P22-ssh-firewall/scripts/ssh-peer.py"))
    route = b'[{"prefsrc":"fd52:4853:4100:20::10","dev":"enp0s3"}]'
    sock = SimpleNamespace(recv=lambda size: b"SSH-2.0-Test\r\n")
    from contextlib import nullcontext
    with patch("subprocess.check_output", return_value=route):
        with patch("socket.create_connection", return_value=nullcontext(sock)):
            assert not probes["ssh_decision"]("fd52:4853:4100:20::10", "fd52:4853:4100:20::21", "6", False)
        with patch("socket.create_connection", side_effect=socket.timeout):
            assert probes["ssh_decision"]("fd52:4853:4100:20::10", "fd52:4853:4100:20::21", "6", False)
    with tempfile.TemporaryDirectory() as work:
        known, good, other = (Path(work) / x for x in ("known", "approved", "control"))
        known.write_text("10.200.20.21,fd52:4853:4100:20::21 ssh-ed25519 AAAA\n")
        for file in (known, good, other):
            file.touch()
            file.chmod(0o600)
        stamp = "SHA256:" + "A" * 43
        success = SimpleNamespace(returncode=0, stdout="exam-candidate\n47000\n")
        fail = SimpleNamespace(returncode=255, stderr="Permission denied (publickey)")
        for responses, expected in (([success, fail], True), ([fail, fail], False), ([success, success], False)):
            with patch("subprocess.check_output", return_value=f"256 {stamp} (ED25519)"), patch("subprocess.run", side_effect=responses):
                assert probes["auth_for"](("10.200.20.21", "fd52:4853:4100:20::21"),
                                          "exam-candidate", 47000, "6", known, stamp, good, other) is expected


def avc():
    path = "/srv/ex200-p23-challenge/probe.txt"
    script = ROOT / "projects/P23-selinux-fundamentals/scripts/avc-match.py"
    match = runpy.run_path(str(script))["matches"]
    ref = (
        'type=AVC msg=audit(2000.120:3): avc: denied { read } for name="probe.txt" dev=fd:00 ino=64 '
        'scontext=system_u:system_r:httpd_t:s0 tcontext=system_u:object_r:user_home_t:s0 tclass=file permissive=0\n'
        f'type=PATH msg=audit(2000.120:3): item=0 name="{path}" inode=64 dev=fd:00\n')
    assert match(ref, path, 64, 1999, 2001)
    assert not match(ref, path, 64, 2001, 2002)
    assert not match(ref, path, 65, 1999, 2001)
    for bad in (ref.replace(path, "/var/tmp/probe.txt"), ref.replace("permissive=0", "permissive=1"),
                ref.replace("user_home_t", "default_t"), ref.replace("inode=64", "inode=66"),
                ref.replace(f':3): item=0 name="{path}"', f':4): item=0 name="{path}"')):
        assert not match(bad, path, 64, 1999, 2001)
    wrong = subprocess.run([sys.executable, str(script), identity(99), str(int(time.time())), __file__],
                           input=ref, text=True, capture_output=True)
    assert wrong.returncode == 2


if __name__ == "__main__":
    globals()[sys.argv[1]]()
