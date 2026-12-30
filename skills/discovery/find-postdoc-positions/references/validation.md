# Validation checklist and acceptance cases

Use this reference before delivery of each postdoc discovery run and when reviewing changes to the standalone skill. No bundled Python, external database, account or automated scheduler is required. Validate using available tools or manual calculations. Examples below are synthetic rule-check scenarios, not real live vacancies or data to deliver.

## Preflight and live search QA

- Confirm branch geography: named European countries in general edition; all five Nordic countries by default or exact selected subset in Nordic edition. Search all selected together. Confirm topics and user-selected hard filters, mode and total target. Ask additional candidate documents only as needed; private evidence never sent externally.
- Search English and relevant local languages, all applicable platforms and relevant official employer/funder sites. Log actual queries/attempts, timestamps, country/institution and barriers. Nordic inventory/official vacancy routes are starting points, not proof of vacancy or exhaustive non-university coverage.
- Check every delivered record has authoritative open current advertisement, identifiable role requiring a PhD, primarily research duties, eligible level/location, open application route, and verified hard discovery filters. Specific funded fellowships and unknown compensation may qualify; applicant-secured own funding, general funding schemes, senior faculty/PI, PhD students and nonresearch jobs do not.
- Confirm pending-degree eligibility from official permission and timing evidence; do not invent exemptions, language or authorization. Unknown candidate eligibility is distinct from failed or unverified vacancy.
- Deduplicate official ID scoped to institution, canonical URL, normalized title/institution with collision review. Distinguish same job in multiple sources from genuinely independent vacancies. Recheck deadline/timezone, status and source claims before delivery.

## Assessment and ranking checks

- Confirm weights outputs 35, research 25, technical 20, doctoral 10, other 10; each alignment 0–1 or null, each criterion evidence/rationale. Value 0 counts as known; unknown does not. Coverage=sum known weights; match=100×weighted alignment/coverage. Require coverage ≥80 and match ≥60; compare unrounded values, rounded display.
- Confirm contribution-based research assessment, exact publication status, no authorship assumptions or bibliometric proxy. Mandatory eligibility independent of match; conditional opportunities verified, hard filters met, unknown candidate eligibility without confirmed failure, definitive fit/coverage sufficient; separate and not counted.
- Priority weights match 65, urgency 15, funding/employment 10, country 5, duration 5. Confirm effective weights sum 100 for applicable criteria; unknown vacancy data retained in applicable coverage denominator and marked incomplete; no candidate preference means nonapplicable, not a penalty. Verify criterion values, score and coverage per [priority-scoring.md](priority-scoring.md). Complete and incomplete groups sorted separately; conditional separate; search-only no personalized scores.
- Verify active deadline flags for 3/7/14/30 days, published date/time/timezone, rolling/unknown handled; no time invented.
- Reconcile verified relevant counts to mutually exclusive outcomes, aggregate excluded reasons, separate duplicates/unverified/closed/out-of-scope. Target counts confirmed qualifying only in candidate assessment, all verified relevant in search-only; finish current batch/applicable coverage even above target. Justify shortfall or label partial, never fabricate.

## Workbook and handoff

- Verify applicable 13-sheet reporting contract and per-table UTF-8 CSV; conditional sheet when used, no candidate-only fields/sheets in search-only. Check all vacancy-key joins, unique position rows, ranks, numeric values and typed dates, original/translated titles, source URLs and provenance, unknown comp/pay basis and contract evidence. No individual excluded, unverified or closed rows anywhere (including CSV/supporting tables); use aggregate summary statistics.
- Confirm official contact names/emails only where verified, safe external string handling and readable Excel, formula/calculation checks, filterable/frozen headers, charts where supported. Reopen files, compare contents and counts with CSV if tools permit. If impossible, report exact limitation.
- Preserve previous successful comparable baseline and application status/notes on requested repeats. No inferred closure, no unsolicited comparison or scheduling, no preparation/submission or outreach. Keep private checkpoints and evidence.

## Deterministic acceptance examples

| Case | Expected outcome |
| --- | --- |
| Search-only no CV, verified open PhD-required industrial research role, no salary published | Include if relevant and no confirmed-funding hard filter; no candidate match/priority. |
| Generic grant invitation or role requiring applicant to secure their own external funds | Exclude; aggregate reason. Specific funded host fellowship with official open route may qualify. |
| Research scientist job merely prefers PhD; modern commercial engineer role; senior PI post | Exclude as not a qualifying vacancy. |
| Two postings same employer vacancy ID; third same title but distinct vacancy ID | First two count once; third verified separate vacancy counts once. |
| Pending doctorate explicitly allowed by date but evidence completion remains unresolved, fit 85 coverage 100 | Conditional only, not counted; if published rule accepts documented expected completion and evidence meets it, may qualify. |
| Candidate has awarded degree but confirmed mandatory mobility rule failed, match 95 | Ineligible, exclude individually regardless of score. |
| Candidate unknown mobility evidence, match 70 coverage 90 | Conditional, separate unresolved criterion and next action, not counted. |
| Candidate unknown mobility evidence, match 59 or coverage 79 | No individual result, aggregate exclusion reason. |
| Outputs .8, research 1, technical .6, doctoral 1, other unknown | Coverage 90; weighted alignment 75; match 83.33; confirm eligibility separately. |
| Only research, technical, doctoral supported | Coverage 55; no definitive score, aggregate insufficient evidence. |
| All categories .6, eligibility supported | Exactly 60 with 100 coverage qualifies. |
| All criteria known, one documented zero output category | Coverage remains 100; zero reduces match. |
| Match 80, 2 days deadline, all three preference criteria unspecified | Applicable weight 80, effective 81.25/18.75; priority 83.75, complete. |
| Same with funding preferred, salary unknown, other preferences unspecified | Applicable weight 90, known 80, coverage 88.89, known-only priority 83.75 incomplete; not forced to zero or N/A. |
| 50 verified raw ads, only 20 qualifying + 10 conditional | Target not met; search further or justify shortfall; conditional separately. |
| Target 50, current batch finishes with 54 qualifying + 6 conditional | 54 counted and delivered + 6 separate; finish required applicable coverage and retain further qualifying records. |
| Target reached but one selected country not attempted | Continue/label partial; do not claim target met. Actual blocked source with documented attempt is not zero matches. |
| Candidate assessment prior qualifying record absent now | No inference of closure; verify, retain private history, aggregate no-longer-qualifying reason, preserve baseline if partial. |
| Previous comparable report supplied and comparison requested | Current new/updated/unchanged records and aggregate historical exclusions; preserve existing statuses, submission dates and notes. |
