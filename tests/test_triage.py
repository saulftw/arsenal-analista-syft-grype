"""Tests de la regla de priorización de triage.py.  Ejecutar: python3 -m unittest discover -s tests"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import triage  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "grype-sample.json"


def load():
    fs = triage.parse(FIXTURE)
    for f in fs:
        triage.prioritize(f, 0.10)
    return {f.vuln: f for f in fs}, fs


class TestTriage(unittest.TestCase):
    def test_kev_is_p1(self):
        by_id, _ = load()
        self.assertEqual(by_id["CVE-2021-44228"].priority, "P1")
        self.assertTrue(by_id["CVE-2021-44228"].kev)

    def test_epss_from_related_cve(self):
        by_id, _ = load()
        f = by_id["GHSA-8q59-q68h-6hv4"]
        self.assertAlmostEqual(f.epss, 0.02)
        self.assertEqual(f.priority, "P2")  # Critical con fix, EPSS < 10 %
        self.assertIn("CVE-2020-14343", f.aliases)

    def test_high_without_fix_is_p3(self):
        by_id, _ = load()
        self.assertEqual(by_id["CVE-2099-0001"].priority, "P3")

    def test_high_epss_medium_is_p1_and_low_confidence(self):
        by_id, _ = load()
        f = by_id["CVE-2099-0002"]
        self.assertEqual(f.priority, "P1")
        self.assertTrue(f.low_confidence)

    def test_dedupe_merges_locations(self):
        by_id, fs = load()
        self.assertEqual(len(fs), 8)
        self.assertEqual(sorted(by_id["CVE-2099-0003"].locations), ["/a", "/b"])
        self.assertEqual(by_id["CVE-2099-0003"].priority, "P3")

    def test_negligible_high_epss_is_p4(self):
        by_id, _ = load()
        self.assertEqual(by_id["CVE-2011-3389"].priority, "P4")

    def test_high_epss_without_fix_is_p3(self):
        by_id, _ = load()
        self.assertEqual(by_id["CVE-2099-0005"].priority, "P3")

    def test_diff_ignores_version(self):
        data = json.loads(FIXTURE.read_text())
        for m in data["matches"]:
            if m["artifact"]["name"] == "PyYAML":
                m["artifact"]["version"] = "5.3.1"
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tmp:
            json.dump(data, tmp)
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "triage.py"), tmp.name, "--diff", str(FIXTURE)],
                           capture_output=True, text=True)
        self.assertIn("Corregidos: 0 · Nuevos: 0 · Persisten: 8", r.stdout)

    def test_low_is_p4(self):
        by_id, _ = load()
        self.assertEqual(by_id["CVE-2099-0004"].priority, "P4")

    def test_gate_exit_codes(self):
        script = str(ROOT / "scripts" / "triage.py")
        r = subprocess.run([sys.executable, script, str(FIXTURE), "--gate"], capture_output=True)
        self.assertEqual(r.returncode, 1)
        r = subprocess.run([sys.executable, script, str(FIXTURE), "--gate", "--gate-on", "P0"], capture_output=True)
        self.assertEqual(r.returncode, 0)

    def test_diff(self):
        data = json.loads(FIXTURE.read_text())
        data["matches"] = [m for m in data["matches"] if m["vulnerability"]["id"] != "CVE-2021-44228"]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tmp:
            json.dump(data, tmp)
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "triage.py"), tmp.name, "--diff", str(FIXTURE)],
                           capture_output=True, text=True)
        self.assertIn("Corregidos: 1 · Nuevos: 0 · Persisten: 7", r.stdout)


if __name__ == "__main__":
    unittest.main()
