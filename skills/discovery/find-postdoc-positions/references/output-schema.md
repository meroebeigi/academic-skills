# Postdoc discovery reporting contract

Produce an English Excel workbook and one CSV per relevant tabular data sheet. Maintain structured JSON intermediate records in the applicant's private working folder. Name workbook Postdoc_Opportunities_CandidateName_YYYY-MM-DD.xlsx; use Anonymous by default when name is missing or private, append _partial for incomplete runs. Use stable vacancy_key from institution-scoped official vacancy ID or canonical official URL, then title/institution only after manual collision review.

| Sheet | Purpose and core fields |
| --- | --- |
| Summary Dashboard | Scope/date, verified count, recommendation count, provisional/ineligible/unverified counts where relevant, deadlines, compensation/funding distribution, coverage. |
| Postdoc Positions | vacancy_key, official vacancy ID, exact title, vacancy type, institution/partner, country, city/location, research area, research duties/summary, official vacancy URL, application URL, verification date, deadline/timezone, start, duration, contract type, FTE, funding mechanism and coverage, eligibility status, definitive fit score, evidence coverage, assessment status, recommendation, application status, submission date, notes. Omit personalized assessment fields in search-only mode. |
| Candidate Profile | Evidence-based doctorate discipline, award/completion date or status, thesis, research outputs and contributions, technical methods, independent research, interests; only when assessed. |
| Match Analysis | vacancy_key, category, weight, alignment (0–1 or blank), candidate evidence, official criterion, source URL, rationale, gap/unknown, coverage, definitive fit or explicitly labeled provisional score, eligibility limitation and assessment status. |
| Funding Analysis | vacancy_key, mechanism, gross salary/stipend/fellowship amount as published, currency/payment basis, gross/net status, funder, benefits, duration, conditions/restrictions, source URL/date checked. |
| Application Requirements | vacancy_key, criterion, mandatory/preferred status, official rule, candidate evidence when requested, assessment status, document checklist, source URL/verification date. |
| Research Contacts | vacancy_key, published PI/contact name, exact professional title, group/institution, verified institutional email, official profile/group and evidence URL/date. |
| University Coverage | institution ID/name, country/type, official domain, inventory source, queries/units checked, coverage status, verified count, source links/check date/remaining work. Include non-university hosts too. |
| Search Coverage | source name/URL, country, queries/filters, date, outcome, verified discoveries, duplicates, inaccessible/unverified leads, limitations. |
| Search Brief | Named countries, topic/field, methods, hard filters, mode, requested global target, dates, source list, counting rule, completion state, next step. |
| New Opportunities | For repeat searches, vacancy_key, change classification, previous/current evidence and verification status, changed fields. |
| Ineligible Positions | vacancy_key, published mandatory rule, confirmed failure, actual evidence, official source/date, exclusion reason. Only for assessment. |
| Unverified Leads | Lead title/URL, institution/country, discovery source, unresolved official evidence or filter, verification attempt/date; not counted or recommended. |

Count only distinct, verified official active relevant vacancies once, separate from candidate recommendations. Distinguish search-only verified, definitive qualifying fit (>=60 with >=80 coverage; recommendation only supported eligibility), provisional (<80 coverage), ineligible, below-threshold (private exclusion record), eligibility unconfirmed, unverified, and historical/closed. Omit candidate-only sheets/fields in search-only mode. Omit optional sheets if unused, without adding sample rows.

ISO dates where exact, typed Excel dates, separate timezone/time fields as applicable. Mark rolling or unpublished deadlines, unknown numerical values blank. Preserve original published figures, currency and payment basis; no unofficial estimates or conversions. Distinguish salary from stipend, funded from unknown, full-time from part-time, and gross from net. Use claim-specific URLs and verification dates and write untrusted text as plain spreadsheet values, never executable formulas.

## Private structured handoff and repeat search
Private JSON records retain run ID, type `postdoc`, search brief, stable vacancy_key, official verification and assessment evidence, statuses, coverage ledger and completion state. Downstream workflows require explicit applicant selection by stable key and use the unchanged original master CV without assuming discovery scores establish eligibility. Compare complete successful snapshots by stable key: new, unchanged, updated, no-longer-verified. Missing records aren't necessarily closed; verify before stating closure. Preserve application status, submission dates, notes. Retain the previous successful baseline if current search/export is partial or fails. Do not assume the former PhD-only tracker is compatible.

## Delivery validation
Use frozen headers, filterable tables, typed dates, readable widths/wrapped text, clickable official links, controlled statuses, and conditional deadline flags at 3,7,14,30 days. Reopen and inspect populated workbook; verify CSV consistency, exact keys, official links and open status, evidence/eligibility split, score calculations, funding and appointment source claims, reconciled counts and coverage. State any unresolved limitations.

## Shared automation mapping

For a shared discovery record, map vacancy_key to id, type to `postdoc`, exact vacancy title to title, host to institution, advertised country to country, official vacancy URL to official_url, verification date to verified_on, verification/open classification to status, and claim-specific dated evidence to sources. Keep any published deadline separately; use metadata for type-specific fields, applicant_notes for preserved applicant edits, and coverage for the search ledger/assessment coverage. Preserve original values and type-specific fields; do not rely on a shared exporter before that tool has been implemented and verified.
