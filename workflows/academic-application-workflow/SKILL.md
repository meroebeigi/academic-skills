---
name: academic-application-workflow
description: Create a LaTeX master CV or use an existing CV, find potential PhD supervisors, and draft an initial email and one follow-up for selected professors.
---

# Find professors and prepare outreach

Use the candidate's existing files and decisions when available. Ask the missing intake questions together. Keep candidate files private and use research topics and methods as web search terms. Load the named companion skills from the installed skills or from their category folders in this repository.

1. **Create or bring the master CV.** Reuse the applicant’s existing CV if supplied. For a new CV, load `tailor-resume` and follow its master CV instructions using the LaTeX template bundled with that skill. In a repository checkout, find it under `skills/applications/tailor-resume/`.
2. **Find professors.** Ask for the research questions or methods, a named target country or explicitly selected countries, and any hard constraints. This workflow focuses on Denmark, Finland, Norway, and Sweden. Start with one country by default and include other named countries when requested. Ask the applicant to narrow a broad or worldwide request before searching. Offer focused and comprehensive search modes. Use comprehensive coverage and up to 50 candidates per country by default if the applicant has no preference. Run `discovery/find-academic-supervisors` with the CV and search brief. Return the sourced Excel shortlist with verified profiles, research fit, and coverage.
3. **Select recipients.** Ask which professors to contact, the main inquiry, and the preferred signature. Pass only the selected rows, preserving their IDs and source links, to `outreach/draft-phd-supervisor-emails`. Produce one personalized initial email and one conditional follow-up per verified selected professor. For a first outreach package, label the second draft **Use only if the initial email is sent and receives no reply**. Base it on the planned initial email, omit any send date, and identify it as a draft. If the initial email was already sent, use the actual thread and follow the companion skill's conversation-history checks. Skip a follow-up when the professor replied or already received one.
4. **Deliver the drafts.** Return the Word document with both drafts and source notes for each verified selected professor. List selected rows that could not be verified and why. The applicant reviews and sends any messages.

Resume from a supplied CV or verified shortlist when available. For advertised PhD and postdoctoral vacancies, use `$find-positions-and-tailor-cv`.
