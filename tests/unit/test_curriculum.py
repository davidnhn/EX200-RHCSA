"""Vérifie les contrôles du registre sans modifier les sources versionnées."""

import copy
import runpy
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CHECK = runpy.run_path(str(ROOT / "scripts/check-curriculum.py"))


class CurriculumTests(unittest.TestCase):
    def setUp(self):
        read = CHECK["read_register"]
        self.objectives = read(ROOT, "objectives", CHECK["OBJECTIVE_FIELDS"], ("supporting_projects",))
        self.projects = read(ROOT, "projects", CHECK["PROJECT_FIELDS"], ("prerequisites",))
        self.exams = read(ROOT, "exams", CHECK["EXAM_FIELDS"])

    def test_source_data(self):
        CHECK["validate_plan"](self.objectives, self.projects, self.exams)

    def test_missing_objective(self):
        del self.objectives["D01.11"]
        with self.assertRaisesRegex(ValueError, "Objectifs manquants"):
            CHECK["validate_plan"](self.objectives, self.projects, self.exams)

    def test_unknown_project(self):
        self.objectives["D05.01"]["primary_project"] = "P99"
        with self.assertRaisesRegex(ValueError, "P99"):
            CHECK["validate_plan"](self.objectives, self.projects, self.exams)

    def test_objective_missing_a_full_exam(self):
        self.objectives["D06.04"]["exams"] = "EX03"
        with self.assertRaisesRegex(ValueError, "D06.04"):
            CHECK["validate_plan"](self.objectives, self.projects, self.exams)

    def test_full_exam_missing_a_domain(self):
        for identifier, objective in self.objectives.items():
            if identifier.startswith("D10."):
                exams = set(objective["exams"].split())
                exams.discard("EX05")
                exams.add("EX07")
                objective["exams"] = " ".join(sorted(exams))
        with self.assertRaisesRegex(ValueError, "EX05"):
            CHECK["validate_plan"](self.objectives, self.projects, self.exams)

    def test_forward_dependency(self):
        self.projects["P04"]["prerequisites"] = "P05"
        with self.assertRaisesRegex(ValueError, "P05"):
            CHECK["validate_plan"](self.objectives, self.projects, self.exams)

    def test_invalid_full_exam_duration(self):
        self.exams["EX08"]["duration_minutes"] = "179"
        with self.assertRaisesRegex(ValueError, "EX08"):
            CHECK["validate_plan"](self.objectives, self.projects, self.exams)

    def test_implemented_claim_without_manifest(self):
        self.objectives["D01.01"]["status"] = "implemented"
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "manifeste manquant"):
                CHECK["validate_artifacts"](Path(directory), self.objectives, self.projects)

    def test_block_path_traversal(self):
        with self.assertRaisesRegex(ValueError, "hors du dossier"):
            CHECK["artifact"](ROOT, "../external.md", ("reports",), "D01.01")

    def test_rhel10_claim_requires_identifiable_evidence(self):
        self.objectives["D01.01"]["status"] = "rhel10_verified"
        with self.assertRaisesRegex(ValueError, "preuves RHEL 10 absentes"):
            CHECK["validate_artifacts"](ROOT, self.objectives, self.projects)

    def test_reboot_evidence_requires_a_real_change(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "reports").mkdir()
            (root / "reports/proof.md").write_text("Fixture de test D01.01", encoding="utf-8")
            evidence = {
                "platform": "RHEL", "release": "10.1", "vm": "fixture",
                "tested_at": "2026-01-01", "report": "reports/proof.md",
                "result": "passed", "after_reboot": "passed",
                "boot_before": "11111111-1111-1111-1111-111111111111",
                "boot_after": "22222222-2222-2222-2222-222222222222",
            }
            CHECK["verify_evidence"](root, [evidence], "D01.01", True)
            wrong = copy.deepcopy(evidence)
            wrong["boot_after"] = wrong["boot_before"]
            with self.assertRaisesRegex(ValueError, "boot identiques"):
                CHECK["verify_evidence"](root, [wrong], "D01.01", True)

    def test_inline_regex_is_not_a_markdown_link(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            doc = root / "notes.md"
            doc.write_text("Motif `[|](WARNING|ERROR)`\n", encoding="utf-8")
            CHECK["check_links"](root)
            doc.write_text("[lien cassé](absent.md)\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "lien local invalide"):
                CHECK["check_links"](root)
