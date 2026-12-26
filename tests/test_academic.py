"""Offline checks for seven skills, four workflows and the legacy weekly CLI."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile

from openpyxl import load_workbook
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "demo"
WEEK = DEMO / "weekly-phd-results"


def word(name):
    with ZipFile(DEMO / name) as archive:
        root = ElementTree.fromstring(archive.read("word/document.xml"))
    return " ".join(node.text or "" for node in root.findall(".//{*}t"))


def pdf(path):
    return " ".join(page.extract_text() for page in PdfReader(path).pages)


class AcademicTests(unittest.TestCase):
    def test_packages(self):
        names = {"tailor-resume", "write-motivation-letter", "find-academic-supervisors",
                 "find-masters-programs", "find-phd-positions", "find-postdoc-positions", "draft-phd-supervisor-emails",
                 "academic-application-workflow", "find-positions-and-tailor-cv",
                 "find-masters-and-prepare-application", "find-postdocs-and-prepare-application"}
        files = list(ROOT.glob("skills/*/*/SKILL.md")) + list(ROOT.glob("workflows/*/SKILL.md"))
        self.assertEqual({f.parent.name for f in files}, names)
        for f in files:
            meta = f.read_text(encoding="utf-8").split("---", 2)[1]
            self.assertIn("name: " + f.parent.name, meta)
            self.assertIn("description:", meta)

    def test_position_search_sources(self):
        workflow = (ROOT / "workflows/find-positions-and-tailor-cv/SKILL.md").read_text(
            encoding="utf-8")
        skill_path = "skills/discovery/find-phd-positions/SKILL.md"
        skill = (ROOT / skill_path).read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        skill_index = (ROOT / "skills/README.md").read_text(encoding="utf-8")
        self.assertIn("find-phd-positions", workflow)
        self.assertIn(skill_path, workflow)
        self.assertIn(skill_path, readme)
        self.assertIn("discovery/find-phd-positions/SKILL.md", skill_index)
        sources = (ROOT / skill_path).parent / "references/search-sources.md"
        self.assertIn("references/search-sources.md", skill)
        source_text = sources.read_text(encoding="utf-8")
        for domain in ("euraxess.ec.europa.eu", "academicpositions.com", "findaphd.com",
                       "phdscanner.com", "phdportal.com"):
            with self.subTest(domain=domain):
                self.assertIn(domain, skill + "\n" + source_text)
                self.assertIn(domain, source_text)
                self.assertIn(domain, readme)

    def test_masters(self):
        w = load_workbook(DEMO / "masters-finland.xlsx", data_only=True)
        self.assertEqual(w.sheetnames, ["Programs", "University Coverage", "Candidate Profile & Brief"])
        s, coverage, brief = w.worksheets
        self.assertEqual(s["B2"].value, coverage["J2"].value)
        self.assertEqual(s["T2"].value.date().isoformat(), "2027-01-19")
        self.assertEqual(s["X2"].value - brief["B3"].value, 3000)
        self.assertEqual(s["AJ2"].value, 3000)
        self.assertEqual(s["AB2"].value, "Over budget")
        self.assertIn("transcript", s["AI2"].value)
        for col in ("G", "P", "S", "V", "Z", "AG"):
            self.assertTrue(s[col+"2"].value.startswith("https://www.helsinki.fi/"))

    def test_supervisor_to_outreach(self):
        s = load_workbook(DEMO / "supervisor-shortlist.xlsx")["Candidates"]
        draft = word("outreach-drafts.docx")
        for cell in ("A2", "B2", "C4", "D4"):
            self.assertIn(s[cell].value, draft)
        md = (DEMO / "outreach-drafts.md").read_text(encoding="utf-8")
        for section in md.split("## ")[1:]:
            self.assertIn(" ".join(section.split()), " ".join(draft.split()))
        self.assertIn("received no reply", draft)

    def test_position_to_letter(self):
        s = load_workbook(DEMO / "position-shortlist.xlsx")["Positions"]
        letter = word("motivation-letter.docx")
        for phrase in (s["A2"].value, s["B2"].value, "Alex Morgan", "seagrass",
                       "welcome training in environmental DNA"):
            self.assertIn(phrase, letter)
        self.assertLessEqual(len(letter.split()), 250)

    def test_position_to_cv(self):
        w = load_workbook(DEMO / "position-shortlist.xlsx")
        self.assertIn("Selected for tailoring", w["Positions"]["D6"].value)
        original = pdf(DEMO / "alex-morgan-cv.pdf")
        tailored = pdf(DEMO / "tailored-alex-morgan-cv.pdf")
        self.assertNotEqual(original, tailored)
        for term in ("Alex Morgan", "QGIS", "seagrass"):
            for cv in (original, tailored):
                self.assertIn(term.lower(), cv.lower())
        self.assertNotIn("edna", tailored.lower())

    def test_weekly_handoff(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "report.xlsx"
            subprocess.run([sys.executable, ROOT / "tools/weekly-phd-vacancy-tracker/tracker.py",
                            WEEK / "week-01-export.xlsx", WEEK / "week-02-export.xlsx",
                            "--out", out], check=True)
            generated = load_workbook(out)
            published = load_workbook(WEEK / "python-comparison.xlsx")
            for name in ("New", "Changed", "Needs review", "Not seen"):
                self.assertEqual(list(generated[name].values), list(published[name].values))
            self.assertEqual(generated["New"]["B2"].value, "PHD-03")
            self.assertIn("PHD-03", (WEEK / "alex-morgan-phd-03.tex").read_text(encoding="utf-8"))
            cv = pdf(WEEK / "alex-morgan-phd-03.pdf").lower()
            self.assertIn("seagrass", cv)
            self.assertNotIn("edna", cv)
