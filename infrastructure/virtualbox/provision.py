#!/usr/bin/env python3
"""Prépare des VM VirtualBox hors ligne et protège les VM déjà enregistrées."""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
INVENTORY = ROOT / "infrastructure/inventories/lab.example.yaml"
ROLES = ("infra01", "server01", "server02", "exam01")


def registry(output):
    names = {}
    for line in output.splitlines():
        match = re.fullmatch(r'"(.*)" \{([\da-fA-F-]+)\}', line)
        if match:
            names[match[1].casefold()] = str(uuid.UUID(match[2]))
        elif line.strip():
            raise ValueError(f"Enregistrement VirtualBox illisible : {line}")
    return names


def information(output):
    return {key.strip('"'): value.strip('"') for key, value in
            (line.split("=", 1) for line in output.splitlines() if "=" in line)}


def check_isolation(info, segment):
    cards = {key: value for key, value in info.items() if re.fullmatch(r"nic\d+", key)}
    if (cards.get("nic1") != "intnet" or info.get("intnet1") != segment
            or any(value != "none" for key, value in cards.items() if key != "nic1")):
        raise ValueError("carte externe, supplémentaire ou segment inattendu")
    if any(key.lower().startswith(("forwarding", "sharedfoldername", "sharedfolderpath"))
           for key in info):
        raise ValueError("redirection ou dossier partagé présent")


def verify_iso(path, expected):
    path = path.resolve(strict=True)
    if path.suffix.lower() != ".iso" or not path.is_file() or not re.fullmatch(r"[a-fA-F0-9]{64}", expected):
        raise ValueError("Fichier ISO et SHA-256 officiel requis")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != expected.lower():
        raise ValueError("Empreinte de l’ISO différente de l’empreinte officielle fournie")
    return path


class Lab:
    def __init__(self, base, run, inventory):
        self.base = base
        self.run = run
        self.inventory = inventory
        self.state_path = base / "provision.local.json"
        self.state = json.loads(self.state_path.read_text(encoding="utf-8")) if self.state_path.exists() else {}
        if self.state:
            if set(self.state) != set(ROLES):
                raise ValueError("Rôles inattendus dans l’état local")
            for entry in self.state.values():
                if str(uuid.UUID(entry["uuid"])) != entry["uuid"] or type(entry["ready"]) is not bool:
                    raise ValueError("Identité VirtualBox invalide dans l’état local")
            if len({entry["uuid"] for entry in self.state.values()}) != len(ROLES):
                raise ValueError("Identités VirtualBox dupliquées")

    def save(self):
        temporary = self.state_path.with_suffix(".tmp")
        # Le verrou de provisionnement réserve l'écriture à ce processus.
        with temporary.open("x", encoding="utf-8") as stream:
            json.dump(self.state, stream, indent=2)
            stream.write("\n")
        temporary.replace(self.state_path)

    @staticmethod
    def name(role):
        return f"EX200-{role}"

    def resolve(self, role, registered):
        name = self.name(role)
        claimed = self.state.get(role, {}).get("uuid")
        found = registered.get(name.casefold())
        if found is not None and found != claimed:
            raise ValueError(f"{name} existe et ne fait pas partie de cette installation")
        if found is None and claimed in registered.values():
            raise ValueError(f"L’UUID attendu de {name} est enregistré sous un autre nom")
        folder = self.base / name
        cfg = folder / f"{name}.vbox"
        if folder.is_symlink() or (folder.exists() and not folder.resolve().is_relative_to(self.base)):
            raise ValueError(f"Dossier de VM hors du chemin autorisé : {name}")
        if found is not None:
            info = information(self.run("showvminfo", found, "--machinereadable"))
            if Path(info.get("CfgFile", "")).resolve() != cfg.resolve() or cfg.is_symlink():
                raise ValueError(f"Chemin de VM non reconnu : {name}")
            return info
        if folder.exists() or (claimed and self.state[role]["ready"]):
            raise ValueError(f"{name} a un état local sans inscription. Inspecter le dossier avant reprise.")
        return None

    def link(self, role, profile):
        network = self.inventory["network_profiles"][profile]["virtualbox_internal_network"]
        self.run("modifyvm", self.state[role]["uuid"], "--nic1=intnet", f"--intnet1={network}")

    def audit_isolation(self, profile):
        registered = registry(self.run("list", "vms"))
        profile_networks = self.inventory["network_profiles"]
        allowed = {entry["virtualbox_internal_network"] for entry in profile_networks.values()}
        checked = []
        for role in ROLES:
            info = self.resolve(role, registered)
            if not info or not self.state[role]["ready"]:
                raise ValueError(f"{self.name(role)} non provisionnée")
            expected_profile = {"server01": "training", "exam01": "exam"}.get(role, profile)
            segment = profile_networks[expected_profile]["virtualbox_internal_network"]
            try:
                check_isolation(info, segment)
            except ValueError as error:
                raise ValueError(f"{self.name(role)} : {error}") from error
            checked.append((role, segment))

        known_ids = {entry["uuid"] for entry in self.state.values()}
        for name, identifier in registered.items():
            if identifier in known_ids:
                continue
            info = information(self.run("showvminfo", identifier, "--machinereadable"))
            for key, segment in info.items():
                if re.fullmatch(r"intnet\d+", key) and segment in allowed and info.get(f"nic{key[6:]}") == "intnet":
                    raise ValueError(f"VM étrangère présente sur {segment} : {name}")
        for role, segment in checked:
            print(f"PASS {self.name(role)} : réseau interne unique {segment}")

    def create(self, iso=None, iso_role=None, profile=None, apply=False):
        registered = registry(self.run("list", "vms"))
        mapped = {role: self.resolve(role, registered) for role in ROLES}
        if profile and iso is not None:
            raise ValueError("Le changement de profil et l’attachement ISO sont deux opérations distinctes")
        if profile or iso is not None:
            targets = ("infra01", "server02") if profile else (iso_role,)
            for role in targets:
                if not mapped[role] or mapped[role].get("VMState") != "poweroff" or not self.state[role]["ready"]:
                    raise ValueError(f"{self.name(role)} doit être préparée et éteinte")
            for role in targets:
                print(f"{self.name(role)} : profil {profile}" if profile else f"{self.name(role)} : ISO contrôlée")
                if apply and profile:
                    self.link(role, profile)
                elif apply:
                    self.run("storageattach", self.state[role]["uuid"], "--storagectl=SATA",
                             "--port=3", "--device=0", "--type=dvddrive", f"--medium={iso}")
            return

        for role, info in mapped.items():
            if info and not self.state[role]["ready"] and info.get("VMState") != "poweroff":
                raise ValueError(f"{self.name(role)} doit être éteinte avant de terminer sa préparation")
            action = "préservée" if info and self.state[role]["ready"] else "préparation"
            print(f"{self.name(role)} : {action}")
        if not apply:
            return
        if not self.state:
            self.state = {role: {"uuid": str(uuid.uuid4()), "ready": False} for role in ROLES}
            self.save()
        for role, info in mapped.items():
            if not self.state[role]["ready"]:
                self.prepare(role, info)
                self.state[role]["ready"] = True
                self.save()

    def prepare(self, role, info):
        name, identifier = self.name(role), self.state[role]["uuid"]
        machine = self.inventory["machines"][role]
        if info is None:
            self.run("createvm", f"--name={name}", "--platform-architecture=x86", "--ostype=RedHat_64",
                     f"--basefolder={self.base}", f"--uuid={identifier}", "--register")
            info = information(self.run("showvminfo", identifier, "--machinereadable"))
        self.run("modifyvm", identifier, "--firmware=efi64", f"--cpus={machine['vcpu']}",
                 f"--memory={machine['memory_mib']}", "--graphicscontroller=vmsvga", "--rtc-use-utc=on",
                 "--clipboard-mode=disabled", "--drag-and-drop=disabled", "--nic2=none", "--boot1=dvd",
                 "--boot2=disk", "--boot3=none", "--boot4=none")
        self.link(role, "exam" if role == "exam01" else "training")
        if info.get("storagecontrollername0") != "SATA":
            self.run("storagectl", identifier, "--name=SATA", "--add=sata", "--controller=IntelAhci", "--portcount=4")
        sizes = [machine["os_disk_gib"], *(disk["capacity_gib"] for disk in machine.get("exercise_disks", []))]
        for port, size in enumerate(sizes):
            disk_name = f"disk-{port}.vdi"
            path = self.base / name / disk_name
            if path.is_symlink() or not path.resolve().is_relative_to(self.base):
                raise ValueError(f"Disque hors du dossier de lab : {disk_name}")
            attached = info.get(f"SATA-{port}-0")
            if attached and attached not in ("none", "emptydrive") and Path(attached).resolve() != path.resolve():
                raise ValueError(f"Port SATA {port} de {name} déjà occupé")
            if path.exists():
                details = self.run("showmediuminfo", "disk", str(path))
                if not re.search(rf"(?m)^Capacity:\s+{size * 1024}\s+MBytes\s*$", details):
                    raise ValueError(f"Capacité inattendue pour {disk_name}")
            else:
                self.run("createmedium", "disk", f"--filename={path}", f"--size={size * 1024}", "--format=VDI")
            self.run("storageattach", identifier, "--storagectl=SATA", f"--port={port}", "--device=0",
                     "--type=hdd", f"--medium={path}")
        if info.get("SATA-3-0") not in (None, "none", "emptydrive"):
            raise ValueError(f"Support optique inattendu sur {name}")
        self.run("storageattach", identifier, "--storagectl=SATA", "--port=3", "--device=0",
                 "--type=dvddrive", "--medium=emptydrive")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vboxmanage", default=shutil.which("VBoxManage") or
                        r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe")
    parser.add_argument("--apply", action="store_true", help="Applique le plan. Par défaut, lecture seule.")
    parser.add_argument("--profile", choices=("training", "exam"))
    parser.add_argument("--audit-isolation", choices=("training", "exam"),
                        help="Contrôle en lecture seule des cartes et segments VirtualBox.")
    parser.add_argument("--iso", type=Path)
    parser.add_argument("--sha256")
    parser.add_argument("--iso-role", choices=ROLES)
    args = parser.parse_args()
    if args.audit_isolation and (args.apply or args.profile or args.iso or args.sha256 or args.iso_role):
        parser.error("--audit-isolation est une vérification indépendante en lecture seule")
    if (args.iso or args.sha256 or args.iso_role) and not (args.iso and args.sha256 and args.iso_role):
        parser.error("--iso, --sha256 et --iso-role s’utilisent ensemble")
    base = ROOT / "local/vms"
    if base.resolve() != base:
        parser.error("Le dossier local/vms ne peut pas être redirigé")

    def run(*command):
        # Les arguments passent directement au programme sans shell.
        process = subprocess.run([args.vboxmanage, *command], capture_output=True, text=True, check=True)
        return process.stdout

    try:
        iso = verify_iso(args.iso, args.sha256) if args.iso else None
        inventory = yaml.safe_load(INVENTORY.read_text(encoding="utf-8"))
        if args.audit_isolation:
            Lab(base, run, inventory).audit_isolation(args.audit_isolation)
        elif args.apply:
            base.mkdir(parents=True, exist_ok=True)
            lock_path = base / "provision.lock"
            with lock_path.open("x", encoding="ascii") as lock:
                try:
                    lock.write(str(os.getpid()))
                    lock.flush()
                    Lab(base, run, inventory).create(iso, args.iso_role, args.profile, apply=True)
                finally:
                    lock.close()
                    lock_path.unlink()
        else:
            Lab(base, run, inventory).create(iso, args.iso_role, args.profile)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print(f"REFUS : {getattr(error, 'stderr', None) or error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
