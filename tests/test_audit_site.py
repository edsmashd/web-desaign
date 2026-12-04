#!/usr/bin/env python3
"""Unit tests and known-bad failure proofs for website-design-meta."""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "audit_site.py"
BAD_DIR = ROOT / "tests" / "fixtures" / "known_bad_site"
GOOD_DIR = ROOT / "tests" / "fixtures" / "known_good_site"


class AuditSiteKnownBadProofTests(unittest.TestCase):
    def _run(self, target: Path, *extra_args: str) -> tuple[int, dict]:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(target), "--format", "json", *extra_args],
            capture_output=True,
            text=True,
            check=False,
        )
        return proc.returncode, json.loads(proc.stdout)

    def test_known_bad_site_trips_all_expected_floor_rules(self) -> None:
        rc, report = self._run(BAD_DIR, "--mode", "marketing", "--strict")
        self.assertEqual(rc, 1)
        self.assertFalse(report["passed"])
        codes = {f["code"] for f in report["findings"]}
        expected = {
            "TRANSITION_ALL",
            "LAYOUT_ANIMATION",
            "OUTLINE_NONE",
            "VIEWPORT_HAZARD",
            "NEGATED_CSS_FN",
            "HARDCODED_HEX_UTILITY",
            "AI_SLOP_GRADIENT",
            "DECORATIVE_SIDE_STRIPE",
            "EMOJI_AS_ICON",
            "FAKE_DATA_SLOP",
            "TEMPLATE_PUNCTUATION",
            "MISSING_A11Y_BASICS",
            "REDUCED_MOTION_MISSING",
            "CONVERGENCE_DISPLAY_FONT",
            "MISSING_FOCUS_VISIBLE",
        }
        missing = expected - codes
        self.assertFalse(missing, f"Known-bad fixture failed to trigger: {sorted(missing)}")

    def test_existing_repo_mode_skips_convergence_display_font(self) -> None:
        _, report = self._run(BAD_DIR, "--mode", "existing-repo")
        codes = {f["code"] for f in report["findings"]}
        self.assertNotIn("CONVERGENCE_DISPLAY_FONT", codes)

    def test_known_good_site_passes_strict_zero_warnings(self) -> None:
        rc, report = self._run(GOOD_DIR, "--mode", "marketing", "--strict", "--fail-on-warnings")
        self.assertEqual(rc, 0, f"Unexpected findings: {report['findings']}")
        self.assertTrue(report["passed"])
        self.assertEqual(report["summary"]["error_count"], 0)
        self.assertEqual(report["summary"]["warning_count"], 0)

    def test_hook_stdin_ignores_non_frontend_and_audits_frontend(self) -> None:
        bad_html = str(BAD_DIR / "index.html")
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--hook-stdin", "--format", "json", "--strict"],
            input=json.dumps({"tool_input": {"file_path": bad_html}}),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 1)
        data = json.loads(proc.stdout)
        self.assertGreater(data["summary"]["error_count"], 0)

        proc_skip = subprocess.run(
            [sys.executable, str(SCRIPT), "--hook-stdin", "--strict"],
            input=json.dumps({"tool_input": {"file_path": str(ROOT / "README.md")}}),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_skip.returncode, 0)


class MetaSkillPackageIntegrityTests(unittest.TestCase):
    def test_all_skill_frontmatter_within_budget_and_no_em_dash(self) -> None:
        skill_files = [ROOT / "SKILL.md"] + sorted((ROOT / "modules").rglob("SKILL.md"))
        self.assertEqual(len(skill_files), 19)
        for sf in skill_files:
            text = sf.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, f"Em dash found in {sf.relative_to(ROOT)}")
            match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
            self.assertIsNotNone(match, f"Missing YAML frontmatter in {sf}")
            fm = match.group(1)
            desc_m = re.search(r"^description:\s*(.+)$", fm, flags=re.MULTILINE)
            self.assertIsNotNone(desc_m, f"Missing description in {sf}")
            self.assertLessEqual(
                len(desc_m.group(1).strip()),
                280,
                f"Description > 280 chars in {sf.relative_to(ROOT)}",
            )
            lines = len(text.splitlines())
            limit = 200 if sf == ROOT / "SKILL.md" else 180
            self.assertLessEqual(lines, limit, f"{sf.relative_to(ROOT)} exceeds {limit} lines")

    def test_manifests_valid_json_and_version_synced(self) -> None:
        versions = []
        for rel in ("plugin.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "hooks/hooks.json"):
            data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
            if "version" in data:
                versions.append(data["version"])
            elif "plugins" in data:
                versions.append(data["plugins"][0]["version"])
        self.assertEqual(len(set(versions)), 1, f"Manifest version drift: {versions}")


class BrowserAuditKnownBadProofTests(unittest.TestCase):
    def test_browser_audit_catches_known_bad_and_passes_known_good(self) -> None:
        browser_script = ROOT / "scripts" / "browser_audit.mjs"
        self.assertTrue(browser_script.is_file())
        proc_good = subprocess.run(
            ["node", str(browser_script), "--dir", str(GOOD_DIR), "--format", "json", "--strict"],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc_good.returncode == 2 and "No Chrome, Chromium, or Edge" in proc_good.stderr:
            self.skipTest("No headless Chromium binary available in this environment")
        self.assertEqual(proc_good.returncode, 0, f"Known-good browser audit failed: {proc_good.stdout} {proc_good.stderr}")
        good_data = json.loads(proc_good.stdout)
        self.assertTrue(good_data["passed"])
        self.assertEqual(good_data["summary"]["error_count"], 0)

        proc_bad = subprocess.run(
            ["node", str(browser_script), "--dir", str(BAD_DIR), "--format", "json", "--strict"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_bad.returncode, 1, f"Known-bad browser audit unexpectedly passed: {proc_bad.stdout}")
        bad_data = json.loads(proc_bad.stdout)
        codes = {f["code"] for f in bad_data["findings"]}
        self.assertIn("BROKEN_IMAGE", codes)
        self.assertIn("MOBILE_TAP_TARGET", codes)


if __name__ == "__main__":
    unittest.main()
