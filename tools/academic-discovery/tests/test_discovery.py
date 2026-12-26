import copy
import csv
import json
from pathlib import Path
import tempfile
import unittest

from openpyxl import load_workbook
import discovery as d

ROOT = Path(__file__).resolve().parents[1]

def fixture(kind="phd"):
    return json.loads((ROOT / "fixtures" / f"{kind}.json").read_text())

class DiscoveryTests(unittest.TestCase):
    def test_all_types_and_unknown_deadline(self):
        for kind in d.TYPES:
            with self.subTest(kind=kind):
                result = d.prepare(fixture(kind))
                self.assertEqual(len(result["records"]), 1)
                self.assertEqual(result["records"][0]["deadline"], "unknown")

    def test_dates_and_invalid_url(self):
        row = fixture()
        row["records"][0]["deadline"] = "2026-02-30"
        with self.assertRaises(ValueError):
            d.prepare(row)
        row = fixture()
        row["records"][0]["official_url"] = "https://user:pass@example.invalid"
        with self.assertRaises(ValueError):
            d.prepare(row)

    def test_dedup_same_and_conflict(self):
        snap = fixture()
        extra = copy.deepcopy(snap["records"][0])
        extra["official_url"] += "?utm_source=fixture#fragment"
        snap["records"].append(extra)
        result = d.prepare(snap)
        self.assertEqual(len(result["records"]), 1)
        self.assertEqual(result["deduplication"]["duplicate_count"], 1)
        snap["records"][1]["title"] = "Contradictory fixture"
        result = d.prepare(snap)
        self.assertFalse(result["complete"])
        self.assertEqual(len(result["records"]), 0)
        self.assertEqual(len(result["deduplication"]["needs_review"]), 1)

    def test_url_collision(self):
        snap = fixture()
        row = copy.deepcopy(snap["records"][0])
        row["id"] += "-different"
        snap["records"].append(row)
        result = d.prepare(snap)
        self.assertFalse(result["complete"])
        self.assertEqual(len(result["deduplication"]["needs_review"]), 1)

    def test_compare_updates_notes_and_absence(self):
        prev = fixture()
        curr = copy.deepcopy(prev)
        curr["verified_on"] = "2026-01-02"
        curr["records"][0]["verified_on"] = "2026-01-02"
        curr["records"][0]["title"] = "Modified fictional title"
        curr["records"][0]["applicant_notes"] = "overwritten by discovery"
        report, baseline = d.compare(prev, curr)
        self.assertEqual(report["updated"][0]["changed_fields"], ["title"])
        self.assertEqual(baseline["records"][0]["applicant_notes"], "fictional note")
        curr["records"] = []
        report, baseline = d.compare(prev, curr)
        self.assertEqual(len(report["no_longer_verified"]), 1)
        self.assertIn("Absence", report["interpretation"])
        self.assertIsNotNone(baseline)
        report, baseline = d.compare(baseline, prev | {"verified_on": "2026-01-03"})
        self.assertEqual(len(report["new"]), 1)
        self.assertEqual(baseline["records"][0]["applicant_notes"], "fictional note")

    def test_partial_never_returns_baseline(self):
        old = fixture()
        current = copy.deepcopy(old)
        current["complete"] = False
        current["records"] = []
        report, baseline = d.compare(old, current)
        self.assertIsNone(baseline)
        self.assertEqual(len(report["not_observed_partial"]), 1)
        self.assertFalse(report["no_longer_verified"])
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            for name, data in [("old", old), ("current", current)]:
                (tmp / (name + ".json")).write_text(json.dumps(data))
            ret = d.main(["compare", str(tmp/"old.json"), str(tmp/"current.json"),
                          "--out", str(tmp/"report.json"), "--baseline-out", str(tmp/"baseline.json")])
            self.assertEqual(ret, 2)
            self.assertTrue((tmp/"report.json").exists())
            self.assertFalse((tmp/"baseline.json").exists())

    def test_scope_and_previous_validation(self):
        x, y = fixture(), fixture()
        y["scope"]["topic"] = "another"
        with self.assertRaises(ValueError):
            d.compare(x, y)
        x["complete"] = False
        with self.assertRaises(ValueError):
            d.compare(x, x)

    def test_scores_weights_and_evidence(self):
        evidence = {"research": 1, "academic": 1, "technical": 1}
        phd = d.score("phd", evidence, {"cv": "fictional"}, "eligible")
        postdoc = d.score("postdoc", {"research": 1, "doctoral": 1, "technical": 1}, {"cv": "fictional"}, "eligible")
        self.assertEqual(phd["coverage"], 75)
        self.assertEqual(postdoc["coverage"], 65)
        self.assertIsNone(phd["score"])
        self.assertEqual(phd["provisional_score"], 100)
        all_known = dict.fromkeys(d.WEIGHTS["postdoc"], 1)
        self.assertEqual(d.score("postdoc", all_known, "fictional", "unknown")["recommendation"], "eligibility_unconfirmed")
        self.assertEqual(d.score("postdoc", all_known, "fictional", "eligible")["recommendation"], "recommended")
        self.assertEqual(d.score("postdoc", all_known, "fictional", "ineligible")["recommendation"], "ineligible")
        with self.assertRaises(ValueError):
            d.score("phd", evidence, None, "eligible")
        self.assertEqual(d.score("phd", {}, None, "not_assessed")["recommendation"], "not_assessed")

    def test_exports_safe_and_private_by_default(self):
        snap = fixture()
        snap["records"][0]["title"] = "=1+2"
        snap["records"][0]["application_status"] = "private"
        with tempfile.TemporaryDirectory() as tmp:
            csvfile, xlsx = Path(tmp)/"data.csv", Path(tmp)/"data.xlsx"
            d.export(snap, csvfile)
            d.export(snap, xlsx)
            with csvfile.open(encoding="utf-8-sig") as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(rows[0]["title"], "'=1+2")
            self.assertNotIn("applicant_notes", rows[0])
            self.assertNotIn("application_status", rows[0])
            wb = load_workbook(xlsx)
            ws = wb["Records"]
            headers = [x.value for x in ws[1]]
            cell = ws.cell(2, headers.index("title")+1)
            self.assertEqual(cell.data_type, "s")
            self.assertEqual(cell.value, "'=1+2")
            self.assertNotIn("applicant_notes", headers)
            wb.close()
            with self.assertRaises(ValueError):
                d.export(snap, xlsx)

if __name__ == "__main__":
    unittest.main()
