"""Checks run in CI: python3 -m unittest discover -s tests -v"""
import csv
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build  # noqa: E402

# hosts of states, their gazettes, regulators and central banks; a source outside this list fails the test
OFFICIAL = re.compile(r"(\.gov\.(bh|kw|om|qa|sa|ae)|\.(bh|kw|om|qa|sa|ae)|bahrainedb\.com|cbben\.thomsonreuters\.com|"
                      r"nbrproduserdata-ir\.s3\.eu-west-1\.amazonaws\.com|rulebook\.(sama\.gov\.sa|centralbank\.ae))$")
RANKING = re.compile(r"\b(best(?! practice)|better|worst|cheapest|most attractive|friendliest|winner|top pick)\b", re.I)


class Records(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.meta, cls.records = build.load()

    def test_valid(self):
        self.assertEqual(build.validate(self.meta, self.records), [])

    def test_generated_files_up_to_date(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "build.py"), "--check"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_six_countries_seven_topics(self):
        self.assertEqual(len(self.meta["countries"]), 6)
        self.assertEqual(len(self.meta["topics"]), 7)

    def test_countries_in_alphabetical_order(self):
        names = [c["name_en"] for c in self.meta["countries"]]
        self.assertEqual(names, sorted(names))

    def test_every_cell_once_and_sourced(self):
        for c in self.meta["countries"]:
            for t in self.meta["topics"]:
                live = [r for r in self.records if r["country"] == c["id"] and r["topic"] == t["id"]
                        and r["status"] != "replaced"]
                self.assertEqual(len(live), 1, "%s %s" % (c["id"], t["id"]))
                self.assertTrue(live[0]["sources"], live[0]["id"])
                self.assertRegex(live[0]["checked"], r"^\d{4}-\d{2}-\d{2}$")

    def test_sources_are_official_hosts(self):
        for r in self.records:
            for s in r["sources"]:
                host = re.match(r"https://([^/:]+)", s["url"]).group(1).lower()
                self.assertRegex(host, OFFICIAL, "%s: %s" % (r["id"], host))

    def test_no_ranking_words(self):
        for r in self.records:
            for k in ("headline_en", "summary_en", "conditions", "note"):
                self.assertIsNone(RANKING.search(r.get(k) or ""), "%s %s" % (r["id"], k))
        for name in ("README.md", "TABLE.md", "FACTS.md"):
            text = open(os.path.join(ROOT, name), encoding="utf-8").read()
            self.assertIsNone(RANKING.search(text), name)

    def test_says_not_advice(self):
        for name in ("README.md", "TABLE.md", "FACTS.md", "docs/index.html"):
            self.assertIn("not legal, tax or financial advice", open(os.path.join(ROOT, name), encoding="utf-8").read(), name)

    def test_arabic_everywhere(self):
        for r in self.records:
            self.assertRegex(r["summary_ar"], r"[\u0600-\u06FF]", r["id"])
            if r["status"] != "replaced":
                self.assertRegex(r["headline_ar"], r"[\u0600-\u06FF]", r["id"])
        self.assertIn("لم تتم مراجعته بعد", open(os.path.join(ROOT, "TABLE.ar.md"), encoding="utf-8").read())

    def test_csv_matches_records(self):
        rows = list(csv.DictReader(open(os.path.join(ROOT, "rules.csv"), encoding="utf-8")))
        self.assertEqual({r["id"] for r in rows}, {r["id"] for r in self.records})

    def test_page_data(self):
        text = open(os.path.join(ROOT, "docs", "data.js"), encoding="utf-8").read()
        data = json.loads(text[len("window.GULF="):].rstrip().rstrip(";"))
        self.assertEqual(len(data["records"]), len(self.records))

    def test_no_working_notes_in_public_text(self):
        bad = re.compile(r"\bTODO\b|\bTBC\b|\bFIXME\b|\bdraft\b", re.I)
        for r in self.records:
            self.assertIsNone(bad.search(json.dumps(r, ensure_ascii=False)), r["id"])


if __name__ == "__main__":
    unittest.main()
