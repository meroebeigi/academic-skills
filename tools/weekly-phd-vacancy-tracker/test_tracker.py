from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from openpyxl import Workbook, load_workbook

from tracker import HEADERS, build_report, parse_deadline, read_snapshot

ROOT = Path(__file__).parent / "fixtures"


class TrackerTests(unittest.TestCase):
    def write_snapshot(self, path, rows):
        book = Workbook()
        sheet = book.active
        sheet.title = "Vacancies"
        sheet.append(HEADERS)
        for row in rows:
            sheet.append(row)
        book.save(path)
        book.close()

    def test_deadlines_accept_excel_dates_and_reject_ambiguous_dates(self):
        self.assertEqual(parse_deadline(date(2030, 3, 15)), date(2030, 3, 15))
        self.assertEqual(parse_deadline("2030-03-15"), date(2030, 3, 15))
        for value in ("03/04/30", "2030-02-31", ""):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_deadline(value)

    def test_demo_reports_new_changed_duplicate_and_review(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "report.xlsx"
            result = build_report(ROOT / "previous-week.xlsx", ROOT / "current-week.xlsx", output)
            self.assertEqual(result, (1, 1, 1))
            report = load_workbook(output, read_only=True)
            try:
                self.assertEqual(report["New"]["B2"].value, "PHD-03")
                self.assertEqual(report["New"]["D2"].value, "Sweden")
                self.assertEqual(report["Changed"]["C2"].value, "deadline")
                self.assertEqual(report["Changed"]["D2"].value.date(), date(2030, 3, 15))
                self.assertEqual(report["Changed"]["E2"].value.date(), date(2030, 3, 22))
                self.assertEqual(report["Needs review"]["D2"].value, "PHD-04")
                self.assertEqual(report["Not seen"]["B2"].value, "PHD-02")
                self.assertEqual(report["Summary"]["B9"].value, 1)
            finally:
                report.close()

    def test_conflicting_employer_entries_require_review(self):
        row = ("Example University", "PHD-9", "PhD in Ecology", "DK", "2030-03-15",
               "employer", "https://example.org/role")
        conflict = (*row[:4], "2030-03-22", *row[5:])
        with TemporaryDirectory() as directory:
            path = Path(directory) / "conflict.xlsx"
            self.write_snapshot(path, [row, conflict])
            records, issues, blocked, duplicates = read_snapshot(path, "Current")
            self.assertFalse(records)
            self.assertIn(("example university", "phd-9"), blocked)
            self.assertIn("Conflicting listings", issues[0][4])
            self.assertEqual(duplicates, 1)

    def test_published_demo_report_matches_regenerated_cells(self):
        demo = ROOT.parents[2] / "demo" / "weekly-phd-results"
        with TemporaryDirectory() as directory:
            generated = Path(directory) / "comparison.xlsx"
            result = build_report(demo / "week-01-export.xlsx", demo / "week-02-export.xlsx", generated)
            self.assertEqual(result, (1, 1, 1))

            expected = load_workbook(demo / "python-comparison.xlsx", read_only=True, data_only=True)
            actual = load_workbook(generated, read_only=True, data_only=True)
            try:
                self.assertEqual(actual.sheetnames, expected.sheetnames)
                for name in expected.sheetnames:
                    with self.subTest(sheet=name):
                        self.assertEqual(
                            list(actual[name].values),
                            list(expected[name].values),
                            f"Published demo report differs in {name}. Regenerate it before committing.",
                        )
            finally:
                actual.close()
                expected.close()

    def test_input_cannot_be_overwritten(self):
        previous = ROOT / "previous-week.xlsx"
        with self.assertRaisesRegex(ValueError, "different from both inputs"):
            build_report(previous, ROOT / "current-week.xlsx", previous)


if __name__ == "__main__":
    unittest.main()
