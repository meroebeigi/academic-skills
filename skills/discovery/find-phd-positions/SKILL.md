---
name: find-phd-positions
description: Find verified, currently advertised PhD projects, doctoral researcher vacancies and official doctoral cohort calls in Denmark, Sweden, Norway, Finland, and Iceland (all five by default, or an explicitly selected subset). Include funded and self-funded opportunities, optionally assess candidate eligibility and documented fit, and deliver sourced Excel and CSV reports. Search-only targets 50 relevant vacancies; candidate assessment targets 50 verified eligible qualifying matches across the selected countries. Use for fresh or requested repeat PhD vacancy discovery, not generic doctoral admissions, postdocs, CV tailoring, outreach or applications.
---

# Find PhD positions

## 1. Confirm the search brief and mode

Search Denmark, Sweden, Norway, Finland and Iceland by default. Honor an explicitly selected subset only; route requests outside these five countries to the general `main` edition. Record the effective list. Search the effective country list together.

Reuse supplied information. Confirm research interests and topics; if the user gives a CV but not confirmed research interests, analyze the profile, propose relevant research fields and methods, and obtain confirmation before searching. Technical interests or methods are optional unless essential. Do not equate skills inferred from a job title with documented evidence. Ask together for missing essentials, including any hard filters, start date, locations, language and requested target; do not require optional preferences. Default funding scope includes funded and self-funded advertised opportunities; include verified relevant vacancies with unknown funding unless the user requires confirmed funding or another funding condition.

Choose the requested mode:

- **Search only:** a confirmed topic and country scope suffice. No CV, transcript, GPA, language results or personal identifiers required. Report published criteria without personal eligibility or fit judgments. Default target: 50 distinct verified relevant vacancies satisfying any discovery filters across the selected countries.
- **Candidate assessment:** require a readable CV or structured academic profile and confirmation of interests. Extract bachelor/master qualifications, degree status, coursework where relevant, research contributions, methods, outputs with exact status and transferable experience. Request transcripts, GPA and grading scale, language test details or other evidence only when needed to assess a material requirement or criterion. Mark unresolved evidence unknown. Default target: 50 distinct verified eligible qualifying matches across all selected countries, not 50 unassessed advertisements or 50 per country.

Do not switch modes without the user's request and appropriate evidence. Reuse an explicit complete brief, do not send private candidate data to external search services, and record the confirmed mode, criteria, country scope, target and filters. User-specified targets override defaults; do not relax requirements silently.

## 2. Discover, verify and deduplicate in batches

Read [search sources and verification rules](references/search-sources.md) before discovery. Use live research through official university, institute, hospital and industrial doctoral partner sites and all applicable approved discovery platforms. Seed the institution ledger using the bundled [Nordic institution inventory](references/nordic-institutions.md) and [official institution and vacancy portal directory](references/nordic-institution-portals.md). Reconcile with official directories at search time; follow employer-specific recruitment systems and investigate missing routes via official sites. Use English and relevant local-language queries and synonyms for topics, methods and doctoral vacancy terms; report in English. Preserve original evidence and resolve translation uncertainty.

Include active, specific advertised PhD projects, doctoral researcher/candidate vacancies and official currently open doctoral cohort calls explicitly advertising available doctoral places. Treat one cohort call as one opportunity unless it identifies separately advertised, independently verifiable positions; never multiply results by seat count or count both the parent call and its component adverts. Verify relevant degree-awarding arrangements where applicable. Exclude generic doctoral admissions, postdocs, unrelated calls, closed/expired opportunities and non-doctoral roles.

Verify the official current advertisement, open application route, location, relevance and any hard discovery filters. Preserve published deadline date/time/timezone; rolling status requires explicit current official evidence. Record missing or unresolved qualifying evidence as unverified leads privately, not counted or recommended. Deduplicate using institution-scoped official ID, canonical official URL, then normalized title + institution with collision review (including joint projects).

After each meaningful batch, verify and assess each unique candidate record when in assessment mode, update counts, retain private evidence and save the next search checkpoint. Investigate every selected country and all applicable approved discovery platforms (record inaccessible or not applicable honestly); prioritize relevant institutions and official routes, not exhaustive institution coverage. Use the stopping rules in the source guide.

## 3. Assess eligibility and fit only when requested

Read [assessment and scoring methodology](references/scoring-methodology.md). Check each explicit mandatory requirement and hard filter independently of fit. Distinguish direct alignment, transferable experience, confirmed gaps and unknowns. Do not put GPA in the fit score; assess a published mandatory GPA rule independently using official equivalency evidence.

Calculate the agreed evidence-based weighted fit and evidence coverage using available calculation tools and the reference formula. A qualifying match must be officially verified, active, relevant, satisfy hard filters, have **confirmed eligible** status, a definitive fit score of at least **60%** and evidence coverage of at least **80%**. Neither an excellent score nor a high provisional score overrides unknown or failed mandatory eligibility. Do not estimate admission or hiring probability.

Exclude individual nonqualifying records, including provisional, eligibility-unconfirmed, below-threshold and ineligible assessments, from every delivered workbook and CSV data sheet. Keep their detailed records and reasons privately; report aggregate counts and reason categories in the dashboard and coverage report. Unverified leads and closed vacancies are not current results in either mode.

## 4. Count, stop and extract details

In search-only mode count verified relevant hard-filter-compliant opportunities; in assessment mode count only qualifying matches after eligibility and scoring. One stable key counts once. Continue batch by batch until the requested total is achieved and all selected countries and applicable platforms have been investigated (or attempted with disclosure). Finish the current batch, include every qualifying result found even if the total exceeds target, and do not trim to 50. If the count falls below target after final rechecks, continue where feasible.

Stop with fewer only for a documented justified shortfall (relevant sources reasonably exhausted) or clearly labeled partial interruption (access, execution, essential evidence or export blocker). Never call a target-driven run exhaustive without supported coverage. If essential evidence prevents assessment, ask for it; do not lower thresholds or invent evidence.

Record official vacancy and application URLs, host/degree-awarding partner, location, role type, published deadlines/start/duration, topic/methods, funding status/type/coverage, published amount/currency/basis/gross-or-net/tuition, and required documents. Distinguish funded, partially funded, self-funded and unknown; include unknown funding if it does not conflict with a hard filter. Do not estimate missing amounts, infer eligibility from nationality, or guess supervisor/contact details. Use only published, verified professional contact information.

## 5. Deliver, optionally compare and validate

Follow [reporting and output schema](references/output-schema.md) for precise columns and comprehensive deliverables. Produce English Excel and CSV exports (one CSV per applicable tabular sheet) using the host's available tools. Retain private structured JSON intermediate records including source evidence, excluded records, coverage and dated checkpoints where supported; do not deliver private JSON by default or claim a bundled exporter exists. Sort assessment matches by descending definitive fit score, then earliest published deadline; search-only by earliest deadline; apply independent 3-, 7-, 14- and 30-day urgency flags. Include candidate-specific sheets only for assessment.

Repeat searches only when requested and a previous comparable report or snapshot is available. Compare stable keys, current verified results and material changes; preserve original applicant-edited application status, submission dates and notes. Excluded and no-longer-verified individual records remain private, with aggregate change counts and appropriate uncertainty in the delivered report. Absence does not prove closure. No separate tracker or scheduling is required.

Before delivery use the [validation checklist and acceptance cases](references/validation.md): recheck current official status, filtering, identity, score and eligibility gates, funding, deadline, counts, coverage and every exported sheet. If a browser, evidence, file-processing or export tool is unavailable, state the limitation and deliver verified partial results if feasible, without replacing the prior successful baseline. Stop after discovery and assessment; do not tailor a CV, draft or send emails, contact researchers, upload candidate data externally or submit applications.
