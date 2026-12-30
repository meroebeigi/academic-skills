# Master's delivery QA and acceptance scenarios

Validate the standalone skill and each generated result using available host calculations, live search and file tools or manual checks; no bundled script required. Scenarios below are synthetic rule checks, not real applicant records or example rows in a delivered workbook.

## Search and eligibility QA

- Confirm actual geography: selected European countries in general, all five Nordic by default or exact selected subset. Confirm study directions, intake, English default/other requested teaching languages, hard criteria and optional preferences, mode. Search-only does not require identity or CV; general/detailed use relevant CV/transcripts with further documents only as needed. No candidate data to external services.
- Comprehensive institution inventory and applicable official national admission routes; every recognized applicable institution actually investigated, no numerical target/cap, gap and unresolved/nonapplicable coverage documented. Verify official identity, full-time/on-campus master's level, degree awarding, location, relevance and teaching language; original titles plus English. Search English/local languages, no commercial programme aggregators by default; official scholarship funder pages separate. Use official source and intake/category/check date for material claims. Deduplicate consortium, tracks, intakes, award categories and aliases; no inflated institutional counts.
- Confirm programme status and availability separately: open/upcoming/not yet published/rolling/closed; closed is non-actionable reference only unless excluded by hard filter. Withdrawn or unverified not delivered individually. No future deadline guessed from old cycles. Verify main and relevant separate application/language/document/scholarship deadlines and timezones.
- General vs detailed prerequisite review clearly distinguished. Detailed course mappings use official conversion/recognition, no double-counting, missing information unresolved. Complete academic history incl second degree and interdisciplinary transitions. GPA original scale and official equivalency separately assessed, not match score. Language accepted tests/component minima/validity/exemption, pending and officially allowed submission periods checked; no assumed English-medium exemption. Mandatory eligibility and conditional pathway independently supported.
- Cost and scholarship independent: tuition fee category/year/basis, actual vs estimated amounts, known total/unknown, no duplicate deposits or proof-of-funds counted as cost, no presumed scholarship receipt/subtraction, funding eligibility independent, verified official conditions, no award probability. Detailed application checklist with published documents, link, fees and required dates. No university rankings, career-outcome or immigration-pathway search.

## Arithmetic and workbook QA

- Confirm one match model per comparable run (balanced 30/30/20/15/5, academic 45/25/10/15/5, career transition 20/25/35/15/5, research 30/25/10/15/20); each sums 100. Criteria academic background, study interests/curriculum, career objectives, technical skills, research/professional experience. Null unknown not zero. Coverage=sum known weights; compatibility=100×weighted alignment/coverage; require ≥80 coverage and ≥60 definitive score. Candidate-only scoring never in search-only.
- Confirm one priority model (academic-first 60/15/10/10/5, balanced 45/20/20/10/5, funding-focused 30/30/25/10/5). Criteria match, affordability, scholarship opportunities, urgency, country preference. Each sums 100. Effective weights sum 100 for applicable criteria; unknown data remains applicable denominator; mark incomplete and missing evidence separately. Closed reference no priority. Recheck urgency, budget scope/fee category/currency and verified funding opportunities; not award receipt. Sort eligibility sets separately, availability groups then complete/incomplete priority; no rank based on university prestige.
- Reconcile verified relevant unique count into mutually exclusive outcomes; report exclusion statistics only, no individual rejected rows including supporting sheets or CSV. Conditional/unconfirmed sufficiently matched opportunities separate, no confirmed failure. Verify 15-sheet maximum/report schema, correct applicable tables, CSV joins/keys and values, data types, source URL/date, formula-safe text, headers/filters/readability and charts where possible. Reopen files, inspect contents and validate exact scores and notes. If unable, state limitation, no claimed workbook. Return concise summary and actual Excel/CSV links when generated.
- Comprehensive coverage complete only with all applicable institutions investigated; partial checkpoint and clearly labelled partial deliverables if blocked. No baseline replacement on partial, optional compare only requested and comparable; preserve applicant notes/status and verify closure; never send/contact/pay/submit.

## Acceptance examples

| Scenario | Expected behaviour |
| --- | --- |
| No CV; English-taught current full-time recognized degree with future dates not announced | Include verified relevant programme in search-only with intake status not yet published, no personal scores/eligibility. |
| User requests additional teaching language | Search stated language alongside English, multilingual queries and English reporting; assess actual language eligibility only in assessment. |
| Selected topic yielded 65 verified relevant degrees early | Continue every applicable institution and national source; retain all qualifying, no cap. |
| One institution directory record inaccessible | Incomplete coverage, partial even if many results; no zero-match assumption. |
| Joint degree on four partner sites, same award/route | Count one programme; preserve all hosts and mandatory mobility. |
| Two tracks of same degree without independently distinct award/route | Count one; verify and note track differences. |
| General assessment has transcript course names but mandatory credit recognition uncertain | Eligibility unconfirmed, not falsely met; offer detailed mapping. |
| Detailed assessment required 15 ECTS, 10 verified ECTS, alternative unspecified | Gap documented; no guessed conversion or credit double-count. If no permissible remedy and confirmed failure, ineligible; if recognition uncertain remain unconfirmed. |
| Prior MSc with bachelor subject gap, conversion programme explicitly permits alternative | Apply actual alternative rule independently; do not assume replacement for other programmes. |
| GPA original scale, no official conversion | show original grade and unresolved equivalency, no GPA in weighted compatibility. |
| IELTS overall met but mandatory subsection not met, officially permitted later proof | document unmet component and conditional pathway only if supported; never claim exemption or pass. |
| English-medium degree with no official exemption | no assumed language waiver. |
| Verified closed selected intake | reference-only if relevant and not hard excluded; no active recommendation/priority; historical dates not advanced. |
| Balance model academic .8, curriculum 1, career .6, technical .8, experience null | coverage 95, weighted 78, match 82.11; eligibility checked separately. |
| Balanced career and technical missing, others known | coverage 65; no definitive score, summary insufficiency. |
| All known alignments .6 with eligibility confirmed | exactly 60 with 100 coverage qualifies. |
| Sufficient match and permitted pending degree / unresolved course recognition | separate conditional/unconfirmed sheet/status with exact next step, not confirmed. |
| High compatibility but mandatory confirmed failure with no remedy | excluded by reason count, no individual delivered row. |
| Positive soft tuition budget, verified cost 1.2×budget | affordability 50 under priority rubric; eligibility unaffected; if budget hard, exclude. |
| Fee unknown for explicit hard budget | not verified hard filter; exclude privately unless clarified. Soft budget unknown => incomplete priority, never zero. |
| Applicant budget, funding, geographic prefs all absent; balanced match 80, urgency 100 | A=55 K=55 priority 83.64, effective 81.82% and 18.18%, complete. |
| Same with affordability preference and fee unknown | A=75 K=55 coverage 73.33, priority 83.64 incomplete with explicit missing fee. |
| Tuition 10,000, deposit 1,000 credited to tuition, separate application fee 100 | known tuition plus fee 10,100, not 11,100; living expenses distinct. No proof-of-funds double-count. |
| Applicable scholarship covers tuition, candidate eligible to apply not awarded | list independently; do not subtract from guaranteed study cost or assume success. |
| Candidate not eligible for particular scholarship but eligible programme | programme still eligible; mark funding status independently. |
| Previous comparable report supplied and requested | current new/updated/unchanged records and aggregate former exclusions; preserve notes, statuses; no assumed closure. |
