---
name: find-positions-and-tailor-cv
description: Find current PhD and postdoc openings, assess candidate alignment, eligibility, and skill gaps against each posting, and tailor a separate CV for applicant-selected positions.
---

# Find PhD or postdoc positions and tailor the CV

## Gather the search brief

Ask together for missing essentials. Obtain a readable CV or evidence-based profile, PhD or postdoc target (or both), research topics and methods, and a named target country or explicitly selected countries. The workflow focuses on Denmark, Finland, Norway, and Sweden. Start with one country by default, include other named countries when requested, and narrow broad or worldwide requests before searching. Ask whether funding, start date, work location, or other practical constraints are hard filters. Reuse supplied preferences. If the applicant already has postings, start with verification and assessment. Keep candidate files private and search using discipline, role, and method terms.

## Find and verify openings

Start with [EURAXESS](https://euraxess.ec.europa.eu/jobs/search) and [Academic Positions](https://academicpositions.com/find-jobs) for both role types. Add [FindAPhD](https://www.findaphd.com/PhDs/) for doctoral searches and [Jobbnorge](https://www.jobbnorge.no/en/available-jobs) when Norway is in scope. Filter by selected country and role level, then check relevant university and lab careers pages for openings missed by the boards. Record the sources searched and any coverage limits. Use the original institution's posting to check that applications are open, identify the deadline and time zone where stated, and verify application requirements and funding. Deduplicate by official URL or vacancy ID. Record the date checked. Mark rolling deadlines and unspecified details accordingly. List leads without a current official source separately. If browsing is unavailable, state what could be assessed from supplied posting text and which openings need verification.

## Assess fit and chances

For each role, compare the actual description with the candidate's evidence. Map important research topics, methods, responsibilities, and qualifications to specific candidate experience. Label each as direct overlap, transferable experience, missing evidence, or a confirmed gap. Distinguish mandatory eligibility criteria from preferred skills and report eligibility as seems met, needs verification, or does not meet, with the supporting reason. Explain which gaps could be addressed before applying and which requirements are fixed.

Assess how competitive the application appears from the available evidence with a qualitative rating of strong, plausible, stretch, or insufficient evidence. Explain the rating with the strongest overlap and the limiting requirement or gap. A confirmed mandatory eligibility gap makes the candidate ineligible regardless of research fit. Do not assign numerical odds or infer applicant-pool strength, interview chances, or selection decisions from the posting.

## Deliver the shortlist and tailor selected CVs

Return an Excel shortlist with titles, institutions, countries, funding when stated, deadlines, date checked, official links, eligibility, alignment evidence, gaps, and the qualitative assessment. Add a criteria-to-evidence sheet when a row cannot explain the assessment clearly. If Excel export is unavailable, return the sourced results as a table and report the export status.

Ask the applicant which postings to pursue unless they already selected them. For each selection, pass the master CV, official posting, and evidence assessment to `applications/tailor-resume`. Save a separate CV per role and preserve the master. Supply editable LaTeX and a compiled PDF where available, honoring the employer's required submission format. If the candidate starts without a master CV, use their verified notes to establish one and reuse the bundled LaTeX template if available. Keep gaps and fit assessments in the shortlist or review notes. Deliver the artifacts for applicant review.

## Weekly runs

When invoked from a scheduled task, reuse the saved CV, countries, filters, and prior shortlist if accessible. Compare by vacancy ID or canonical URL. Report new verified openings and material changes to deadlines, eligibility, or status. If the previous shortlist is unavailable, state that and establish a baseline. If the CV is unavailable, report the missing input. Tailor only applicant-selected postings or matches that satisfy an expressly authorized selection rule. Save dated outputs and preserve the master CV and prior drafts. Follow the scheduled task’s stopping condition.
