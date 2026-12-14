import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

NOTES = ["orange", "bergamot", "rose", "jasmine", "lychee",
         "patchouli", "vetiver", "vanilla", "white musk"]


def run(out):
    env = dict(os.environ, ENTRY_OUTPUT=str(out))
    subprocess.run([sys.executable, "main.py"], check=True, env=env,
                   cwd=Path(__file__).parent, capture_output=True)
    return out.read_bytes()


class EntryTest(unittest.TestCase):
    def test_length(self):
        self.assertTrue(1 <= len(main.RECIPE) <= 800)

    def test_notes_and_quantities(self):
        low = main.RECIPE.lower()
        for note in NOTES:
            self.assertRegex(low, r"\d+ [a-z -]*" + note)
        self.assertIn("8.5 ml", main.RECIPE)
        self.assertGreaterEqual(len(re.findall(r"^\d\. ", main.RECIPE, re.M)), 5)

    def test_deterministic_output(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = run(Path(d) / "a.txt"), run(Path(d) / "b.txt")
        self.assertEqual(a, b)
        text = a.decode("utf-8")
        self.assertEqual(text, main.RECIPE + "\n")
        self.assertTrue(1 <= len(text) <= 800)


if __name__ == "__main__":
    unittest.main()
