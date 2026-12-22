import json
from pathlib import Path
import unittest

import seasonal as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_duration(self):
        a = model.analyze(self.sample)["Jan"]["daily_density"]["West"]
        self.sample["windows"]["Jan"]["days"] *= 2
        b = model.analyze(self.sample)["Jan"]["daily_density"]["West"]
        self.assertAlmostEqual(a,2*b)

    def test_empty(self):
        self.sample["windows"]["Jun"]["points"] = []
        self.assertEqual(model.analyze(self.sample)["Jun"]["peak_centers"],[])


if __name__ == "__main__":
    unittest.main()
