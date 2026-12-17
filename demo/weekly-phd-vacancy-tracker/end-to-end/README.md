# End-to-end weekly PhD workflow demo

This run uses [Alex Morgan's fictional master CV](../../alex-morgan-cv.pdf) and two weeks of fictional vacancies in Denmark and Sweden. The postings and institutions are demo data. The Excel exports, Python comparison, and LaTeX compilation were run for this example.

| Stage | What happened | Artifact |
| --- | --- | --- |
| 1. Codex exported the baseline | Week 1 contained two funded coastal ecology PhD openings. | [Week 1 Excel export](week-01-export.xlsx) |
| 2. Codex exported the next search | Week 2 included a duplicate board listing with a stale deadline, a new opening, and an ambiguous date. | [Week 2 Excel export](week-02-export.xlsx) |
| 3. Python compared the exports | The tracker kept the employer deadline, found one new opening and one changed deadline, flagged one ambiguous date, and marked one previous opening as absent from the current snapshot. | [Python comparison report](python-comparison.xlsx) |
| 4. Codex assessed and tailored | The demo selects `PHD-03`, the new role that meets the fictional posting's mandatory criteria. The tailored CV leads with seagrass restoration, R modelling, and field sampling. | [Tailored CV PDF](alex-morgan-phd-03.pdf) · [LaTeX source](alex-morgan-phd-03.tex) |

## What Python found

| ID | Tab | Result |
| --- | --- | --- |
| `PHD-03` | New | PhD in Seagrass Ecology in Sweden, due April 4, 2030. |
| `PHD-01` | Changed | The employer extended the deadline from March 15 to March 22, 2030. The board copy still showed March 15. |
| `PHD-04` | Needs review | The deadline `03/04/30` needs confirmation. |
| `PHD-02` | Not seen | The opening was absent from Week 2. Its status would need an employer check in a live run. |

## Why the CV changed

The fictional `PHD-03` posting calls for an MSc in ecology or a related field, quantitative analysis in R, and coastal field sampling. Habitat mapping and eDNA experience are preferred. Alex's Marine Ecology MSc, mixed-effects modelling, and sediment and vegetation surveys match the required criteria. QGIS mapping is additional relevant evidence. The source CV provides no evidence of eDNA experience, so that gap stays in the review notes.

## Reproduce the comparison

From the repository root, install the [tracker requirements](../requirements.txt) and run:

```sh
python demo/weekly-phd-vacancy-tracker/tracker.py demo/weekly-phd-vacancy-tracker/end-to-end/week-01-export.xlsx demo/weekly-phd-vacancy-tracker/end-to-end/week-02-export.xlsx --out weekly-comparison.xlsx
```

To rebuild the tailored CV, put its LaTeX source beside the [bundled class file](../../../skills/applications/tailor-resume/assets/cvhari.cls) and run `tectonic --untrusted alex-morgan-phd-03.tex` in that directory.
