"""Run with python tests/test_score_audit.py; no external dependencies."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from score_audit import DIMENSIONS, score_audit


def sample():
    return {
        category: {name: {"rating": 2, "evidence": "Example test observation"} for name in names}
        for category, names in DIMENSIONS.items()
    }


class AuditTests(unittest.TestCase):
    def test_complete(self):
        scores = score_audit(sample())
        self.assertEqual(scores["ui"]["score_out_of_10"], 10)
        self.assertEqual(scores["ui"]["status"], "complete")

    def test_zero_is_failure_not_unknown(self):
        data = sample()
        data["functionality"]["core"]["rating"] = 0
        self.assertEqual(score_audit(data)["functionality"]["score_out_of_10"], 8)

    def test_partial(self):
        data = sample()
        data["ui"]["states"]["rating"] = None
        data["ui"]["layout"]["rating"] = 1
        result = score_audit(data)["ui"]
        self.assertEqual(result["status"], "provisional")
        self.assertEqual(result["score_out_of_10"], 8.8)
        self.assertEqual(result["tested_dimensions"], 4)

    def test_insufficient_evidence(self):
        data = sample()
        for key in ("core", "errors", "persistence"):
            data["functionality"][key]["rating"] = None
        self.assertIsNone(score_audit(data)["functionality"]["score_out_of_10"])

    def test_false_not_rating(self):
        data = sample()
        data["ui"]["layout"]["rating"] = False
        with self.assertRaises(ValueError):
            score_audit(data)

    def test_blank_evidence_rejected(self):
        data = sample()
        data["ui"]["layout"]["evidence"] = " "
        with self.assertRaises(ValueError):
            score_audit(data)

    def test_missing_category_rejected(self):
        data = sample()
        del data["ux"]
        with self.assertRaises(ValueError):
            score_audit(data)

    def test_command_line(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "ratings.json"
            path.write_text(json.dumps(sample()), encoding="utf-8-sig")
            command = [sys.executable, str(SCRIPTS / "score_audit.py"), str(path)]
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(result.stdout)["ux"]["score_out_of_10"], 10)
            path.write_text("{}", encoding="utf-8")
            invalid = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(invalid.returncode, 2)
            self.assertIn("Invalid audit", invalid.stderr)


if __name__ == "__main__":
    unittest.main()
