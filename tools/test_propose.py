import copy
import json
import unittest
from pathlib import Path

from propose import proposal


class Gate(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(Path("evidence/run.json").read_text())

    def test_repeat(self):
        self.assertEqual(proposal(self.record), "")

    def test_new_revision(self):
        self.record["commits"][1] = "a" * 40
        patch = proposal(self.record)
        self.assertIn("+++ b/README.md", patch)
        self.assertIn("+++ b/evidence/run.json", patch)

    def test_reject(self):
        for key, field, value in [
            ("candidate", "test_bearish", "FAIL"),
            ("suite_sha256", "gold_probe.py", ""),
            ("document_exit_codes", "missing", [0, 0]),
            ("document_exit_codes", "clean", [2, 0]),
            ("commits", 2, "untrusted")]:
            bad = copy.deepcopy(self.record)
            bad[key][field] = value
            with self.assertRaises(ValueError):
                proposal(bad)


if __name__ == "__main__":
    unittest.main()
