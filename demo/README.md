# Academic application examples

The [sample briefs](application-briefs.md) provide the inputs for three exercises.

| Exercise | Result | What to check |
| --- | --- | --- |
| Compare tuition with a budget | [Master’s programme workbook](masters-finland.xlsx) | Change B3 in Candidate Profile & Brief and check the shortfall in Programs AJ2. The fictional applicant is considering one real Helsinki programme. Recheck the linked sources before applying. |
| Write a motivation letter | [Completed letter](motivation-letter.docx) | Compare POS-01 with the CV. The letter presents environmental DNA sampling as a training goal. |
| Prepare supervisor emails | [Word drafts](outreach-drafts.docx) | Compare SUP-01 with the two messages and source notes. No email was sent. |

## Run the offline tests

From the repository root with Python 3.12, run

```sh
python -m pip install -r tools/weekly-phd-vacancy-tracker/requirements.txt "pypdf>=5,<7"
python -m unittest discover -s tests -v
python -m unittest discover -s tools/weekly-phd-vacancy-tracker -v
```

The tests inspect package metadata, compare the example files and run the tracker with fictional weekly exports. They require no API keys. For a live evaluation, run the sample briefs in a fresh Codex session and review the generated files against the checks above. The offline suite cannot assess new model responses or changes to admissions pages.

## Alex Morgan’s fictional CV

Both workflows start with [Alex Morgan’s master CV (PDF)](alex-morgan-cv.pdf). Alex has an MSc in Marine Ecology and used R, QGIS, and field sampling to study seagrass recovery. The candidate, institutions, professor, posting, and source URLs are fictional examples.

## Find professors and prepare outreach

**Input:** Alex’s master CV, seagrass restoration as the research topic, Denmark as the target country, and a focused search. After reviewing the shortlist, Alex selects Dr. Robin Vale and asks whether the lab is accepting PhD students.

- [Supervisor shortlist (Excel)](supervisor-shortlist.xlsx) shows the candidate row, research connection, sample profile and contact fields, and university coverage.
- [Outreach drafts](outreach-drafts.md) show one personalized initial email and one conditional follow-up. The follow-up is for use only if the initial message was sent and received no reply.

## Find PhD positions and tailor the CV

**Input:** Alex’s master CV and a search for funded PhD positions in coastal ecology in Denmark. Alex selects the fictional *PhD in Coastal Habitat Recovery* from the shortlist.

- [Position shortlist and fit assessment (Excel)](position-shortlist.xlsx) show the deadline, funding, eligibility, and comparison with Alex’s CV. The MSc and R experience directly match required criteria, QGIS is transferable, and the CV contains no evidence for preferred eDNA experience.
- [CV tailored to the PhD posting (PDF)](tailored-alex-morgan-cv.pdf) leads with the seagrass thesis and brings R modelling and field sampling forward. Compare it with the master CV to see the change in emphasis.

## Python vacancy tracker

[Open the end-to-end weekly demo](weekly-phd-results/README.md) to see both Excel exports, the Python report, and the final tailored CV.


[Back to the workflow guide](../README.md#workflows)
