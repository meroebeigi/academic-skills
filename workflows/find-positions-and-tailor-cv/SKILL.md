---
name: find-positions-and-tailor-cv
description: Find current PhD and postdoc openings, assess candidate alignment, eligibility, and skill gaps against each posting, and tailor a separate CV for applicant-selected positions.
---

# Find PhD or postdoc positions and tailor the CV

## Gather the search brief

Ask together for missing essentials. Obtain a readable CV or evidence-based profile, PhD or postdoc target (or both), research topics and methods, and a named target country or explicitly selected countries. The workflow focuses on Denmark, Finland, Norway, and Sweden. Start with one country by default, include other named countries when requested, and narrow broad or worldwide requests before searching. Ask whether funding, start date, work location, or other practical constraints are hard filters. Reuse supplied preferences. If the applicant already has postings, start with verification and assessment. Keep candidate files private and search using discipline, role, and method terms.

## Find and verify openings

Search the following sources for the selected countries and research topics:

- **PhD and postdoc vacancies:** [EURAXESS](https://euraxess.ec.europa.eu/jobs/search) and [Academic Positions](https://academicpositions.com/find-jobs).
- **PhD projects and vacancies:** [FindAPhD](https://www.findaphd.com/PhDs/) and [PhDScanner](https://www.phdscanner.com/).
- **PhD programmes and admissions leads:** [PhDportal](https://www.phdportal.com/). Treat programme listings as discovery leads, not proof of an advertised vacancy or funding; include them in the verified vacancy shortlist only if an official institution posting confirms a current opening that meets the search brief.
- **Norway:** additionally search [Jobbnorge](https://www.jobbnorge.no/en/available-jobs) when Norway is in scope.
- **Direct sources:** check relevant university, research institute, and lab careers or doctoral admissions pages for openings missed by the boards.

Search every applicable source with country, role level, discipline, and research-method filters or keywords. If a board's internal search is inaccessible, try a site-restricted web search (for example, `site:phdscanner.com PhD Denmark electrolysis`) when available. Record each source searched, the scope, and any access or coverage limits; distinguish confirmed zero matches from incomplete searches. Use the original institution's posting to check that applications are open, identify the deadline and time zone where stated, and verify application requirements and funding. Deduplicate by official URL or vacancy ID. Record the date checked. Mark rolling deadlines and unspecified details accordingly. List leads without a current official source separately. If browsing is unavailable, state what could be assessed from supplied posting text and which openings need verification.

## Assess fit and chances

For each role, compare the actual description with the candidate's evidence. Map important research topics, methods, responsibilities, and qualifications to specific candidate experience. Label each as direct overlap, transferable experience, missing evidence, or a confirmed gap. Distinguish mandatory eligibility criteria from preferred skills and report eligibility as seems met, needs verification, or does not meet, with the supporting reason. Explain which gaps could be addressed before applying and which requirements are fixed.

Assess how competitive the application appears from the available evidence with a qualitative rating of strong, plausible, stretch, or insufficient evidence. Explain the rating with the strongest overlap and the limiting requirement or gap. A confirmed mandatory eligibility gap makes the candidate ineligible regardless of research fit. Do not assign numerical odds or infer applicant-pool strength, interview chances, or selection decisions from the posting.

## Deliver the shortlist and tailor selected CVs

Return an Excel shortlist with titles, institutions, countries, funding when stated, deadlines, date checked, official links, eligibility, alignment evidence, gaps, and the qualitative assessment. Add a criteria-to-evidence sheet when a row cannot explain the assessment clearly. If Excel export is unavailable, return the sourced results as a table and report the export status.

Ask the applicant which postings to pursue unless they already selected them. For each selection, pass the master CV, official posting, and evidence assessment to `applications/tailor-resume`. Save a separate CV per role and preserve the master. Supply editable LaTeX and a compiled PDF where available, honoring the employer's required submission format. If the candidate starts without a master CV, use the master CV instructions and bundled LaTeX template in `tailor-resume`. Keep gaps and fit assessments in the shortlist or review notes. Deliver the artifacts for applicant review.

## Weekly runs with the Python tracker

Use the repository's [weekly tracker](../../tools/weekly-phd-vacancy-tracker/README.md) from a private local project when the applicant requests a recurring search. Confirm that the checkout, Python environment (with the tracker's requirements installed), master CV, and a persistent output directory are accessible in the scheduled context. Reuse the saved country, role level, topics, hard filters, and stopping condition. If scheduling is enabled, create a schedule only when requested.

1. **Codex exports the search.** Verify employer postings and export the complete current set of matching verified openings into a dated `.xlsx` snapshot. Write one row per listing to a sheet named `Vacancies` with columns `institution`, `vacancy_id`, `title`, `country`, `deadline`, `source`, and `url`. Use the employer's vacancy ID across copies and a consistent institution name. If the employer has no vacancy ID, use a stable identifier derived from its canonical posting URL and reuse it across runs. Keep deadlines as Excel dates or YYYY-MM-DD. Leave rolling, unspecified, or ambiguous deadlines unresolved so they surface for review. Set `source` to `employer` for direct listings or `board` for aggregator listings. Keep funding, verification dates, eligibility, and fit evidence in the dated shortlist or extra sheets.
2. **Python compares snapshots.** Use the last successful snapshot as the previous input and the new dated workbook as the current input. From the repository root, run `python tools/weekly-phd-vacancy-tracker/tracker.py <previous.xlsx> <current.xlsx> --out <dated-report.xlsx>` with actual paths. The first successful search establishes the baseline. Compare the full scoped set each week, including a header-only snapshot when a complete search confirms zero matches. If browsing or export is incomplete, report what failed and retain the prior baseline. If Python fails, report the error and keep the previous baseline available for retry. Retain dated snapshots and reports in the same private output directory.
3. **Codex reviews the report and tailors selected CVs.** Read **New**, **Changed**, **Needs review**, and **Not seen**. The tracker detects changes in title, country, and deadline. Check eligibility, funding, and open status against the employer posting and compare those fields with the prior Codex shortlist when available. Resolve flagged records before treating them as recommendations, and verify any disappearance before labelling a posting closed. Join the report rows back to the dated shortlist using institution and vacancy ID, assess fit and gaps, and share the updated shortlist and report. Tailor only applicant-selected postings or matches that satisfy an expressly authorized selection rule. Save one separate CV per selected posting and retain the master CV and prior drafts.

For an already selected posting, tailoring can proceed from the verified posting and CV even when a baseline is unavailable. If the tracker or CV is inaccessible, report the affected step and complete independent verification work. Keep CVs and applicant data out of the public repository.
