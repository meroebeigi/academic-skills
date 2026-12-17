# Weekly PhD vacancy tracker

Compare two local Excel snapshots and generate a report for the next step of the PhD position workflow. The tracker uses Python and openpyxl. It runs locally on supplied files without network access or an API key.

## Run the demo

From this folder, with Python 3.10 or later:

```sh
python -m pip install -r requirements.txt
python tracker.py fixtures/previous-week.xlsx fixtures/current-week.xlsx --out weekly-report.xlsx
python -m unittest -v
```

[Previous week](fixtures/previous-week.xlsx) and [current week](fixtures/current-week.xlsx) are fictional inputs. Open the [example Excel report](fixtures/weekly-report.xlsx) to see the output. To regenerate the two fixtures, run `python make_demo_inputs.py`.

[See the complete weekly run](../../demo/weekly-phd-results/README.md), from the fictional master CV and both exports to the Python report and tailored CV.

## Before and after

| Before | After |
| --- | --- |
| `PHD-01` appears twice this week. Its employer listing says Denmark and March 22. Its job-board listing says DK and March 15. | The tracker keeps the employer record and shows the deadline change from March 15 to March 22. Denmark and DK normalize to the same country. |
| `PHD-03` appears for the first time, with country code SE. | The New tab lists the opening under Sweden. |
| `PHD-04` has the date `03/04/30`. | Needs review shows the source row so the applicant can confirm the deadline. |
| `PHD-02` appeared last week and is absent this week. | Not seen lists it for an employer-site check. |

## Input contract

Put one row per listing in a worksheet named `Vacancies` with these column headers:

```text
institution  vacancy_id  title  country  deadline  source  url
```

Use the employer’s vacancy ID on every copy of a posting. Records match on institution and vacancy ID after trimming and ignoring case. Use `employer` for direct listings and `board` for aggregator listings. Use Excel dates or YYYY-MM-DD. A conflict between equally preferred sources goes to Needs review. Rows with invalid inputs and a known vacancy ID are withheld from the comparison pending review.

## Use it in the weekly application workflow

Codex exports the full set of verified matches to a dated workbook with a `Vacancies` worksheet. Keep the first successful export as the baseline. For later weeks, Codex runs the tracker against the previous successful snapshot, then uses the report to review new openings, changes, and records needing review. It checks official postings before recommending roles and passes the selected posting and master CV to the tailoring skill.

Keep the snapshots, reports, and CV in a private folder that remains accessible across runs. See the [weekly setup and scheduling prompt](../../README.md#run-the-position-workflow-weekly) and the [workflow instructions](../../workflows/find-positions-and-tailor-cv/SKILL.md).

## What the tests cover

The tests reopen the generated Excel report and check the new opening, employer-preferred deadline change, ambiguous date, duplicate count, and missing listing. They also cover disagreements between employer records and protection against overwriting an input workbook.

GitHub Actions runs the test suite on pushes and pull requests targeting `main`. It regenerates the [published demo report](../../demo/weekly-phd-results/python-comparison.xlsx) from the two exported snapshots and compares worksheet names and cell values. The test ignores Excel file packaging metadata.
