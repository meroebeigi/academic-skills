"""Compare two local PhD vacancy spreadsheets and write a reviewable Excel report."""
import argparse
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


HEADERS = ("institution", "vacancy_id", "title", "country", "deadline", "source", "url")
COUNTRIES = {
    "dk": "Denmark", "dnk": "Denmark", "danmark": "Denmark", "denmark": "Denmark",
    "fi": "Finland", "fin": "Finland", "suomi": "Finland", "finland": "Finland",
    "no": "Norway", "nor": "Norway", "norge": "Norway", "norway": "Norway",
    "se": "Sweden", "swe": "Sweden", "sverige": "Sweden", "sweden": "Sweden",
}


@dataclass(frozen=True)
class Vacancy:
    institution: str
    vacancy_id: str
    title: str
    country: str
    deadline: date
    source: str
    url: str

    @property
    def key(self):
        return self.institution.casefold(), self.vacancy_id.casefold()

    @property
    def facts(self):
        return self.title.casefold(), self.country.casefold(), self.deadline

    def cells(self):
        return (self.institution, self.vacancy_id, self.title, self.country,
                self.deadline, self.source, self.url)


def clean(value):
    return " ".join(str(value).split()) if value is not None else ""


def parse_deadline(value):
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    value = clean(value)
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("Deadline must be an Excel date or YYYY-MM-DD. Confirm ambiguous dates.")
    return date.fromisoformat(value)


def read_snapshot(path, label):
    groups = defaultdict(list)
    issues, blocked = [], set()
    workbook = load_workbook(path, read_only=True)
    try:
        if "Vacancies" not in workbook.sheetnames:
            raise ValueError(f"{path.name}: expected a Vacancies sheet")
        rows = workbook["Vacancies"].iter_rows(values_only=True)
        headers = [clean(cell).casefold() for cell in next(rows, ())]
        if any(headers.count(header) != 1 for header in HEADERS):
            raise ValueError(f"{path.name}: required columns must appear once: {', '.join(HEADERS)}")
        indexes = [headers.index(header) for header in HEADERS]
        for number, row in enumerate(rows, start=2):
            if not any(value is not None for value in row):
                continue
            values = [row[index] if index < len(row) else None for index in indexes]
            institution, vacancy_id, title, country, _, source, url = map(clean, values)
            key = (institution.casefold(), vacancy_id.casefold()) if institution and vacancy_id else None
            try:
                if not all((institution, vacancy_id, title, country, source, url)):
                    raise ValueError("Required vacancy field is blank.")
                if source.casefold() not in {"employer", "board"}:
                    raise ValueError("Source must be employer or board.")
                if not re.fullmatch(r"https?://[^\s]+", url, re.IGNORECASE):
                    raise ValueError("Source URL must start with http:// or https://.")
                deadline = parse_deadline(values[4])
            except ValueError as error:
                issues.append((label, number, institution, vacancy_id, str(error), url))
                if key:
                    blocked.add(key)
                continue
            item = Vacancy(institution, vacancy_id, title, COUNTRIES.get(country.casefold(), country),
                           deadline, source.casefold(), url)
            groups[item.key].append((number, item))
    finally:
        workbook.close()

    accepted, duplicates = {}, 0
    for key, candidates in groups.items():
        employers = [(number, item) for number, item in candidates if item.source == "employer"]
        preferred = employers or candidates
        duplicates += len(candidates) - 1
        number, selected = preferred[0]
        if any(item.facts != selected.facts for _, item in preferred[1:]):
            blocked.add(key)
            issues.append((label, number, selected.institution, selected.vacancy_id,
                           "Conflicting listings from sources of equal priority.", selected.url))
        elif key not in blocked:
            accepted[key] = selected
    return accepted, issues, blocked, duplicates


def build_report(previous_path, current_path, output_path):
    if output_path.resolve() in {previous_path.resolve(), current_path.resolve()}:
        raise ValueError("Choose an output path different from both inputs.")
    previous, old_issues, old_blocked, old_duplicates = read_snapshot(previous_path, "Previous")
    current, new_issues, new_blocked, new_duplicates = read_snapshot(current_path, "Current")
    blocked = old_blocked | new_blocked
    new, changed, not_seen = [], [], []
    for key, item in sorted(current.items()):
        if key in blocked:
            continue
        old = previous.get(key)
        if old is None:
            new.append(item.cells())
            continue
        for field in ("title", "country", "deadline"):
            before, after = getattr(old, field), getattr(item, field)
            comparable_before = before.casefold() if isinstance(before, str) else before
            comparable_after = after.casefold() if isinstance(after, str) else after
            if comparable_before != comparable_after:
                changed.append((item.institution, item.vacancy_id, field, before, after, item.url))
    for key in sorted(previous.keys() - current.keys() - blocked):
        not_seen.append(previous[key].cells())

    review = old_issues + new_issues
    workbook = Workbook()
    workbook.remove(workbook.active)
    sheets = [
        ("Summary", ("Metric", "Value"), [
            ("Previous input", previous_path.name), ("Current input", current_path.name),
            ("New vacancies", len(new)), ("Changed vacancies", len({(row[0], row[1]) for row in changed})),
            ("Rows requiring review", len(review)), ("Not seen this week", len(not_seen)),
            ("Previous duplicate rows", old_duplicates), ("Current duplicate rows", new_duplicates),
            ("Interpretation", "Not seen means absent from this snapshot. Confirm status with the employer."),
        ]),
        ("New", HEADERS, new),
        ("Changed", ("Institution", "Vacancy ID", "Field", "Previous", "Current", "Source URL"), changed),
        ("Needs review", ("Snapshot", "Excel row", "Institution", "Vacancy ID", "Reason", "Source URL"), review),
        ("Not seen", HEADERS, not_seen),
    ]
    for name, headers, rows in sheets:
        sheet = workbook.create_sheet(name)
        sheet.append(headers)
        for row in rows:
            sheet.append(row)
            for cell in sheet[sheet.max_row]:
                if isinstance(cell.value, str):
                    cell.data_type = "s"
                elif isinstance(cell.value, date):
                    cell.number_format = "yyyy-mm-dd"
                cell.alignment = Alignment(vertical="top", wrap_text=True)
            sheet.row_dimensions[sheet.max_row].height = 42
        for cell in sheet[1]:
            cell.fill = PatternFill("solid", fgColor="244665")
            cell.font = Font(bold=True, color="FFFFFF")
        for index in range(1, len(headers) + 1):
            sheet.column_dimensions[get_column_letter(index)].width = 28
        for index, header in enumerate(headers, 1):
            if header.lower() in {"value", "reason", "url", "source url"}:
                sheet.column_dimensions[get_column_letter(index)].width = 62
        sheet.freeze_panes = "A2"
        if rows:
            sheet.auto_filter.ref = sheet.dimensions

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=output_path.parent, suffix=".xlsx", delete=False) as temporary:
        temporary_path = Path(temporary.name)
    try:
        workbook.save(temporary_path)
        temporary_path.replace(output_path)
    finally:
        temporary_path.unlink(missing_ok=True)
        workbook.close()
    return len(new), len(changed), len(review)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path, help="Previous .xlsx snapshot")
    parser.add_argument("current", type=Path, help="Current .xlsx snapshot")
    parser.add_argument("--out", type=Path, required=True, help="Output .xlsx report")
    args = parser.parse_args()
    if any(path.suffix.lower() != ".xlsx" for path in (args.previous, args.current, args.out)):
        parser.error("Use .xlsx paths for snapshots and the report.")
    try:
        new, changes, review = build_report(args.previous, args.current, args.out)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Tracker error: {error}\n")
    print(f"{new} new vacancies, {changes} field changes, {review} review entries. Report: {args.out}")


if __name__ == "__main__":
    main()
