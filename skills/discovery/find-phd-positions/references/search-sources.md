# PhD search sources and verification

## Nordic country scope

The Nordic edition supports Denmark, Sweden, Norway, Finland, and Iceland. Search all five by default; if the user selects one or more of these countries, use exactly that subset. Do not silently add or remove countries, and route requests outside this region to the general `main` edition. Record the effective country list in the search brief and coverage ledger. In target-driven searches, investigate every country in the effective scope before considering the agreed total target met; record any inaccessible or incomplete source coverage.

## Approved discovery sources

Investigate all applicable approved discovery platforms for the selected countries and research scope, together with relevant official institution and employer sources. Use the actual search interface or domain queries where direct browsing is unavailable. These are discovery sources, not substitutes for the original vacancy.

| Source | URL | Use |
| --- | --- | --- |
| EURAXESS | https://euraxess.ec.europa.eu/jobs/search | European research vacancies and doctoral jobs |
| Academic Positions | https://academicpositions.com/find-jobs | Academic vacancies across institutions |
| FindAPhD | https://www.findaphd.com/PhDs/ | Advertised doctoral projects and funding leads |
| PhDScanner | https://www.phdscanner.com/ | Doctoral vacancy discovery |
| PhDportal | https://www.phdportal.com/ | Leads only; programme listings alone are not verified vacancies |
| Nature Careers | https://www.nature.com/naturecareers/ | Relevant research vacancies and doctoral projects |
| jobs.ac.uk | https://www.jobs.ac.uk/ | Relevant doctoral vacancies and research studentships |
| AcademicTransfer | https://www.academictransfer.com/ | Relevant academic vacancies |

Also search official vacancy portals and doctoral project pages of degree-awarding universities, research institutes, university hospitals and industrial PhD partners. Seed the search ledger with [the named Nordic institution inventory](nordic-institutions.md) for all selected countries and reconcile with current official directories; record the candidate institutions' categories and verified doctoral role or partnership eligibility. Prioritize relevant hosts, keep non-HEI employers separate and mark Not reached, Incomplete/inaccessible or Not applicable (with evidence) where appropriate. Country-specific job boards are not required.

Consult [official institution websites and vacancy portals](nordic-institution-portals.md) and its [structured CSV](nordic-institution-portals.csv). Use the vacancy routes before searching solely via aggregators. Follow institution-linked ATS or shared public recruitment to the specific employer and verify the original active role. If no stable route is confirmed, search the official domain with local-language terms and document unresolved or inaccessible coverage, not absence of vacancies.

## Search procedure and stopping rules

1. Confirm the effective Nordic country list (all five by default or the explicit subset), the research topics, methods where relevant, search mode, user target and hard filters. Reuse explicit interests; confirm any fields proposed from a CV before searching. Funded and self-funded projects are included by default; unknown funding is allowed unless it conflicts with a hard filter.
2. Build an institution and discovery-platform ledger for all selected countries. Investigate relevant universities, research institutes, university hospitals and industrial doctoral partners through official institutional vacancies, confirmed recruitment systems and doctoral project/call pages. Search English and relevant local-language equivalents and research synonyms, including transferable methods and related interdisciplinary applications. Do not assume a platform or country is applicable without checking scope.
3. Investigate all applicable approved discovery platforms using appropriate queries or country filters. Record actual queries, date, sources, country, duplicate discoveries, inaccessible routes and outcome. Record not-applicable sources with the reason; they are not missed coverage. Treat blocked pages as incomplete/inaccessible, not evidence that no vacancies exist.
4. Work in meaningful batches: verify the official active ad, relevance, hard discovery filters and unique identity; assess mandatory eligibility and fit immediately when candidate assessment is requested. Record distinct verified relevant discoveries separately from qualifying matches. Keep rejected assessments and unverified leads in private working records with reasons, not delivered vacancy rows.
5. Apply the mode-specific counting rule:
   - **Search-only:** count distinct verified active relevant opportunities satisfying hard discovery filters. Default target 50 across all selected countries.
   - **Candidate assessment:** count distinct verified active relevant opportunities satisfying hard filters, confirmed eligible for the candidate, definitive fit at least 60%, and evidence coverage at least 80%. Default target 50 qualifying matches across all selected countries. Unknown eligibility, provisional scores, definitive scores below 60, ineligible candidates and unverified leads do not consume the target. Continue beyond the first 50 verified advertisements if necessary.
6. Do not stop just because the target is reached in one country. Investigate every selected country and all applicable approved discovery platforms, or record actual attempts and blockers. Prioritize relevant institutional sources without requiring exhaustive institution coverage. Finish the current search batch, include **all** qualifying results found (even more than the target), and do not invent, duplicate, discard qualifying records to cap the total, or quietly widen the scope.
7. Recheck official vacancy status, deadlines, eligibility evidence and deduplication before delivery. If final verification reduces the count below the target, continue where feasible. If the target cannot be reached because relevant sources are reasonably exhausted, return a documented **justified shortfall** specifying countries/sources checked and what remains. If a blocked essential source, unavailable tool, interrupted execution or incomplete candidate evidence prevents completion, mark the run **partial/interrupted** and retain a checkpoint. Do not promote a partial search to a completed baseline. A target-met run is not an exhaustive search; report coverage limitations independently.

## Inclusion and official verification

Require all of the following for a counted search-only vacancy or a candidate-assessed discovery:

- A current official vacancy or project page confirming an individually advertised PhD project, doctoral researcher/candidate position or an official open doctoral cohort call explicitly advertising available places. An official partner or institution-linked employer recruitment portal qualifies when the actual advert is verifiable.
- A host institution and location within the selected countries, with employer, degree-awarding institution and partner arrangements identified where relevant and documented.
- A specific research topic, duties or defined cohort research scope establishing relevance to confirmed interests.
- A currently open application route, confirmed by a future published deadline and active route, or explicit current rolling/open recruitment evidence. An undated historic advert, expired deadline, closed application portal, general future announcement or inferred acceptance is insufficient.
- Verified compliance with explicit hard discovery filters. If a critical filter is unresolved, retain a private unverified lead until it can be resolved. A published funding amount is not a requirement unless explicitly relevant to a hard filter.

Include funded, partially funded and self-funded specific advertised projects. Unknown funding is permitted when no funding hard filter is specified, but do not assume unknown means funded or self-funded. General doctoral programme admissions, generic degree directory entries, speculative supervisor leads, general scholarships without an advertised doctoral place, unrelated research/teaching positions, postdocs and expired or closed calls are excluded.

Prefer the official employer/project advert and official application portal for deadlines and requirements. Use official programme or university policy pages for additional requirements. Record conflicting dates, resolve from authoritative evidence, or withhold verification if unresolved. Preserve original source wording and translated English summaries where relevant. Keep official direct application and vacancy URLs separately when they differ; don't invent a date or URL. Validate degree-awarding/partnership arrangements where relevant.

## Deduplication

Use these priorities and store the stable key unchanged across runs:

1. Institution-scoped official vacancy ID or reference number.
2. Canonical official vacancy URL, stripping only non-identifying tracking parameters and preserving requisition identifiers.
3. Normalized title + institution with manual collision review using deadline, research topic, project reference, employer and partner institution details.

One joint project listed by multiple partners or aggregators counts once. Do not merge distinct projects merely because titles match. One cohort call counts once even if multiple seats are advertised; record the published seat count, not duplicate rows. If separately advertised projects/positions have verifiable independent identities, count those separately instead of double-counting the parent call. Preserve alternate URLs, official IDs and deduplication decisions privately. Do not count uncertain collisions before resolving them.

## Coverage statuses and private records

For each source and institution record one of:

- **Searched with verified relevant vacancies:** relevant content was checked and distinct verified discoveries were found (candidate qualification measured separately).
- **Searched with no verified relevant vacancy:** documented relevant queries did not produce verifiable discoveries; this is not proof no vacancy exists.
- **Incomplete/inaccessible:** a source or relevant institution could not be adequately checked; explain reason and any alternative attempted.
- **Not reached:** present in institution inventory but not yet checked at the stopping point.
- **Not applicable:** source/institution does not cover selected countries, discipline or vacancy type; record evidence.

Record discovered leads, unique verified relevant vacancies, duplicate discoveries, exclusion reasons, qualifying results and any next sources or institutional units. Deliver aggregate counts and coverage/source-level evidence only for nonqualifying or unverified records; retain their individual identifiers, URLs and assessment decisions in private working records. Do not count private rejected assessments as matches. Keep target attainment, actual geographic/platform investigation, limitations, and full/exhaustive institutional coverage separate in the summary.

Consult [Nordic non-university research employers](nordic-research-institutes.md) and [funding sources](nordic-funding-sources.md) to expand topical coverage. Verify actual official vacancies, appointments or supervision/funding evidence; do not treat a general funding scheme as an open vacancy.
