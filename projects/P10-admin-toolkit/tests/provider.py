#!/usr/bin/env python3
"""Double des commandes système. Les sorties réalistes varient par scénario."""
import json
import sys
from pathlib import Path

path = Path(sys.argv[0])
data = json.loads((path.parent / "observations.json").read_text(encoding="utf-8"))
scenario = (path.parent / "mode").read_text(encoding="ascii").strip()
user, uid, mount = data["user"], data["uid"], data["mount"]
unit, pkg = data["unit"], data["pkg"]
response = {
    "getent": f"{user}:x:{uid}:45201:Fixture:/home/{user}:/bin/bash",
    "id": str(uid),
    "systemctl": "inactive" if scenario == "drift" else "active",
    "df": "Use%\n " + str(data["drift" if scenario == "drift" else "used"]) + "%",
    "rpm": data["nevra"],
}
# Protocole annoncé dans l'énoncé. Reconnaître la commande et son sujet, sans
# imposer la disposition de toutes les options équivalentes de l'apprenant.
name = path.name
expected = {"getent": user, "id": user, "systemctl": unit, "df": mount, "rpm": pkg}
if name not in expected or expected[name] not in sys.argv[1:]:
    print("subject invalide", file=sys.stderr)
    sys.exit(32)
if name == "systemctl" and scenario == "error":
    print("transport indisponible", file=sys.stderr)
    sys.exit(4)
print("rapport illisible" if name == "df" and scenario == "format" else response[name])
if name == "systemctl" and scenario == "drift":
    sys.exit(3)
