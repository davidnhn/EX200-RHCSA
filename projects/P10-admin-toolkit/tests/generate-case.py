"""Produit un cas d'audit au seuil, avec un nom, des métriques et un journal variables."""
import json
from pathlib import Path
import random
import sys


def generate(seed, folder):
    rng = random.Random(seed)
    user = f"rhcsa-probe-{rng.randrange(10000)}"
    service = rng.choice(("sshd", "chronyd", "httpd"))
    unit = service + ".service"
    mount = rng.choice(("/", "/home", "/srv"))
    limit = rng.randint(1, 99)
    uid = rng.randrange(45000, 46000)
    nevra = f"{rng.randint(1, 9)}.{rng.randrange(50)}-{rng.randint(1, 8)}.x86_64"
    priorities = rng.choices(("INFO", "WARNING", "ERROR"), k=rng.randrange(12))
    records = {"user": user, "unit": unit, "pkg": service, "mount": mount, "used": limit,
               "uid": uid, "drift": limit + 1, "nevra": nevra}
    (folder / "observations.json").write_text(json.dumps(records), encoding="utf-8")
    (folder / "policy.tsv").write_text(f"{user}\t{unit}\t{service}\t{limit}\t{mount}\n", encoding="utf-8")
    inspect = folder / "inspect"
    inspect.mkdir()
    (inspect / "audit.conf").write_text("enabled=yes\n", encoding="ascii")
    (inspect / "events.log").write_text("".join(f"{p}|incident original {i}\n" for i, p in enumerate(priorities)),
                                       encoding="ascii")
    (inspect / "peer.txt").write_text("ok\n", encoding="ascii")
    for mode, state, used, peer in (("ok", "active", limit, "ok"), ("drift", "inactive", limit + 1, "unavailable")):
        fields = {"account": f"{user}:{uid}", "service": f"{unit}:{state}", "disk": f"{mount}:{used}%",
                  "package": f"{service}:{nevra}", "mode": "640", "config": "enabled",
                  "journal": priorities.count("ERROR"), "peer": peer}
        (folder / f"{mode}.tsv").write_text("".join(f"{k}\t{v}\n" for k, v in fields.items()), encoding="utf-8")


if __name__ == "__main__":
    seed, folder = sys.argv[1:]
    generate(int(seed), Path(folder))
