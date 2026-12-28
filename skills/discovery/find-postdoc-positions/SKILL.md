---
name: find-postdoc-positions
description: Find current verified postdoctoral vacancies and primarily research-focused research fellow or research scientist appointments explicitly requiring a PhD in Denmark, Sweden, Norway, Finland, and Iceland (all five by default, or a selected subset). Optionally assess candidate eligibility and documented fit; deliver sourced Excel and CSV reports. Do not use for PhD student recruitment, general jobs, CV tailoring, outreach or submission.
---

# Find postdoc positions

## 1. Establish the search brief

Reuse the information already supplied. Ask together for missing essentials:
- The Nordic edition supports Denmark, Sweden, Norway, Finland, and Iceland. Search all five by default; if the user selects one or more of these countries, use exactly that subset. Do not silently add or remove countries, and route requests outside this region to the general `main` edition. Record the effective country list in the search brief and coverage ledger. Search the effective country list together within one run.
- Confirmed research fields, topics and technical methods.
- Hard filters (such as contract/funding, location, start date, appointment type, language or explicit visa sponsorship) and stopping point. Default to 50 distinct verified relevant vacancies total across the selected countries, not 50 per country.

Choose the requested mode:
- **Search only:** candidate documents are optional. Report relevant official vacancies and published requirements without personalized eligibility judgments, fit scores or claims of personal compatibility.
- **Candidate assessment:** require a readable CV or structured academic record. Extract the doctorate field, degree or anticipated completion date, thesis contributions, postdoctoral experience, research outputs and their exact status, demonstrated methods, independence, collaborations, and role-specific skills. Obtain additional evidence only as needed. Do not assume missing experience or infer authorship contribution from author order alone. Never transmit private candidate documents or identifiers to third-party search systems.

Record the agreed scope and mode. Never silently relax hard filters or broaden the vacancy type to reach the target.

## 2. Discover, verify and deduplicate

Read [search sources and verification rules](references/search-sources.md). Use live web research through applicable discovery platforms and official vacancy pages covering all selected countries. Seed institution/source ledgers from the named [Nordic institution inventory](references/nordic-institutions.md) and current official directories; search relevant topics, related disciplines and techniques in English and relevant local languages; report in English. Include research-focused non-university employers separately.

Read the bundled [official institution and vacancy portal directory](references/nordic-institution-portals.md) before live discovery. Use confirmed employer-specific routes, resolve redirects and missing routes via official sites, and verify every counted vacancy on its current official advertisement.

Count only distinct, relevant, currently open official vacancies:
- Explicitly named postdoctoral fellow, researcher or associate appointments; verify doctoral qualification rules and primarily research-oriented duties.
- Other research fellow/scientist roles only when the official advertisement explicitly requires a PhD (or completed doctorate by a stated appointment date) and research is the primary purpose.

Exclude PhD student positions, generic admissions, teaching-only jobs, professional/industrial roles without a primary research purpose, roles where a master's degree alone qualifies, unsolicited expression-of-interest listings without a specific open appointment, and expired vacancies. Do not treat general funding schemes as verified employment. Where evidence is incomplete, record unverified leads separately.

Use institution-scoped vacancy ID, canonical official URL, then normalized title + institution with manual collision review. Apply the agreed total stopping target before candidate fit scoring, unlike the PhD finder. Investigate every selected country and applicable approved platform, finish the current search batch, and report any remaining source coverage. Return fewer when justified by the search ledger; never invent results.

## 3. Assess eligibility and fit only when requested

Read [assessment and scoring methodology](references/scoring-methodology.md). Check mandatory requirements independently, including doctoral award timing, mobility and years-since-PhD limits, citizenship/funding restrictions and role-specific requirements only where officially required. Keep unknown evidence distinct from confirmed failure. Do not assume a work authorization or mobility exemption.

Calculate the evidence-based weighted score using [scoring methodology](references/scoring-methodology.md) and available calculation tools: research alignment 30%, technical methods 25%, research outputs and independence 25%, doctoral background 10%, other role requirements 10%. Minimum fit is 60; minimum evidence coverage for a definitive score is 80. The calculation does not judge candidate eligibility; no bundled script is required. Separate provisional assessments and eligibility-unconfirmed from definitive qualifying eligible recommendations. Never recommend when a mandatory rule is demonstrably unmet.

## 4. Extract employment, funding and application details

Record official vacancy and application URLs, host, partner/funder, title, duties, research group, city/country, contract type, duration, FTE/workload, start date, deadline and timezone, published compensation (amount, currency, basis, gross/net where stated), funding type and benefit terms. Distinguish salary, fellowship/stipend and external funding requirement. Do not infer compensation, funded status, visa eligibility or benefits.

Record published required documents and selection criteria; verify named PI/contact, professional title, group and institutional email only from reliable official sources. Do not guess email patterns or infer supervision from unrelated staff profiles. Recheck deadlines and open status before delivery.

## 5. Maintain working records and deliver

Follow [reporting and output schema](references/output-schema.md). Record stable keys, material facts with official source URLs, dates checked, verification status, assessment evidence and full search coverage in private structured JSON snapshots. Save dated checkpoints after meaningful batches. Use available deterministic Python and spreadsheet tools for calculations/validation/export; never claim an exporter is available if not verified.

Deliver English Excel workbook and one CSV per relevant data sheet, sorted by verified eligible definitive fit and earliest deadline when assessed, otherwise by deadline. Flag deadlines within 3, 7, 14 and 30 days independently of fit. Preserve applicant-edited application status, submission dates and notes in repeat searches. Classify new, unchanged, updated and no-longer-verified records; verify closure before stating it and do not replace a successful baseline with partial results.

Read [validation and acceptance checks](references/validation.md). Before delivery verify official application route and open status, eligibility, scoring, deduplication, compensation facts, coverage totals, workbook and CSV usability. Report blockers and offer explicitly partial verified results and a checkpoint when completion is unavailable.

Stop after discovery and assessment. Do not draft emails, tailor a CV, send outreach, upload candidate data externally or submit applications.
