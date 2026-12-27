import json
from pathlib import Path
import tempfile
import unittest

from dashboard import build
from coin import DATA, run


class DashboardTest(unittest.TestCase):
    def test_bundled_dashboard(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp)/"output.html"
            build(report)
            html = report.read_text(encoding="utf8")
            self.assertEqual(html, (DATA.parent/"COIN.html").read_text(encoding="utf8"))
            data = json.JSONDecoder().raw_decode(html.split("const data=",1)[1])[0]
            self.assertEqual(sum(map(len,data.values())),18)
            self.assertIn("HAMZA",html)

    def test_traces(self):
        for name in ("figure3", "star", "karate"):
            actual = run(DATA/f"{name}.csv", DATA/"karate_labels.csv" if name=="karate" else None)
            expected = DATA.parent/"reference_results"/f"{name}.json"
            self.assertEqual(actual,json.loads(expected.read_text(encoding="utf8")))
