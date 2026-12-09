"""Tests for Productsense's scripts. Run from the repo root: python3 -m unittest discover tests"""
from __future__ import annotations

import copy
import datetime as dt
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = json.loads((ROOT / "tests" / "fixtures" / "brief.json").read_text(encoding="utf-8"))


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    spec.loader.exec_module(module)
    return module


validate_brief = load("validate_brief", ROOT / "skills/export/scripts/validate_brief.py")
to_intake = load("to_mycelium_intake", ROOT / "skills/export/scripts/to_mycelium_intake.py")
clusters = load("clusters", ROOT / "skills/review/scripts/clusters.py")
calibration = load("calibration", ROOT / "skills/review/scripts/calibration.py")
reminders = load("reminders", ROOT / "hooks/reminders.py")


class SharedCopies(unittest.TestCase):
    def test_copies_are_current(self):
        result = subprocess.run([sys.executable, str(ROOT / "tools/sync_shared.py"), "--check"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


class ValidateBrief(unittest.TestCase):
    def test_fixture_is_valid(self):
        self.assertEqual(validate_brief.validate(FIXTURE), [])

    def test_needs_an_outside_story(self):
        brief = copy.deepcopy(FIXTURE)
        for story in brief["stories"]:
            story["is_the_builder"] = True
        self.assertTrue(any("someone other than the builder" in p for p in validate_brief.validate(brief)))

    def test_untested_high_importance_must_be_named(self):
        brief = copy.deepcopy(FIXTURE)
        del brief["assumptions"][1]["untested"]
        self.assertTrue(any("a-0025" in p for p in validate_brief.validate(brief)))

    def test_flags_email_addresses(self):
        brief = copy.deepcopy(FIXTURE)
        brief["stories"][1]["what_happened"] += " Contact kari@example.com."
        self.assertTrue(any("email" in p for p in validate_brief.validate(brief)))

    def test_rejects_evidence_levels(self):
        brief = copy.deepcopy(FIXTURE)
        brief["stories"][1]["evidence_level"] = "seen"
        self.assertTrue(validate_brief.schema_problems(brief))


class MyceliumIntake(unittest.TestCase):
    def test_whitelist_only(self):
        intake = to_intake.convert(FIXTURE)
        self.assertEqual(intake["schema"], "mycelium.intake/v1")
        allowed = {"schema", *to_intake.INTAKE_FIELDS}
        self.assertTrue(set(intake) <= allowed)
        for gone in ("why_now", "outside_view", "open_questions"):
            self.assertNotIn(gone, intake)
        self.assertEqual(set(intake["assumptions"][1]), {"id", "belief", "type", "importance"})

    def test_ethics_flag_travels_as_assumption(self):
        intake = to_intake.convert(FIXTURE)
        self.assertIn("ethical", {a["type"] for a in intake["assumptions"]})

    def test_refuses_other_schemas(self):
        with self.assertRaises(ValueError):
            to_intake.convert({"schema": "something/else"})


class Clusters(unittest.TestCase):
    def test_links_by_shared_tag_and_suggests_read(self):
        tingles = [
            {"id": "t-0001", "author": "a", "source": "process-need", "status": "raw", "tags": {"domains": ["invoicing"]}},
            {"id": "t-0002", "author": "b", "source": "personal-pain", "status": "raw", "tags": {"domains": ["invoicing"], "roles": ["accountant"]}},
            {"id": "t-0003", "author": "a", "source": "process-need", "status": "parked", "tags": {"roles": ["accountant"]}},
            {"id": "t-0004", "author": "a", "source": "edge", "status": "dropped", "tags": {"domains": ["invoicing"]}},
            {"id": "t-0005", "author": "a", "source": "edge", "status": "raw", "tags": {"domains": ["fishing"]}},
        ]
        result = clusters.build_clusters(tingles)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["tingles"], ["t-0001", "t-0002", "t-0003"])
        self.assertTrue(result[0]["suggest_read"])


class Calibration(unittest.TestCase):
    def test_brier_per_author(self):
        forecasts = [
            {"author": "h", "p_person": 0.6, "p_agent": 0.35, "outcome": True, "tags": ["invoicing"]},
            {"author": "h", "p_person": 0.8, "p_agent": 0.5, "outcome": False, "tags": ["invoicing"]},
            {"author": "k", "p_person": 0.5, "outcome": None},
        ]
        report = calibration.score(forecasts, min_per_tag=30)
        self.assertEqual(report["h"]["resolved"], 2)
        self.assertAlmostEqual(report["h"]["person_brier"], ((0.4 ** 2) + (0.8 ** 2)) / 2, places=4)
        self.assertEqual(report["h"]["per_tag"], {})
        self.assertEqual(report["h"]["tags_below_minimum"], ["invoicing"])
        self.assertNotIn("k", report)


class Reminders(unittest.TestCase):
    def test_silent_without_store(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(reminders.build_message(Path(tmp), str(Path(tmp) / "none"), dt.date(2026, 12, 9)))

    def test_reports_due_and_inbox(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / ".git").mkdir()
            store = repo / ".productsense"
            (store / "inbox").mkdir(parents=True)
            (store / "inbox" / "v1.json").write_text("{}")
            (store / "tingles.yml").write_text(
                "tingles:\n"
                "  - id: t-0001\n    status: parked\n    due: 2026-12-01\n"
                "  - id: t-0002\n    status: parked\n    due: 2027-01-01\n"
                "  - id: t-0003\n    status: dropped\n    due: 2026-11-01\n")
            message = reminders.build_message(repo, None, dt.date(2026, 12, 9))
            self.assertIn("t-0001", message)
            self.assertNotIn("t-0002", message)
            self.assertNotIn("t-0003", message)
            self.assertIn("1 outcome file", message)


class SkillFrontmatter(unittest.TestCase):
    def test_names_match_folders_and_descriptions_fit(self):
        import yaml
        for skill_md in (ROOT / "skills").glob("*/SKILL.md"):
            text = skill_md.read_text(encoding="utf-8")
            front = yaml.safe_load(text.split("---")[1])
            self.assertEqual(front["name"], skill_md.parent.name)
            self.assertLessEqual(len(front["description"]), 1024)
            self.assertLess(len(text.splitlines()), 500, skill_md)

    def test_versions_match_plugin(self):
        import yaml
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"Version {plugin['version']}", readme)
        for skill_md in (ROOT / "skills").glob("*/SKILL.md"):
            front = yaml.safe_load(skill_md.read_text(encoding="utf-8").split("---")[1])
            self.assertEqual(str(front["metadata"]["version"]), plugin["version"], skill_md)


class PreCommitEvalSelection(unittest.TestCase):
    def pick(self, *paths):
        out = subprocess.run([sys.executable, str(ROOT / "tools/hooks/eval_cases.py")],
                             input="\n".join(paths), capture_output=True, text=True, check=True)
        return out.stdout.split()

    def test_every_eval_case_is_known(self):
        spec = importlib.util.spec_from_file_location("eval_cases_mod", ROOT / "tools/hooks/eval_cases.py")
        on_disk = sorted(p.parent.name for p in (ROOT / "evals").glob("*/case.yaml"))
        source = (ROOT / "tools/hooks/eval_cases.py").read_text(encoding="utf-8")
        for case in on_disk:
            self.assertIn(f'"{case}"', source)
        self.assertIsNotNone(spec)

    def test_docs_run_nothing_and_skills_run_their_cases(self):
        self.assertEqual(self.pick("README.md", "CHANGELOG.md"), [])
        self.assertEqual(self.pick("skills/read/SKILL.md"), ["read-quick"])
        self.assertEqual(len(self.pick("shared/references/store.md")), 6)


if __name__ == "__main__":
    unittest.main()
