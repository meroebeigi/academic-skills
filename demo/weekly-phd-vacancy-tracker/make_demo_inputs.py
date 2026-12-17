from pathlib import Path
from openpyxl import Workbook
from tracker import HEADERS

ROOT = Path(__file__).parent / "fixtures"
ROOT.mkdir(exist_ok=True)
UNIVERSITY = "Baltic Coast University"
BASE = "https://example.org/demo/"
previous = [
    (UNIVERSITY, "PHD-01", "PhD in Coastal Habitat Recovery", "DK", "2030-03-15", "employer", BASE + "phd-01"),
    (UNIVERSITY, "PHD-02", "PhD in Marine Monitoring", "Denmark", "2030-03-12", "employer", BASE + "phd-02"),
]
current = [
    (UNIVERSITY, "PHD-01", "PhD in Coastal Habitat Recovery", "Denmark", "2030-03-22", "employer", BASE + "phd-01"),
    (UNIVERSITY, "PHD-01", "PhD in Coastal Habitat Recovery", "DK", "2030-03-15", "board", BASE + "board-phd-01"),
    ("North Coast University", "PHD-03", "PhD in Seagrass Ecology", "SE", "2030-04-04", "employer", BASE + "phd-03"),
    ("North Coast University", "PHD-04", "PhD in Coastal Mapping", "Sweden", "03/04/30", "employer", BASE + "phd-04"),
]
for filename, records in (("previous-week.xlsx", previous), ("current-week.xlsx", current)):
    book = Workbook()
    sheet = book.active
    sheet.title = "Vacancies"
    sheet.append(HEADERS)
    for record in records:
        sheet.append(record)
    for column in "ABCDEFG":
        sheet.column_dimensions[column].width = 34
    sheet.freeze_panes = "A2"
    book.save(ROOT / filename)
    book.close()
