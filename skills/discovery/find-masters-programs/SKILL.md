---
name: find-masters-programs
description: Find verified full-time, on-campus master's programs across Denmark, Sweden, Norway, Finland, and Iceland (all five by default, or a selected subset) in search-only mode or assess eligibility using a candidate CV, transcript, GPA, and language results. Check official requirements, deadlines, tuition and official scholarships, and deliver a sourced Excel workbook with university coverage.
---

# Find master's programs

## 1. Establish the mode and brief

The Nordic edition supports Denmark, Sweden, Norway, Finland, and Iceland. Search all five by default; if the user selects one or more of these countries, use exactly that subset. Do not silently add or remove countries, and route requests outside this region to the general `main` edition. Record the effective country list in the search brief and coverage ledger.

Offer two modes, reusing information already supplied:

- **Search only:** confirmed fields and an effective Nordic country scope are required; candidate CV, transcript, GPA, language results and private identity details are optional. Ask for intake, programme language, budget and fee category only as relevant search preferences. Verify official requirements and published fee categories but don't assess personal eligibility or rank by personal fit.
- **Candidate assessment:** collect appropriate candidate evidence, including degree, transcript/prerequisite evidence, GPA and grading scale, language evidence, target intake and applicable fee category. Ask only for essential missing information; explicitly mark unresolved evidence. Confirm fields supplied by candidate or proposed based on CV.

Read [brief, search sources and coverage](references/search-sources.md) before discovery. Do not upload candidate documents or identifiable details to external services.

## 2. Search the named Nordic institution inventory

Use live web research. Start from the named [Nordic institution inventory](references/nordic-institutions.md) and reconcile it with current official directories. Build a coverage ledger for every recognized institution in the effective countries, including universities, university colleges, universities of applied sciences and specialist degree providers. Search each applicable institution; document and verify a Not applicable outcome for any institution that cannot offer the requested degree level or field. Use confirmed fields, related subjects, multilingual synonyms, and verify programme identity, master's level, full-time/on-campus delivery, and relevance to fields. Account for all inventoried institutions before calling coverage complete, even after finding the target of 50 programmes total. Include all distinct verified relevant programmes; preserve shortfall and any partial coverage honestly. Aggregators are discovery leads only.

Read the bundled [official institution website directory](references/nordic-institution-portals.md) for official domains; find the official programme catalogue and authorized admissions links rather than interpreting employment listings as study opportunities.

Deduplicate programme identities, intakes/tracks, and joint or separately awarded degrees according to the linked discovery reference. Do not count discontinued programmes. Retain relevant programmes with passed deadlines, budget flags or unmet requirements and distinguish relevance, eligibility, and application availability.

## 3. Verify requirements, costs and funding

Read [assessment rules](references/assessment.md). Compare official requirements against evidence only in assessment mode; evaluate academic and language criteria separately, document status, mandatory prerequisites and official grade equivalencies, and never estimate admission chances. Search-only reports published requirements and conditions without personal conclusions; mark candidate-only fields Not assessed (search-only).

Record main application deadline for the stated intake/category, annual tuition with charging basis and original currency, budget flag where comparable, and verified university/government scholarships with official conditions and URLs. Keep historical dates and fees distinct from current rules. In assessment mode evaluate scholarship eligibility only against documented conditions and candidate evidence.

## 4. Preserve progress and deliver

Follow [workbook and progress contract](references/output-schema.md) and [shared structured JSON handoff](references/structured-handoff.md). Maintain checkpoints with institution ledger, evidence URLs/dates, identities, exclusion records, and next unsearched institution. Resume from the last successful checkpoint and recheck time-sensitive claims.

Produce a populated Excel workbook with exactly three sheets: Programs, University Coverage, Candidate Profile & Brief. Keep existing columns and compatible order. Search-only labels its mode and makes candidate-specific fields unassessed. Rank by agreed priorities without numerical scoring or admission probabilities; in search-only rank topic relevance, not personal fit. If interrupted, deliver a clearly labelled partial workbook and coverage report.

Before delivery read [validation checklist](references/validation.md). Reopen workbook, validate identity, coverage, eligibility labels, published dates, fees, scholarship claims, sources, and layout. Deliver a brief summary and download link only; do not contact institutions, submit or pay for applications.
