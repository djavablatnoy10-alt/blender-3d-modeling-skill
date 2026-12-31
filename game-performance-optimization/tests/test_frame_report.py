"""Run from any directory: python path/to/test_frame_report.py"""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "frame_report.py"


class FrameReportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def capture(self, filename, values, header="frame_ms"):
        path = self.root / filename
        with path.open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow([header, "extra"])
            writer.writerows([[value, "ignored"] for value in values])
        return path

    def run_report(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *map(str, args)],
            capture_output=True, text=True, timeout=10
        )

    def test_comparison(self):
        before = self.capture("before.csv", [10] * 18 + [40, 100])
        after = self.capture("after.csv", [20] * 20)
        result = self.run_report(before, after, "--target-fps", 30)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["before"]["p95_ms"], 40)
        self.assertEqual(data["before"]["p99_ms"], 100)
        self.assertAlmostEqual(data["before"]["average_fps"], 1000 / 16)
        self.assertEqual(data["before"]["frames_over_budget"], 2)
        self.assertEqual(data["before"]["frames_over_stall_threshold"], 1)
        self.assertEqual(data["after_minus_before"]["p99_ms"], -80)

    def test_exact_boundary(self):
        path = self.capture("boundary.csv", [20, 25, 26])
        result = self.run_report(path, "--target-fps", 40, "--stall-ms", 25)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)["before"]
        self.assertEqual(data["frames_over_budget"], 1)
        self.assertEqual(data["frames_over_stall_threshold"], 1)
        self.assertEqual(data["median_ms"], 25)

    def test_invalid_rows_and_empty(self):
        for index, values in enumerate(([0], [-1], ["NaN"], ["inf"], [""], ["abc"], [])):
            with self.subTest(values=values):
                result = self.run_report(self.capture(f"bad{index}.csv", values))
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("frame_report:", result.stderr)

    def test_invalid_header_and_target(self):
        wrong = self.capture("fps.csv", [60], "fps")
        self.assertNotEqual(self.run_report(wrong).returncode, 0)
        good = self.capture("good.csv", [20])
        self.assertNotEqual(self.run_report(good, "--target-fps", 0).returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
