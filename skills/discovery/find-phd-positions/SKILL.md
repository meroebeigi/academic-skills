---
name: find-phd-positions
description: Find verified, currently advertised PhD projects and doctoral researcher vacancies in Denmark, Sweden, Norway, Finland, and Iceland (all five by default, or a selected subset); optionally evaluate a candidate's eligibility and evidence-based fit; deliver sourced Excel and CSV reports. Use for PhD vacancy discovery, funded or self-funded advertised doctoral projects, and repeat searches, not generic doctoral admissions, postdoctoral jobs, CV tailoring, or outreach.
---

# Find PhD positions

## 1. Establish the search brief

Reuse the information already supplied. Ask together for missing essentials:
- The Nordic edition supports Denmark, Sweden, Norway, Finland, and Iceland. Search all five by default; if the user selects one or more of these countries, use exactly that subset. Do not silently add or remove countries, and route requests outside this region to the general `main` edition. Record the effective country list in the search brief and coverage ledger. Search the effective country list together in one run.
- Research fields, topics and methods, either supplied by the candidate or proposed from their background and confirmed before searching.
- Hard filters (such as funding, location, start date, project type or language), and the requested stopping point. Default to a target of 50 distinct verified relevant vacancies across the selected countries, not 50 per country.

Offer two modes:
- **Search only:** require field/topic and any explicit hard filters; use the default or selected Nordic country scope; a CV, transcript, GPA or language result is not required; verify and report vacancies without personal eligibility decisions or match scores.
- **Candidate assessment:** use a readable CV or structured academic profile, plus any supplied transcript, publications, thesis or supporting evidence. Extract bachelor and master qualifications, degree status, coursework where relevant, research contributions, methods and transferable skills. Ask only for essential missing information; leave unresolved evidence unknown. Do not send personal documents or identifiers to external search services.

Do not switch from search only to candidate assessment without the applicant supplying evidence and requesting assessment. Record the agreed search scope and whether candidate assessment is requested. Do not silently relax filters to reach the target.

## 2. Discover, verify and deduplicate

Read [search sources and verification rules](references/search-sources.md) before searching.

Use live web research. Search approved discovery platforms and official vacancy pages of relevant universities, research institutes, hospitals and industry partners. Seed and maintain an institution/source ledger across the selected countries using the named [Nordic institution inventory](references/nordic-institutions.md) and current official directories. Verify relevant degree-awarding arrangements where necessary. Search direct research topics, related disciplines and transferable methods. Use English queries and relevant local-language vacancy terms where needed; report in English.

Read the bundled [official institution and vacancy portal directory](references/nordic-institution-portals.md) before live discovery. Use confirmed employer-specific routes, resolve redirects and missing routes via official sites, and verify every counted vacancy on its current official advertisement.

Include only distinct, advertised doctoral projects or PhD researcher vacancies with verified active application status. Exclude generic doctoral admissions, postdocs, unrelated calls and expired or closed vacancies. If a listing cannot be verified on an official current vacancy page, retain it as an unverified lead, not a counted result. When a deadline is published, preserve its date and time zone; rolling vacancies need explicit current evidence of accepting applications.

Deduplicate by institution-scoped official vacancy ID, then canonical official URL, then normalized title and institution; review uncertain collisions. Count verified relevant vacancies against the agreed stopping point. A target-driven search need not cover every institution, but report exactly what was searched, not reached, inaccessible or incomplete. Return fewer when justified; never manufacture new entries.

## 3. Assess eligibility and fit only when requested

Read [assessment and scoring methodology](references/scoring-methodology.md). Check explicit mandatory requirements separately from match scoring. Compare official requirements against candidate evidence, distinguishing direct alignment, transferable experience, confirmed gaps and unknowns.

Calculate weighted fit and evidence coverage from AI-assessed evidence using the formula in [scoring methodology](references/scoring-methodology.md). Use deterministic calculation tools when available; the standalone skill requires no bundled Python script. Calculation does not invent qualifications or decide eligibility. Preserve the agreed weights, minimum coverage and threshold. Do not treat GPA as a score component; check any explicitly mandatory GPA rule independently.

Do not recommend a candidate who demonstrably fails a mandatory criterion. Flag unresolved mandatory criteria, withhold definitive fit scores below the minimum evidence coverage, and keep provisional assessments distinguishable from definitive qualifying scores. Exclude definitive scores below 60 from the workbook's reported matches; retain the reason in the private working record.

## 4. Extract application and funding details

Record the official application URL, deadline, start date, duration, location, required documents, relevant eligibility rules, funding coverage and funding mechanism. Distinguish salary, stipend, scholarship, studentship, self-funded study and unknown/unconfirmed funding. Preserve original published figures, currency and payment basis; distinguish gross from net and tuition from living-cost support. Do not estimate missing amounts.

Extract published supervisors, research groups and institutional emails when verifiable. Do not guess email patterns or infer supervision from unrelated staff profiles. Recheck time-sensitive claims before delivery.

## 5. Maintain working records and deliver

Follow [reporting and output schema](references/output-schema.md). Maintain structured JSON intermediate records with stable vacancy keys, claim-specific sources, verification dates, eligibility evidence, and search coverage. Save checkpoints after meaningful batches. Use available deterministic Python and spreadsheet tools for calculations, validation and exports; do not claim a bundled exporter exists if unavailable.

Produce the English Excel workbook and one CSV per relevant data sheet, following the schema. Sort definitively qualifying, eligible matches by descending fit then earliest deadline; keep definitive but eligibility-unconfirmed assessments separate; without a candidate assessment, sort by deadline. Flag deadlines within 3, 7, 14 and 30 days independently of fit. If a previous report is supplied, use stable keys to identify new, unchanged, updated and no-longer-verified vacancies; preserve prior application status, submission dates and notes.

Before delivery, recheck official links, open status, deadlines, duplicate decisions, funding claims, score/coverage calculations, eligibility flags, coverage totals and workbook usability. If browsing or export is blocked, report the limitation and deliver verified partial results if possible. Supply coverage and a dated checkpoint; a partial result must not replace the previous successful snapshot. Do not call incomplete coverage comprehensive.

Stop after discovery and assessment. Do not draft emails, tailor a CV, contact supervisors, upload candidate documents externally or submit applications.
