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

    def test_sources_are_official_hosts_or_marked(self):
        for r in self.records:
            for s in r["sources"]:
                host = re.match(r"https://([^/:]+)", s["url"]).group(1).lower()
                if s.get("official", True):
                    self.assertRegex(host, OFFICIAL, "%s: %s" % (r["id"], host))

    def test_reprints_are_marked_and_backed(self):
        """A reprint is never the only source, and a cell that uses one is never of high confidence."""
        for r in self.records:
            reprints = [s for s in r["sources"] if not s.get("official", True)]
            if reprints:
                self.assertLess(len(reprints), len(r["sources"]), r["id"])
                self.assertNotEqual(r["confidence"], "high", r["id"])
        text = open(os.path.join(ROOT, "SOURCES.md"), encoding="utf-8").read()
        self.assertIn("reprint, not the official copy", text)

    def test_every_cell_gives_an_answer(self):
        """No headline or summary says that a rule was not found, not read or sits behind a login."""
        bad_en = re.compile(r"\bfound\b|\bnot read\b|could not|\blogin\b|\bunknown\b|not stated|minimum value stated", re.I)
        bad_ar = re.compile(r"يُ?عثر|لم نجد|لم تُ?وجد|تسجيل دخول|لم تُ?قرأ")
        for r in self.records:
            self.assertNotEqual(r["status"], "gap", r["id"])
            for k in ("headline_en", "summary_en"):
                self.assertIsNone(bad_en.search(r.get(k) or ""), "%s %s" % (r["id"], k))
            for k in ("headline_ar", "summary_ar"):
                self.assertIsNone(bad_ar.search(r.get(k) or ""), "%s %s" % (r["id"], k))

    def test_facts_corrected_in_1_1_0(self):
        rec = {r["id"]: r for r in self.records}
        for act in ("74 of 1979", "7 of 2025", "195 of 2025"):
            self.assertIn(act, rec["kw.own.foreigners"]["law"])
        self.assertIn("2249 of 2025", rec["kw.residence.property"]["law"])
        self.assertEqual(rec["kw.tax.holding"]["value"]["vacant_land_fee"]["area_threshold_sqm"], 1500)
        self.assertEqual(rec["sa.fee.purchase"]["value"]["ownership_transfer_sar"], 1600)
        self.assertTrue(all(s.get("official", True) for s in rec["sa.fee.purchase"]["sources"]))  # REGA's own portal
        self.assertIsNotNone(rec["sa.own.foreigners.was"]["value"]["old_rules"])
        self.assertIn("by inheritance", rec["sa.own.foreigners.was"]["summary_en"])  # Article 5, as in the Arabic
        self.assertIn("بالميراث", rec["sa.own.foreigners.was"]["summary_ar"])
        self.assertIn("81/2026", rec["om.own.foreigners"]["law"])
        ae = rec["ae.mortgage.non_resident"]["headline_en"]  # 80% is for expatriates, not for non-residents
        self.assertIn("No band for non-residents", ae)
        readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        changed = readme.split("## Changed in 2025 and 2026")[1].split("\n## ")[0]
        for c in self.meta["countries"]:
            self.assertIn("**%s**" % c["name_en"], changed)
        self.assertNotRegex(readme, r"Saudi Arabia opened")

    def test_faq_repeats_the_records(self):
        rec = {r["id"]: r for r in self.records}
        readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        for topic in ("own.foreigners", "residence.property", "fee.purchase", "tax.purchase"):
            for c in self.meta["countries"]:
                self.assertIn(rec[c["code"] + "." + topic]["summary_en"], readme, topic)

    def test_no_date_in_the_picture(self):
        for name in ("gulf-property-rules.svg", "gulf-property-rules-dark.svg"):
            text = open(os.path.join(ROOT, "figures", name), encoding="utf-8").read()
            self.assertNotRegex(text, r"read \d|December 20\d\d", name)

    def test_no_ranking_words(self):
        for r in self.records:
            for k in ("headline_en", "summary_en", "conditions", "note"):
                self.assertIsNone(RANKING.search(r.get(k) or ""), "%s %s" % (r["id"], k))
        for name in ("README.md", "TABLE.md", "FACTS.md"):
            text = open(os.path.join(ROOT, name), encoding="utf-8").read()
            text = re.sub(r"(?ms)^## About Taza\n.*?(?=^## )", "", text)  # the company block is not about the countries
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
        bad = re.compile(r"\bTODO\b|\bTBC\b|\bFIXME\b", re.I)
        for r in self.records:
            self.assertIsNone(bad.search(json.dumps(r, ensure_ascii=False)), r["id"])


if __name__ == "__main__":
    unittest.main()
