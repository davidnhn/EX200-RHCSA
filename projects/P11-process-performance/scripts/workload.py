#!/usr/bin/env python3
"""Charges P11 bornées et signaux adressés à une instance précise du worker."""
import argparse
import ctypes
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

SCENARIOS = {"guided": (8, 8), "autonomous": (12, 12), "challenge": (16, 16)}
SIGNALS = {name: getattr(signal, "SIG" + name) for name in ("TERM", "KILL", "STOP", "CONT", "HUP")}
SELF = str(Path(__file__).resolve())
LIFETIME = 90
PR_SET_PDEATHSIG = 1


def read_process(pid):
    # Le comm de /proc/PID/stat peut contenir des espaces ou des parenthèses.
    path = Path("/proc") / str(pid)
    fields = (path / "stat").read_text().rsplit(") ", 1)[1].split()
    args = (path / "cmdline").read_bytes().rstrip(b"\0").split(b"\0")
    return fields[19], fields[0], int(fields[16]), path.stat().st_uid, args


def matches(record, start, scenario, token, uid, kind):
    start_time, state, _, owner, args = record
    expected = [os.fsencode(SELF), b"worker", scenario.encode(), kind.encode(), token.encode()]
    return start_time == start and owner == uid and state not in {"Z", "X"} and args[1:] == expected


def worker(scenario, kind):
    # Le noyau libère aussi la charge si le superviseur disparaît, même
    # lorsque SIGSTOP empêchait le worker d'atteindre sa propre échéance.
    parent = os.environ.get("EX200_WORKLOAD_PARENT")
    libc = ctypes.CDLL(None, use_errno=True)
    if not parent or libc.prctl(PR_SET_PDEATHSIG, signal.SIGKILL, 0, 0, 0) != 0:
        raise SystemExit(2)
    if str(os.getppid()) != parent:
        raise SystemExit(2)
    memory, interval_ms = SCENARIOS[scenario]
    deadline = time.monotonic() + LIFETIME
    if kind == "memory":
        block = bytearray(memory * 1024 * 1024)
        # Toucher les pages afin de produire une hausse RSS observable.
        block[::4096] = b"\1" * (len(block) // 4096)
        time.sleep(LIFETIME)
        return
    while time.monotonic() < deadline:
        turn = min(deadline, time.monotonic() + interval_ms / 1000)
        while time.monotonic() < turn:
            pass
        time.sleep(0.1)


def supervise(scenario, kind, token):
    # Un seul enfant. Même suspendu par SIGSTOP, il est tué à l'échéance.
    environment = {**os.environ, "EX200_WORKLOAD_PARENT": str(os.getpid())}
    with subprocess.Popen([sys.executable, SELF, "worker", scenario, kind, token], env=environment) as child:
        try:
            print(child.pid, read_process(child.pid)[0], token, flush=True)
            return child.wait(timeout=LIFETIME + 2)
        except subprocess.TimeoutExpired:
            child.kill()
            child.wait()
            return 124
        except BaseException:
            child.kill()
            child.wait()
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "worker", "inspect", *SIGNALS))
    parser.add_argument("scenario", choices=SCENARIOS)
    parser.add_argument("kind", choices=("cpu", "memory"))
    parser.add_argument("token")
    parser.add_argument("pid", nargs="?", type=int)
    parser.add_argument("start", nargs="?")
    parser.add_argument("--uid", type=int)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-f0-9]{16}", args.token):
        parser.error("marqueur hexadécimal de 16 caractères requis")
    if args.action in {"run", "worker"}:
        if os.geteuid() == 0:
            parser.error("compte ordinaire requis")
        if args.action == "run":
            return supervise(args.scenario, args.kind, args.token)
        worker(args.scenario, args.kind)
        return 0
    if args.pid is None or args.pid < 2 or not (args.start or "").isdigit():
        parser.error("PID et tick de création requis")
    uid = os.geteuid() if args.uid is None else args.uid
    if uid == 0 or (args.action in SIGNALS and (os.geteuid() == 0 or uid != os.geteuid())):
        parser.error("signaux réservés au propriétaire non privilégié")
    # Ouvrir le pidfd avant d'inspecter /proc. Il reste lié à ce seul
    # processus, même si le PID numérique est ensuite réattribué.
    try:
        fd = os.pidfd_open(args.pid)
        try:
            record = read_process(args.pid)
            if not matches(record, args.start, args.scenario, args.token, uid, args.kind):
                return 1
            if args.action == "inspect":
                print(record[2])
            else:
                signal.pidfd_send_signal(fd, SIGNALS[args.action])
        finally:
            os.close(fd)
    except (OSError, ValueError, IndexError):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
