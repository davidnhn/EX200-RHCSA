"""Vérifie le plan Windows à l'aide d'un adaptateur VirtualBox simulé."""

import hashlib
import runpy
import tempfile
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
PROVISION = runpy.run_path(str(ROOT / "infrastructure/virtualbox/provision.py"))
ID = "11111111-1111-1111-1111-111111111111"


class ProvisionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name).resolve()
        self.calls = []
        self.inventory = yaml.safe_load(PROVISION["INVENTORY"].read_text(encoding="utf-8"))

    def runner(self, *args):
        self.calls.append(args)
        return f'"infra01" {{{ID}}}\n' if args == ("list", "vms") else ""

    def test_plan_never_changes_existing_machine(self):
        lab = PROVISION["Lab"](self.base, self.runner, self.inventory)
        lab.create()
        self.assertEqual(self.calls, [("list", "vms")])
        self.assertFalse(lab.state_path.exists())

    def test_foreign_namesake_is_rejected_before_mutation(self):
        def collision(*args):
            self.calls.append(args)
            return f'"EX200-infra01" {{{ID}}}\n'

        lab = PROVISION["Lab"](self.base, collision, self.inventory)
        with self.assertRaisesRegex(ValueError, "ne fait pas partie"):
            lab.create(apply=True)
        self.assertEqual(self.calls, [("list", "vms")])

    def test_existing_unregistered_folder_is_preserved(self):
        (self.base / "EX200-server01").mkdir()
        lab = PROVISION["Lab"](self.base, self.runner, self.inventory)
        with self.assertRaisesRegex(ValueError, "sans inscription"):
            lab.create(apply=True)
        self.assertEqual(self.calls, [("list", "vms")])

    def test_iso_hash_checked_before_use(self):
        path = self.base / "fixture.iso"
        path.write_bytes(b"fixture")
        verify_iso = PROVISION["verify_iso"]
        self.assertEqual(verify_iso(path, hashlib.sha256(b"fixture").hexdigest()), path)
        with self.assertRaisesRegex(ValueError, "Empreinte"):
            verify_iso(path, "0" * 64)

    def test_isolation_requires_single_internal_adapter(self):
        check = PROVISION["check_isolation"]
        valid = {"nic1": "intnet", "intnet1": "rhcsa-lab", "nic2": "none"}
        check(valid, "rhcsa-lab")
        for extra in ({"nic2": "nat"}, {"nic1": "bridged"}, {"intnet1": "rhcsa-exam"}):
            with self.assertRaisesRegex(ValueError, "carte externe"):
                check(valid | extra, "rhcsa-lab")
        with self.assertRaisesRegex(ValueError, "dossier partagé"):
            check(valid | {"SharedFolderNameMachineMapping1": "shared"}, "rhcsa-lab")
