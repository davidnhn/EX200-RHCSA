#!/usr/bin/env python3
"""Préparation, mesure et rapports communs des examens originaux EX200."""
import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import time

COURSE = Path(__file__).resolve().parents[2]
TRUSTED = Path("/usr/local/libexec/ex200/course")
SYS_LIB = COURSE / "infrastructure/scripts/lib"
ENV = {"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "LC_ALL": "C"}


def trusted():
    if os.geteuid() != 0 or COURSE != TRUSTED:
        return False
    return subprocess.run(
        ["/usr/bin/bash", "-c", 'source "$1"; lab_require_trusted_code "$2"', "bash",
         str(SYS_LIB / "trusted-root.sh"), str(COURSE)], env=ENV, check=False, timeout=15
    ).returncode == 0


if __name__ == "__main__" and not trusted():
    print("GUARD_REFUSED copie root de confiance requise", file=sys.stderr)
    sys.exit(3)

sys.path.insert(0, str(SYS_LIB))
import checks
from grading import NONFINAL, as_csv, digest, grade, markdown, result, summary, verify_prior
from lab_context import attempt_binding, expected_addresses, guard_role, private_json, require, uuid, validated_context
from storage_probe import observe_storage
from storage_checks import nfs, storage

PROBES = {**{name: getattr(checks, name) for name in (
    "exact_file", "text_report", "archive", "layout", "links", "permissions", "account", "aging", "group", "sudo_rules", "umask", "script_case",
    "installed", "repo", "flatpak_remote", "flatpak_app", "service", "timer", "journal", "tune", "boot_target", "kernel_arg",
    "time_peer", "network", "dns", "firewall", "selinux_mode", "selinux_context", "selinux_port", "selinux_relay",
)}, "storage": storage, "nfs": nfs}


class GuardError(RuntimeError):
    pass


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def boot_id():
    return uuid(Path("/proc/sys/kernel/random/boot_id").read_text().strip())


def storage_binding(context, inv):
    if inv is None:
        return None
    require(inv["schema"] == 1 and inv["lab_id"] == context["lab_id"] and inv["role"] == "exam01"
            and uuid(inv["dmi_uuid"]) == uuid(context["target"]["dmi"]), "Inventaire de stockage interprofil")
    require(inv["snapshot"]["restore_tested"] is True and
            uuid(inv["snapshot"]["uuid"]) == uuid(context["target"]["snapshot"]["uuid"]),
            "Snapshot des VDI distinct de la tentative")
    require(set(inv["disks"]) == {"storage_a", "storage_b"}, "Deux VDI requis")
    media = {uuid(d["media_uuid"]) for d in inv["disks"].values()}
    require(len(media) == 2 and media == set(map(uuid, inv["snapshot"]["media_uuids"])), "VDI non attestés dans le snapshot")
    return digest({role: {k: disk[k] for k in ("media_uuid", "controller", "port", "serial", "id_path", "by_id", "bytes")}
                   for role, disk in inv["disks"].items()})


class State:
    def __init__(self, spec, rubric, context, receipts, domain=None):
        self.spec = spec
        self.rubric = rubric
        self.context = context
        self.receipts = receipts
        self.domain = domain
        self.boot = boot_id()
        self.previous_boot = None
        self.work = Path("/var/lib/ex200-work") / spec["exam"]
        self.input = Path("/srv/ex200-exam-input") / spec["exam"]
        self.inventory = private_json(context["storage"]) if context.get("storage") else None
        self.binding = attempt_binding(context, storage_binding(context, self.inventory))
        self._storage = None
        self.network_safe = False

    def ip(self, role, family):
        import ipaddress
        if role == "target":
            role = self.context["role"]
        _, ip4, ip6 = expected_addresses("exam", role)
        return str(ipaddress.ip_interface(ip4 if family == 4 else ip6).ip)

    def http(self, role, family, port, path, max_bytes=1024):
        if not self.network_safe:
            raise GuardError("Sonde réseau omise car l’isolation ou la carte est incertaine")
        connection = http.client.HTTPConnection(self.ip(role, family), port, timeout=4)
        try:
            connection.request("GET", path, headers={"Connection": "close"})
            reply = connection.getresponse()
            return reply.status, reply.read(max_bytes + 1)
        except (OSError, http.client.HTTPException) as error:
            if role == "infra01":
                raise checks.InfraError("Service de préparation indisponible sur infra01") from error
            return 0, b""
        finally:
            connection.close()

    def storage(self):
        if self.inventory is None:
            raise GuardError("Inventaire et qualification des deux VDI absents")
        if self._storage is None:
            try:
                self._storage = observe_storage(self.inventory, self.context["lab_id"],
                                                 self.context["target"]["dmi"], role="exam01")
            except (OSError, ValueError, KeyError) as error:
                raise GuardError("Identité ou accès lecture seule des VDI non qualifié") from error
        return self._storage

    def evidence(self, item):
        manual = item["method"] == "manual"
        if not self.receipts:
            return result("MANUAL_REQUIRED" if manual else "NOT_TESTED", "Relevé de la séance et du rôle absent")
        if self.receipts.get("binding") != self.binding or self.receipts.get("target_boot") != self.boot:
            return result("GUARD_REFUSED", "Relevé d’une autre tentative ou d’un autre boot")
        rows = [row for row in self.receipts.get("items", []) if row.get("criterion") == item["id"]]
        expected = set(item["roles"])
        if any(row.get("role") not in expected for row in rows) or len({row.get("role") for row in rows}) != len(rows):
            return result("INVALID_INPUT", "Relevé dupliqué ou rôle non prévu")
        if {row["role"] for row in rows} != expected:
            return result("MANUAL_REQUIRED" if manual else "NOT_TESTED", "Relevé attendu pour tous les rôles")
        for row in rows:
            role = row["role"]
            target = role == self.context["role"]
            observed = self.context["target"] if target else self.context["peers"][role]
            if (uuid(row.get("observed_dmi")) != uuid(observed["dmi"]) or
                    (target and uuid(row.get("observed_boot")) != self.boot) or not uuid(row.get("observed_boot"))):
                return result("GUARD_REFUSED", "DMI ou boot d’observateur divergent")
            if row["status"] not in {"PASS", "FAIL", "INFRA_ERROR", "NOT_TESTED"} or not row["observation"].strip():
                return result("INVALID_INPUT", "Observation datée et motivée requise")
            moment = row.get("observed_at")
            if type(moment) is not int or not 1 <= moment <= int(time.time()) + 120:
                return result("INVALID_INPUT", "Date de relevé invalide")
        observed = [f"{row['role']} · {row['observation']}" for row in rows]
        statuses = {row["status"] for row in rows}
        if statuses & NONFINAL:
            return result("INFRA_ERROR" if "INFRA_ERROR" in statuses else "NOT_TESTED",
                          "Observation partielle ou infrastructure indisponible", observed)
        return result("FAIL" if "FAIL" in statuses else "PASS", "Relevé associé à la tentative", observed)

    def observe(self, item):
        try:
            if self.domain and not item["objective"].startswith(self.domain + "."):
                return result("NOT_TESTED", "Hors de la tâche d’apprentissage sélectionnée")
            if item["method"] in {"manual", "peer"}:
                observation = self.evidence(item)
                if item["objective"] == "D08.04" and observation["status"] == "PASS":
                    firewall = checks.command("firewall-cmd", "--state")
                    if firewall.returncode != 0 or firewall.stdout.strip() != "running":
                        return result("FAIL", "Filtrage relevé par les pairs sans firewalld actif", observation["observations"])
                return observation
            probe = item["probe"]
            if probe in {"dns", "nfs", "repo", "time_peer", "network"} and not self.network_safe:
                raise GuardError("Réseau isolé non confirmé pour cette observation")
            ok = PROBES[probe](self, item["parameters"])
            return result("PASS" if ok else "FAIL", "Résultat observé conforme" if ok else "Résultat observé divergent",
                          [f"Sonde {probe}, résultat {'conforme' if ok else 'divergent'}"])
        except GuardError as error:
            return result("GUARD_REFUSED", str(error))
        except (checks.InfraError, subprocess.SubprocessError) as error:
            return result("INFRA_ERROR", str(error))
        except (FileNotFoundError, PermissionError, ValueError) as error:
            if item["method"] == "local":
                return result("FAIL", f"Donnée de résultat absente ou illisible ({type(error).__name__})")
            return result("INVALID_INPUT", "Relevé incomplet ou illisible")
        except (OSError, KeyError, TypeError, IndexError) as error:
            return result("INFRA_ERROR", f"Observation indisponible ({type(error).__name__})")

    def readiness(self):
        if self.spec["storage"]:
            self.storage()
        if not self.network_safe:
            raise GuardError("Réseau isolé de départ non confirmé")
        if self.spec["infra_web"]:
            reply = self.http("infra01", 4, 80, "/lab/welcome.txt")
            if reply[0] != 200:
                raise checks.InfraError("Témoin HTTP d’infra01 indisponible")

    def setup(self):
        self.readiness()
        from pwd import getpwnam
        person = getpwnam(checks.DRILL_USER)
        for directory in (self.work.parent, self.input.parent):
            try:
                directory.mkdir(mode=0o755)
            except FileExistsError:
                pass
            else:
                directory.chmod(0o755)
            info = directory.lstat()
            require(stat.S_ISDIR(info.st_mode) and info.st_uid == info.st_gid == 0 and not info.st_mode & 0o022,
                    "Parent des fixtures non maîtrisé")
        # Aucune réexécution n’écrase les travaux. L’état partiel nécessite le snapshot.
        require(not self.work.exists() and not self.input.exists(), "Snapshot de départ propre requis")
        self.input.mkdir(mode=0o755)
        self.input.chmod(0o755)
        self.work.mkdir(mode=0o750)
        self.work.chmod(0o750)
        seed = self.context["seed"]
        contents = {
            "events.log": checks.event_fixture(self.spec, seed),
            "source.txt": self.spec["reference_text"],
            "witness.txt": self.spec["witness"],
            "volume-witness.txt": self.spec["volume_witness"],
            "README.txt": "Données privées de la tentative. Consulter le sujet remis séparément.\n",
        }
        for name, value in contents.items():
            item = self.input / name
            item.write_text(value, encoding="utf-8")
            item.chmod(0o644)
        for name in ("incoming.txt", "links-source.txt"):
            path = self.work / name
            with path.open("x", encoding="utf-8") as file:
                file.write(self.spec["reference_text"])
            os.chown(path, person.pw_uid, person.pw_gid)
        os.chown(self.work, person.pw_uid, person.pw_gid)

    def report(self, prior):
        if prior is not None:
            try:
                uuid(prior["boot"])
                verified = verify_prior(prior, self.binding, digest(self.rubric), self.boot, self.rubric["criteria"])
            except (KeyError, TypeError, ValueError, AttributeError) as error:
                raise GuardError(str(error)) from error
            self.previous_boot = prior["boot"]
        else:
            verified = None
        storage_state = None
        if self.spec["storage"]:
            try:
                from storage_checks import stable_storage
                storage_state = stable_storage(*self.storage())
            except GuardError:
                pass
        rows = grade(self.rubric["criteria"], self.observe, verified)
        if prior is not None and prior.get("storage_state") != storage_state:
            for row in rows:
                if row["probe"] == "storage" and row["status"] == "PASS":
                    row.update(result("FAIL" if storage_state is not None and prior.get("storage_state") is not None
                                      else "NOT_TESTED", "Identifiants ou état des VDI différents entre les deux relevés"))
        return {"schema": 1, "binding": self.binding, "phase": "after" if prior is not None else "before",
                "boot": self.boot, "previous_boot": self.previous_boot, "rubric_sha256": digest(self.rubric),
                "storage_state": storage_state,
                "criteria": rows, "score": summary(rows)}


def reset_plan(state):
    for role, item in ((state.context["role"], state.context["target"]), *state.context["peers"].items()):
        # Les noms VirtualBox ne sont jamais lus d'une chaîne à exécuter.
        print(f"EX200-{role} · instantané {item['snapshot']['uuid']}")
    print("Restaurer à froid les instantanés attestés depuis l’hyperviseur, puis relancer le prévol.")


def peer_rows(state, role, request_boot, keys):
    import runpy
    from pwd import getpwnam
    script = COURSE / "projects/P22-ssh-firewall/scripts/ssh-peer.py"
    probes = runpy.run_path(str(script))
    uid = getpwnam(checks.DRILL_USER).pw_uid
    targets = tuple(state.ip("exam01", family) for family in (4, 6))
    identity = {"role": role, "observed_dmi": state.context["peers"][role]["dmi"], "observed_boot": state.boot}
    rows = []
    for item in state.rubric["criteria"]:
        objective = item["objective"]
        if item["method"] != "peer" or role not in item["roles"] or objective not in {"D08.03", "D08.04", "D10.03"}:
            continue
        observed = []
        status = "PASS"
        for i, family in enumerate((4, 6)):
            try:
                if objective == "D10.03":
                    if not keys:
                        status = "NOT_TESTED"
                        observed.append("Clés privées de la séance absentes")
                        break
                    reply = checks.actor("/usr/bin/python3", "-Es", str(Path(__file__).with_name("peer_auth.py")),
                                         *targets, str(uid), str(family), *keys)
                    if reply.returncode == 2:
                        status = "INFRA_ERROR"
                        observed.append(f"IPv{family} prérequis client indisponible")
                        break
                    valid = reply.returncode == 0
                else:
                    valid = probes["ssh_decision"](state.ip(role, family), targets[i], str(family), role == "server02")
                if not valid:
                    status = "FAIL"
                observed.append(f"IPv{family} {'conforme' if valid else 'divergent'}")
            except (OSError, ValueError, subprocess.SubprocessError, checks.InfraError):
                status = "INFRA_ERROR"
                observed.append(f"IPv{family} observation indisponible")
                break
        rows.append({**identity, "criterion": item["id"], "observed_at": int(time.time()),
                     "status": status, "observation": ", ".join(observed)})
    return {"binding": state.binding, "target_boot": uuid(request_boot), "items": rows}


def report_output(report, output_dir):
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if output_dir is None:
        print(rendered, end="")
        return
    require(output_dir.is_absolute() and output_dir.parent.resolve() == output_dir.parent,
            "Dossier de sortie neuf absolu requis")
    output_dir.mkdir(mode=0o700)
    for name, content in (("result.json", rendered), ("result.csv", as_csv(report)), ("result.md", markdown(report))):
        with (output_dir / name).open("x", encoding="utf-8", newline="") as stream:
            stream.write(content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exam", choices=tuple(f"EX{i:02}" for i in range(1, 9)))
    parser.add_argument("action", choices=("preflight", "setup", "baseline", "grade", "after", "reset", "peer-ready"))
    parser.add_argument("context", type=Path)
    parser.add_argument("--prior", type=Path)
    parser.add_argument("--receipts", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--role", choices=("server02", "infra01"))
    parser.add_argument("--target-boot")
    parser.add_argument("--task", choices=tuple(f"D{i:02}" for i in range(1, 11)))
    parser.add_argument("--ssh-keys", nargs=4, metavar=("KNOWN", "FINGERPRINT", "APPROVED", "CONTROL"))
    args = parser.parse_args()
    require((args.action == "after") == bool(args.prior), "Preuve --prior requise après reboot uniquement")
    require(not args.apply or args.action == "setup", "--apply réservé à la préparation des fixtures")
    require((args.action == "peer-ready") == bool(args.role), "Rôle explicite requis pour la preuve pair")
    require(not args.target_boot or args.action == "peer-ready", "Boot cible réservé à la preuve pair")
    require(not args.ssh_keys or (args.target_boot and args.role == "server02"), "Clés réservées au pair autorisé")
    course_dir = COURSE / "mock-exams" / f"exam-{args.exam[2:]}"
    spec = load(course_dir / "objectives.yaml")
    rubric = load(course_dir / "scoring.yaml")
    context = validated_context(private_json(args.context), "exam", args.exam)
    if args.task:
        require(context["policy"] == "learning" and args.action in {"grade", "after"}
                and any(k.startswith(args.task + ".") for k in spec["objective_ids"]),
                "Correction par tâche réservée à l’apprentissage")
    role = args.role or "exam01"
    if not guard_role(context, role, network=False):
        raise GuardError("Identité RHEL 10, VirtualBox ou rôle refusé")
    state = State(spec, rubric, context, private_json(args.receipts) if args.receipts else None, args.task)
    if args.action == "reset":
        reset_plan(state)
        return 0
    state.network_safe = guard_role(context, role)
    if args.action == "peer-ready":
        if not state.network_safe:
            raise GuardError("Réseau du pair non conforme")
        if args.target_boot:
            print(json.dumps(peer_rows(state, role, args.target_boot, args.ssh_keys), ensure_ascii=False))
            return 0
        print(json.dumps({"binding": state.binding, "role": role, "observed_dmi": context["peers"][role]["dmi"],
                          "observed_boot": state.boot, "observed_at": int(time.time())}))
        return 0
    if args.action == "preflight":
        state.readiness()
        print("PASS prévol de la cible. Rejouer peer-ready sur les deux pairs désignés.")
        return 0
    if args.action == "setup":
        state.readiness()
        if args.apply:
            state.setup()
            print("PASS fixtures déposées. Terminer l’état initial approuvé et vérifier baseline.")
        else:
            print("Prévu : créer uniquement les dossiers de travail et d’entrée dédiés de cette VM.")
        return 0
    if args.action == "baseline":
        state.readiness()
        ref = checks.read_payload(state.input, "source.txt")
        if ref != spec["reference_text"].encode():
            raise checks.InfraError("Fixture initiale différente du sujet")
        exited = []
        for item in rubric["criteria"]:
            if item["method"] == "local" and item["probe"] not in {"script_case", "nfs"}:
                row = state.observe(item)
                if row["status"] == "PASS":
                    exited.append(item["id"])
        print(json.dumps({"binding": state.binding, "boot": state.boot,
                          "already_satisfied": exited, "manual_baseline_review_required": True}))
        return 4
    report = state.report(private_json(args.prior) if args.prior else None)
    report_output(report, args.output)
    if not report["score"]["complete"]:
        return 4
    return int(report["score"]["lost"] != 0)


if __name__ == "__main__":
    try:
        # Garde aussi le flux des futurs rapports créés par root.
        os.umask(0o077)
        sys.exit(main())
    except GuardError as error:
        print(f"GUARD_REFUSED {error}", file=sys.stderr)
        sys.exit(3)
    except (ValueError, KeyError, AttributeError, TypeError) as error:
        print(f"INVALID_INPUT {error}", file=sys.stderr)
        sys.exit(2)
    except (OSError, subprocess.SubprocessError, checks.InfraError) as error:
        print(f"INFRA_ERROR {error}", file=sys.stderr)
        sys.exit(5)
