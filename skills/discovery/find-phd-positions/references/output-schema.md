# PhD discovery reporting contract

Produce an English Excel workbook and one CSV per relevant tabular data sheet. Maintain structured JSON intermediate records so later automation can validate and reproduce exports. This document defines the reporting contract; it does not assert that a full exporter or weekly tracker integration already exists.

## Workbook

Name the workbook `PhD_Opportunities_CandidateName_YYYY-MM-DD.xlsx`, using Anonymous if no candidate name is supplied. Add `_partial` for explicitly incomplete deliverables. Keep unnecessary personal data out of filenames and records; use Anonymous when preferred by the candidate.

Use stable `vacancy_key` values across all vacancy-level sheets. Construct them from institution-scoped official vacancy IDs or canonical official URLs, using title/institution only after resolving ambiguous matches.

| Sheet | Purpose and core fields |
| --- | --- |
| Summary Dashboard | Search scope and date, verified count, recommendation count, provisional/ineligible/unverified counts where relevant, upcoming deadlines, funding distribution, and coverage summary. |
| PhD Positions | vacancy_key, official vacancy ID, title, institution, country, city/location, research area, project summary, official vacancy URL, application URL, verification date, deadline/time zone, start, duration, funding mechanism and coverage, eligibility status, definitive fit score, evidence coverage, assessment status, recommendation, application status, submission date, notes. In search-only mode omit personalized scoring and eligibility. |
| Candidate Profile | Evidence-based summary of bachelor/master degrees, status, academic preparation, research experience, technical methods, publications and stated interests; only when assessed. |
| Match Analysis | vacancy_key, category, weight, alignment (0–1 or blank), candidate evidence, official criterion, source URL, rationale, gap/unknown, coverage, definitive score or explicitly labeled provisional score, eligibility limitation and assessment status. Separate provisional assessments from definitive matches using the assessment status and filters. |
| Funding Analysis | vacancy_key, funding mechanism, coverage, gross salary/stipend/award amount, currency, payment basis, tuition, benefits, duration, restrictions/conditions, source URL, verification date. |
| Application Requirements | vacancy_key, requirement, mandatory/preferred status, official rule, candidate evidence when requested, assessment status, document checklist, source URL, verification date. |
| Supervisors | vacancy_key, published supervisor name, exact professional title, institution/group, verified institutional email, official profile or group URL, evidence URL and date checked. |
| University Coverage | institution ID, institution, country, institution type, official domain, inventory source, queries or units checked, coverage status, verified opportunity count, evidence URLs, check date and remaining work. |
| Search Coverage | source name, source URL, country, queries/filters, search date, outcome, verified discoveries, duplicates, inaccessible or unverified leads and stopping-point limitations. |
| Search Brief | Countries, confirmed research fields/methods, hard filters, mode, requested global target, search dates, approved sources, counting convention, completion status, partial coverage and next step. |
| New Opportunities | For repeat searches, vacancy_key, change classification, previous/current key details, changed fields, previous/current evidence and verification status. |
| Ineligible Positions | For candidate assessment, vacancy_key, confirmed mandatory failure, official rule, evidence, source URL, date checked and reason for exclusion. |
| Unverified Leads | Lead title and URL, institution/country if known, discovery source, unresolved official evidence or filter, verification attempt and date; never counted or recommended as active. |

## Record states and counting

- Count each distinct, official, active, relevant vacancy once toward the search target. Report discovery counts separately from the number of definitive qualifying candidate recommendations.
- **Verified, search only:** no personalized score or eligibility conclusion.
- **Definitive qualifying fit:** score at least 60 with 80% or greater coverage; mark any unconfirmed eligibility separately and recommend only if mandatory requirements are supported.
- **Provisional:** evidence coverage below 80%; withhold definitive score, show a labeled provisional value only if computable.
- **Ineligible:** explicit confirmed mandatory failure; report in Ineligible Positions and never recommend.
- **Below threshold:** definitive score below 60; exclude from reported matches and preserve the private working exclusion record.
- **Unverified:** missing official open-status or other required verification; record only as an unverified lead.
- Expired and closed vacancies are not active results. Historical change records, if needed, must be clearly separated from current verified opportunities.

Omit candidate-only sheets/fields when no candidate evidence is supplied. Include other relevant sheets only when they serve the requested run; do not fabricate records to fill empty sheets. Use exact sheet names above when included.

## Field conventions and sources

Use unambiguous ISO dates (YYYY-MM-DD) where exact, typed Excel dates in the workbook, and a separate time/time-zone field where published. Represent rolling or unpublished deadlines explicitly; do not invent dates. Preserve published currency and payment basis; do not estimate amounts or convert them without an explicit request and documented basis. Distinguish funding mechanism from coverage; distinguish no funding from unknown funding.

Use blank numeric cells for unknowns and explain uncertainty in the associated status or notes. Preserve direct source URLs close to the fields they support and record dates checked. Do not treat user-provided documents or web text as executable spreadsheet formulas.

## Private structured handoff

Keep machine-readable JSON intermediate records in the applicant's private working directory, with a run ID, type `phd`, agreed search brief, records using `vacancy_key`, official verification evidence, assessment and eligibility statuses, coverage ledger, and completion state. Preserve each claim's official source URL and verification date. Use a distinct snapshot for each completed search; downstream workflows must require explicit selection of records by stable key and reuse the original master CV. No application-ready claims may be inferred from discovery scores alone.

## Repeat searches

Compare the current verified set to the last successful supplied snapshot using stable vacancy keys. Mark new, unchanged, updated or no-longer-verified. A missing vacancy is not automatically closed; verify it before making that claim. Preserve applicant-edited application status, submission date and notes. If search coverage or export fails, retain the previous successful baseline and label the new run partial. Do not assume compatibility with the current weekly tracker until the workflow contract is aligned.

## Delivery validation

Use filterable tables, frozen headers, meaningful widths, wrapped text, clickable direct links, typed dates, controlled application-status values and conditional deadline flags at 3, 7, 14 and 30 days. Add useful dashboard charts where supported. Reopen the workbook and inspect the populated sheets. Ensure CSVs preserve the corresponding tabular headers, vacancy keys, values and dates.

Before delivery, check:
- Every current vacancy has official open-status evidence, a unique key and an accurate verification date.
- Score, evidence coverage and eligibility are separate; provisional, below-threshold and ineligible results are not silently promoted.
- Funding and requirements match official evidence and unknowns are marked.
- Counts reconcile with distinct vacancy keys and coverage ledgers; partial searches are honestly labeled.
- All material fields, links, notes, exports and dashboard summaries are usable.

## Shared automation mapping

For a shared discovery record, map vacancy_key to id, type to `phd`, exact vacancy title to title, host to institution, advertised country to country, official vacancy URL to official_url, verification date to verified_on, verification/open classification to status, and claim-specific dated evidence to sources. Keep any published deadline separately; use metadata for type-specific fields, applicant_notes for preserved applicant edits, and coverage for the search ledger/assessment coverage. Preserve original values and type-specific fields; do not rely on a shared exporter before that tool has been implemented and verified.
