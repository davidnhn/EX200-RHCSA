"""Lancer le client SSH du cours exclusivement sous l’identité ordinaire du pair."""
import os
from pathlib import Path
import runpy
import subprocess
import sys


def main():
    if os.geteuid() == 0 or len(sys.argv) != 9:
        return 2
    first, second, uid, family, *keys = sys.argv[1:]
    if family not in {"4", "6"}:
        return 2
    try:
        script = Path(__file__).resolve().parents[2] / "projects/P22-ssh-firewall/scripts/ssh-peer.py"
        auth = runpy.run_path(str(script))["auth_for"]
        return int(not auth((first, second), "exam-candidate", int(uid), family, *keys))
    except (OSError, ValueError, subprocess.SubprocessError):
        return 2


if __name__ == "__main__":
    sys.exit(main())
