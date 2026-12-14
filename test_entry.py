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
        self.assertTrue(1 <= len(main.RECIPE) <= 795)

    def test_described_notes_and_drop_math(self):
        for phrase in ["Sicilian orange", "bergamot", "May rose", "jasmine",
                       "lychee", "patchouli", "vetiver", "vanilla", "white musk"]:
            self.assertIn(phrase, main.RECIPE)
        lines = [l for l in main.RECIPE.splitlines()
                 if l.startswith(("Base:", "Heart:", "Top:"))]
        drops = sum(int(n) for l in lines for n in re.findall(r"\b(\d+) ", l))
        self.assertEqual(drops, 30)
        self.assertIn("30 drops (1.5 ml) oil = 15%", main.RECIPE)
        self.assertNotIn("add 1", main.RECIPE)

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
