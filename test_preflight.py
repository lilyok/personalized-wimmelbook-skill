"""Run offline tests with synthetic images only."""

import csv
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from preflight import FIELDS, check, expected_slots


class PreflightTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.manifest = self.folder / "book.csv"
        self.slots = ["wrap", "opening", "1", "2", "closing"]
        self.rows = []
        for i, slot in enumerate(self.slots):
            name = f"{slot}.png"
            Image.new("RGB", (16, 20), (i * 40, 60, 90)).save(self.folder / name)
            self.rows.append([slot, name, 16, 20, "approved"])

    def run_check(self):
        with self.manifest.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(FIELDS)
            writer.writerows(self.rows)
        return check(self.manifest, self.slots)

    def test_cover_and_endpapers(self):
        self.assertEqual(expected_slots(2, "wrap", True, True), self.slots)
        self.assertEqual(expected_slots(2, "separate", False, False), ["front", "1", "2", "back"])
        self.assertEqual(expected_slots(2, "none", False, False), ["1", "2"])
        self.assertEqual(self.run_check(), [])

    def test_sequence(self):
        self.rows[2], self.rows[3] = self.rows[3], self.rows[2]
        self.assertTrue(self.run_check())
        self.rows.pop()
        self.rows[2], self.rows[3] = self.rows[3], self.rows[2]
        self.assertTrue(self.run_check())

    def test_duplicate_bytes_under_different_names(self):
        (self.folder / "2.png").write_bytes((self.folder / "1.png").read_bytes())
        self.assertTrue(self.run_check())

    def test_draft_wrong_dimensions_and_missing_file(self):
        self.rows[0][-1] = "draft"
        self.rows[1][2] = 30
        self.rows[2][1] = "absent.png"
        self.assertEqual(len(self.run_check()), 3)

    def test_unreadable_image_and_outside_path(self):
        (self.folder / "2.png").write_bytes(b"broken")
        self.rows[2][1] = "../outside.png"
        self.assertEqual(len(self.run_check()), 2)


if __name__ == "__main__":
    unittest.main()
