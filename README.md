# Nordic Academic Skills

**Created by Meroe Asgharbeigi | [Apply to Scandinavia](https://t.me/applytoscandinavian)**

A reusable academic application toolkit for applicants, researchers and academic advisers. Use standalone AI skills to discover master's programmes, PhD positions, postdoctoral research appointments and academic supervisors, and to prepare evidence-based CVs, motivation letters and PhD correspondence.

## Why I built Academic Skills

I'm Meroe Asgharbeigi, and I created this project through my work with **Apply to Scandinavia** to help students, researchers and graduates who want to pursue academic opportunities. Applying to universities and research positions can be an overwhelming process, especially when you are navigating an unfamiliar education system and do not have easy access to reliable guidance.

I wanted to make that process more accessible. Academic Skills brings the steps applicants often struggle with — finding suitable opportunities, checking eligibility and funding, understanding application requirements, and preparing personalized CVs, motivation letters and supervisor correspondence — into a set of practical, reusable AI skills.

My goal is to help people make informed decisions, save time and prepare stronger, honest applications based on their own academic achievements and ambitions. Whether someone is applying for a master's degree, a PhD or a postdoctoral position, they should have a clearer starting point and the confidence to navigate the process independently.

**Nordic edition:** Denmark, Sweden, Norway, Finland and Iceland. Discovery searches all five by default; choose a smaller subset if you prefer.

This repository is the portable instruction library for [Apply to Scandinavia](https://t.me/applytoscandinavian), not an autonomous agent. Each skill can be used independently in a compatible AI environment. The separate [Nordic Academic Agent](https://github.com/meroebeigi/nordic-academic-agent) repository contains the Python implementation, automation development, tests and demos.

[Why I built Academic Skills](#why-i-built-academic-skills) · [Choose your edition](#choose-your-edition) · [How to use](#how-to-use) · [Skills](#skills) · [Copy-ready prompts](#copy-ready-prompts) · [Search sources](#search-sources) · [Workflows](#workflows)

## Choose your edition

| Branch | Scope |
| --- | --- |
| [main](https://github.com/meroebeigi/academic-skills/tree/main) | General edition: explicitly selected European countries |
| [nordic-academic-skills](https://github.com/meroebeigi/academic-skills/tree/nordic-academic-skills) | Denmark, Sweden, Norway, Finland and Iceland; all five by default, or a selected subset |

Both editions have the same seven standalone skills and four workflows. The Nordic edition specializes regional sources and application guidance. Use one edition consistently for a search.

## How to use

### 1. Get the skills

Clone this edition, or download its ZIP from GitHub using **Code → Download ZIP** on the selected branch.

```sh
git clone --branch nordic-academic-skills --single-branch https://github.com/meroebeigi/academic-skills.git
```

Open the skill folder you need. Each package includes a `SKILL.md` and may include `references/` for detailed rules and `assets/` for templates. Keep the entire folder together so the AI can follow its methods and output requirements.

### 2. Load a skill into your AI environment

| Environment | How to use |
| --- | --- |
| Codex | Install or add the complete skill folder using your Codex environment's supported skill-loading mechanism, then invoke the skill using `$skill-name` in a chat prompt. |
| ChatGPT, Claude or another AI assistant | Use its supported skill/project mechanism, or provide the complete skill instructions and referenced resources as files or accessible repository content. Ask the assistant to follow the selected `SKILL.md`. The `$` prefix is a Codex convention; it is not required for a manually supplied skill. |

Simply cloning a repository does not install a skill. In a Codex setup using the user skill directory, copy the complete skill folder into the configured skills location (commonly `~/.codex/skills/` or `%USERPROFILE%\.codex\skills\`, or `CODEX_HOME/skills` if configured). Follow the host's supported installation steps rather than merging files from different editions into an existing skill.

The AI environment must have appropriate web research, calculations and document-generation capabilities. If a capability is unavailable, the skill must report the limitation and not claim verification or files it did not produce. **No Python installation is required to use these instructions.**

### 3. Choose a mode and run the prompt

- **Search-only:** find verified opportunities or researchers without providing a CV. No personal eligibility or compatibility scores are assigned.
- **Candidate assessment:** provide your academic background privately and confirm your research/study interests. The skill evaluates documented compatibility and mandatory eligibility independently. Additional evidence is requested only when needed.
- **Application preparation or review:** supply the selected target, official application requirements and the relevant candidate evidence. Review and approve the proposed content where required.

Choose one of the [seven skills](#skills), copy its prompt below, replace the bracketed fields with your own details and attach the required documents privately. Optional preferences can be left unspecified. You can run a single skill without running a workflow.

Example of a minimal Codex request:

```text
Use $find-phd-positions in search-only mode.
Search all five Nordic countries for funded doctoral vacancies in fluid mechanics and computational modelling.
Return verified opportunities, official links, deadlines and search coverage in Excel and CSV.
```

### 4. Review the results

Check official requirements, sources, limitations, missing evidence and next actions before applying. You decide which opportunities or researchers to select, which documents to approve, and whether to contact or submit independently. Do not upload personal records or application materials to the public repository.

## Skills

| Skill / prompt | What it delivers | Instructions |
| --- | --- | --- |
| [`find-phd-positions`](#find-phd-positions) | Verified PhD vacancies; sourced Excel/CSV | [Open skill](skills/discovery/find-phd-positions/SKILL.md) |
| [`find-postdoc-positions`](#find-postdoc-positions) | Verified postdoctoral roles; Excel/CSV | [Open skill](skills/discovery/find-postdoc-positions/SKILL.md) |
| [`find-masters-programs`](#find-masters-programs) | Master's discovery, admission, costs and scholarships; Excel/CSV | [Open skill](skills/discovery/find-masters-programs/SKILL.md) |
| [`find-academic-supervisors`](#find-academic-supervisors) | Supervisor/host shortlist, research evidence and private tracker; Excel/CSV | [Open skill](skills/discovery/find-academic-supervisors/SKILL.md) |
| [`tailor-resume`](#tailor-resume) | Academic CV, gap analysis and change log; Word/PDF | [Open skill](skills/applications/tailor-resume/SKILL.md) |
| [`write-motivation-letter`](#write-motivation-letter) | Genuine motivation letter, review and source assessment; Word/PDF | [Open skill](skills/applications/write-motivation-letter/SKILL.md) |
| [`draft-phd-supervisor-emails`](#draft-phd-supervisor-emails) | Draft-only PhD inquiries and correspondence; Word/PDF | [Open skill](skills/outreach/draft-phd-supervisor-emails/SKILL.md) |

## Search targets

| Discovery skill | Search-only | Candidate assessment |
| --- | --- | --- |
| PhD positions | 50 verified relevant vacancies | 50 confirmed eligible qualifying matches |
| Postdoc positions | 50 verified relevant vacancies | 50 confirmed qualifying matches; conditional opportunities separate |
| Master's programmes | Comprehensive, no numerical cap | Comprehensive, no numerical cap; conditional opportunities separate |
| Academic supervisors | Comprehensive by default; focused search targets 50 distinct verified relevant researchers total | Comprehensive or focused target of 50 distinct qualifying researchers total |

The target is across the selected countries, not per country. Finish the current batch and retain qualifying surplus. Search all applicable sources required by the selected skill, report actual coverage and justify shortfalls; never pad a report with unverified results. Assessment uses documented match (≥60%) and evidence coverage (≥80%) as qualifying thresholds, independently of mandatory eligibility and hard filters. Match is not a probability of admission, hiring or supervision.

## Copy-ready prompts

Each prompt uses the exact skill name and its supported modes. Copy only the prompt for your selected task. Replace the bracketed options; search-only does not require applicant documents.

### find-phd-positions

[Read the complete skill instructions](skills/discovery/find-phd-positions/SKILL.md)

**When to use:** Find active advertised PhD projects, doctoral researcher positions and open doctoral cohort calls. Includes funded and self-funded opportunities (unknown funding is labelled), not generic programme leads.

**Provide:** Selected countries, research topics/methods, funding and other hard filters; CV or academic profile only for candidate assessment. Confirm inferred research interests.

**Receive:** English Excel and CSV results, verified official URLs, deadlines, funding, eligibility/match where applicable, aggregate exclusions and source coverage.

**Copy-ready prompt**

```text
Use $find-phd-positions.

Countries: [all five Nordic countries by default / specify a Nordic subset]
Research topics and methods: [your interests, or ask me to confirm proposed directions from my CV]
Mode: [search-only without documents / candidate assessment with my CV or academic profile]
Funding and other hard filters: [funded, self-funded, both, or other requirements; location/timing, or none]

Find active advertised PhD projects, doctoral researcher vacancies and open cohort calls.
Search English and relevant local-language sources; verify the official vacancy, deadline, funding and requirements. Include unknown funding unless my filters require confirmation.
Target 50 verified relevant vacancies in search-only mode or 50 verified eligible qualifying matches in assessment mode (match ≥60%, evidence coverage ≥80%).
Finish the current batch, return all qualifying results including surplus, or explain a justified shortfall.
Deliver English Excel and CSV, verified source links, aggregate exclusions and coverage; no CV tailoring, outreach or submission.
```

[Back to skills](#skills)

### find-postdoc-positions

[Read the complete skill instructions](skills/discovery/find-postdoc-positions/SKILL.md)

**When to use:** Find advertised postdoctoral and equivalent research fellow, scientist, associate or industrial research roles requiring a PhD. Includes salaried appointments, specific funded fellowships and verified roles with unknown compensation; excludes appointments requiring applicants to secure their own external funding and senior academic appointments.

**Provide:** Selected countries, research interests, funding/timing constraints; academic CV first for assessment, doctoral award/timing and other evidence as needed. Pending PhD only when explicitly permitted.

**Receive:** English Excel and CSV; verified opportunities, research-first fit and priority when assessed, eligibility labels and separate conditional matches, funding and coverage.

**Copy-ready prompt**

```text
Use $find-postdoc-positions.

Countries: [all five Nordic countries by default / specify a Nordic subset]
Research topics/methods: [confirmed fields; if inferred, propose directions for my approval]
Mode: [search-only without CV / candidate assessment with attached academic CV]
Degree status: [completed / pending, if assessment]
Hard filters: [funding, timing, location or none]
Optional preferences: [country, role, terms, duration or none]

Find current advertised postdocs and equivalent PhD-required research appointments.
Include salaried roles, specific funded fellowships and verified vacancies with unknown compensation; verify official eligibility, doctoral completion rules and research requirements.
Search English and relevant local-language sources. Target 50 verified relevant vacancies in search-only or 50 confirmed qualifying matches in assessment (match ≥60%, evidence coverage ≥80%); separate conditional opportunities and never count them toward 50.
Evaluate research contributions and independence, research fit and research-first priority only when assessing. Finish the batch and retain all qualifying results.
Return English Excel and CSV, aggregate exclusions, verification and source coverage; do not contact anyone.
```

[Back to skills](#skills)

### find-masters-programs

[Read the complete skill instructions](skills/discovery/find-masters-programs/SKILL.md)

**When to use:** Discover full-time, on-campus master's programmes (including recognized joint and Erasmus Mundus degrees) for the chosen intake. English-taught by default; additional languages on request.

**Provide:** Countries, intake/year, confirmed fields, preferences or hard filters. CV and relevant transcripts for general or detailed assessment; no documents needed for search-only.

**Receive:** English Excel and CSV, programmes, admission prerequisites, language/grade assessment where applicable, independent scholarships, costs, document checklists and coverage. No university rankings.

**Copy-ready prompt**

```text
Use $find-masters-programs.

Countries: [all five Nordic countries by default / specify a Nordic subset]
Intake/year: [e.g. autumn 2027]
Study fields: [confirmed topics; infer from my academic evidence only with my confirmation]
Mode: [search-only / general assessment / detailed assessment with my CV and transcripts]
Teaching language: [English by default / additional languages]
Hard filters: [or none]
Optional budget, funding or country preferences: [or none]

Search full-time on-campus master's programmes, including joint and Erasmus Mundus degrees, across every relevant recognized institution with no numerical cap.
Use official university and national admission platforms; verify the programme, eligibility, prerequisites, grade and language requirements, deadlines, tuition, study costs, scholarships independently and required documents.
In assessment mode use the balanced compatibility and priority models unless I choose others; separate verified qualifying and conditional opportunities (match ≥60%, evidence coverage ≥80%).
Deliver English Excel and CSV with source links, coverage and aggregate exclusions, explain partial coverage, do not rank universities or submit applications.
```

[Back to skills](#skills)

### find-academic-supervisors

[Read the complete skill instructions](skills/discovery/find-academic-supervisors/SKILL.md)

**When to use:** Discover verified potential PhD supervisors and postdoctoral research hosts in academic or industrial research institutions, including those without an advertised vacancy. Comprehensive or focused search.

**Provide:** Countries, desired supervision/hosting role, research topics/methods and preferences; academic CV for candidate assessment. Optional private relationship tracker.

**Receive:** English Excel and CSV; deduplicated, role-labelled shortlist; research contributions, group/project evidence, official contact information, scientific fit and outreach priority when assessed; optional authorized tracker update.

**Copy-ready prompt**

```text
Use $find-academic-supervisors.

Countries: [all five Nordic countries by default / specify a Nordic subset]
Purpose: [PhD supervisors / postdoctoral research hosts / both]
Research directions and methods: [confirmed topics; propose directions for my approval if inferred from CV]
Mode: [search-only / candidate assessment with academic CV]
Search depth: [comprehensive, no cap / focused, target 50 distinct qualifying researchers total]
Hard filters/preferences: [recruitment, funding, country, timing or none]

Search academic and industrial research institutions in English and relevant local languages.
Verify current appointment, supervision/hosting authority, recruitment and funding independently, professional contacts, group capabilities, projects and relevant research contributions (aim for three to five from the past five years, with justified exceptions).
Include potential researchers and unknown funding unless explicitly excluded.
In assessment mode use separate role-specific compatibility and research-first outreach priority (match ≥60%, evidence coverage ≥80%); do not use reputation or bibliometric rankings.
Deliver English Excel and CSV, a deduplicated role-labelled shortlist, source coverage and aggregate exclusions. Update my private relationship tracker only if supplied and authorized. Do not draft or contact anyone.
```

[Back to skills](#skills)

### tailor-resume

[Read the complete skill instructions](skills/applications/tailor-resume/SKILL.md)

**When to use:** Create a master academic CV, improve an existing CV or tailor separate versions to master's, PhD, postdoctoral and research appointments. Not for general commercial resumes.

**Provide:** Existing CV or academic profile; additional supporting evidence as needed. For tailoring, selected official opportunity requirements and submission format/limits.

**Receive:** Editable Word and matching PDF by default, optional LaTeX or mandatory official format, separate candidate/requirement assessment, skills and evidence gaps, change log and development roadmap. Opening Professional Summary unless a mandatory template prohibits it.

Optional LaTeX template: [PDF preview](skills/applications/tailor-resume/assets/academic-cv.pdf) · [Editable source](skills/applications/tailor-resume/assets/academic-cv.tex) · [Required class file](skills/applications/tailor-resume/assets/cvhari.cls). Use the files together and compile/inspect the CV if the host supports it.

**Copy-ready prompt**

```text
Use $tailor-resume.

Mode: [create a master CV / improve my existing CV / tailor a separate CV to a selected academic opportunity]
Target: [official URL or attachment, country, institution, opportunity ID, if tailoring]
Candidate evidence: [attached CV/profile and supporting documents as needed]
Requirements: [official page limit, format, language or template; otherwise academic defaults]

Check the official instructions and AI-assistance rules. Ask focused questions for missing evidence; confirm any proposed research directions.
Include a Professional Summary at the beginning unless prohibited by the mandatory template. Map mandatory and desirable requirements to supported direct and transferable competencies, including confirmed skills gaps and missing evidence.
Only paraphrase, clarify and strategically reorder documented or confirmed facts; never invent grades, qualifications, achievements, publication status or experience.
Preserve my private master and independent tailored versions.
Deliver editable Word and matching PDF (or official format; optional LaTeX), separate comprehensive requirement/gap assessment, change log and development roadmap. Do not upload externally, contact referees or submit.
```

[Back to skills](#skills)

### write-motivation-letter

[Read the complete skill instructions](skills/applications/write-motivation-letter/SKILL.md)

**When to use:** Create, improve, tailor or critically review a genuine academic motivation letter. If the official prompt calls for an SOP or cover letter instead, identify it and stop that drafting stage; those separate skills are planned.

**Provide:** CV/profile, selected target's official prompt, limits, candidate-authored motivations, research/teaching contributions, strengths, weaknesses and future goals. Interview and explicit approval of narrative and scientific connections precede drafting.

**Receive:** Approved editable Word and matching PDF by default, separate paragraph-level assessment, weighted quality and evidence coverage, source verification and revision report. Review-only produces critique, not an automatic rewrite.

Official limits take precedence. When none apply, the flexible default body lengths are master's 500–750 words, PhD 400–600, postdoc 500–700, other research positions 400–600.

**Copy-ready prompt**

```text
Use $write-motivation-letter.

Mode: [create / improve existing / tailor / critical review only]
Target: [official application instructions, opportunity ID and document prompt]
Candidate evidence: [CV, existing draft if relevant, publications or projects, research and teaching experience]
Constraints: [official word/page limit, questions, language and format]

First classify the actual document: motivation letter, SOP, academic cover letter or other. If an unavailable separate skill is required, explain the missing stage instead of substituting a motivation letter.
Verify AI-assistance rules and ask targeted questions about my genuine motivation, relevant outputs, individual contributions, why I am a suitable candidate, weaknesses and future goals.
Investigate confirmed institutional features and one or two relevant verified publications or research projects; explain strengths/gaps and propose truthful narrative and scientific links.
Wait for my explicit approval of the narrative and scientific connections BEFORE drafting or substantively rewriting. Follow official limits and include authentic future goals.
Deliver editable Word and matching PDF with separate assessment/source verification and revision report, quality score and evidence coverage. Review-only returns critique, not automatic rewriting. Never submit.
```

[Back to skills](#skills)

### draft-phd-supervisor-emails

[Read the complete skill instructions](skills/outreach/draft-phd-supervisor-emails/SKILL.md)

**When to use:** Draft or review targeted PhD supervision inquiries, permitted unanswered follow-up, actual replies and meeting correspondence. Prefer explicitly selected verified researcher IDs from supervisor discovery; manual targets may be independently verified. Not postdoc-host outreach.

**Provide:** Academic CV, confirmed interests, selected PhD supervisor IDs or official targets, inquiry purpose, funding/attachment preferences; actual correspondence and sent dates for reply/follow-up. Approve strategy and scientific links explicitly before drafting.

**Receive:** Consolidated editable Word and PDF collection, separate assessment/source report, quality and evidence coverage, authorized private tracker update. At most one unanswered follow-up after 10–14 calendar days from confirmed sending, when permitted. Draft-only.

**Copy-ready prompt**

```text
Use $draft-phd-supervisor-emails.

Mode: [initial / improve or tailor / unanswered follow-up / actual reply / meeting / critical review]
Selected PhD supervisors: [verified IDs from find-academic-supervisors, or manual official targets]
Candidate evidence: [CV, confirmed research interests, relevant contributions]
Purpose: [specific inquiry; funding and attachment preferences]
Signature: [preferred name and professional details]
Actual correspondence and sent dates: [if applicable]

Verify current academic role, supervision authority, official contact instructions, recruitment/funding and relevant scientific work.
Propose one clear inquiry and specific evidence-based scientific connection for each selected recipient. Wait for my explicit approval before drafting.
Keep initial emails concise, research-driven and personalized; recommend attaching the appropriate CV without falsely claiming attachments.
For an unanswered follow-up, draft only when permitted, after 10–14 calendar days from confirmed sending, and at most once without a response.
Provide a consolidated Word and PDF collection, separate assessment/source report with quality and evidence coverage, and an authorized private tracker update. Never send, create mailbox drafts, schedule or automatically follow up.
```

[Back to skills](#skills)

## Search sources

The Nordic edition maintains a [named inventory of higher-education institutions](skills/discovery/find-phd-positions/references/nordic-institutions.md) and an [official institution website and vacancy portal directory](skills/discovery/find-phd-positions/references/nordic-institution-portals.md) ([CSV](skills/discovery/find-phd-positions/references/nordic-institution-portals.csv)) covering the five countries. The inventory includes recognized universities, university colleges, universities of applied sciences and relevant specialist institutions. Reconcile it with current official directories; an institution's inclusion is not proof of doctoral authority, vacancy status or eligibility.

| Research task | Starting sources |
| --- | --- |
| PhD vacancies | [EURAXESS](https://euraxess.ec.europa.eu/jobs/search), [Academic Positions](https://academicpositions.com/find-jobs), [FindAPhD](https://www.findaphd.com/PhDs/), [PhDScanner](https://www.phdscanner.com/), [Nature Careers](https://www.nature.com/naturecareers/), [jobs.ac.uk](https://www.jobs.ac.uk/), [AcademicTransfer](https://www.academictransfer.com/) and institutional vacancies; see the [PhD source guide](skills/discovery/find-phd-positions/references/search-sources.md). |
| Doctoral programme leads | [PhDportal](https://www.phdportal.com/) and official doctoral programmes. Programme listings alone do not count as verified vacancies. |
| Postdoc vacancies | EURAXESS, Academic Positions, Nature Careers, jobs.ac.uk, AcademicTransfer, ResearchGate Jobs, EURES, official employers, institutes and funders; see the [postdoc source guide](skills/discovery/find-postdoc-positions/references/search-sources.md). |
| Master's programmes | Official university catalogues, recognized institution directories, authorized national admission platforms, joint/Erasmus Mundus and official scholarship administrators; see the [master's source guide](skills/discovery/find-masters-programs/references/search-sources.md). |
| Academic supervisors | Official faculty/department/group and industrial research directories, original scholarly contributions, project/funder portals and academic repositories; see the [supervisor source guide](skills/discovery/find-academic-supervisors/references/search-sources.md). |

Use discovery platforms for leads; reverify actual vacancies, programmes, deadlines, eligibility, funding and researcher roles against authoritative sources. Record inaccessible sources and limits, not invented links or false zero-result claims.

## Evidence, privacy and approval

- Use confirmed candidate facts only; never invent grades, qualifications, publications, roles, skills or experience.
- Verify current official criteria, claim-specific sources and check dates. Separate fit, eligibility, priority, quality and evidence coverage.
- Check institution-specific AI-assistance, authorship, disclosure, format and application instructions. If drafting is prohibited or a required document skill is unavailable, explain what is blocked and continue only with permitted assistance.
- Obtain approval of material candidate narrative, scientific connections and appropriate outreach strategy before drafting when required. User review is not permission to send or submit.
- Keep private applicant documents, evidence, correspondence, tracker records and credentials outside Git. Only share externally with explicit authorization.
- No automatic email sending, mailbox drafts, meeting scheduling, unattended follow-up, application submission or background monitoring.

## Planned standalone skills

| Skill | Status |
| --- | --- |
| `write-statement-of-purpose` | Planned, not implemented |
| `write-academic-cover-letter` | Planned, not implemented |
| `prepare-academic-interview` | Planned, not implemented |

Identify the actual required document by the official prompt. If an SOP or academic cover letter is required, do not substitute a motivation letter or claim application readiness while the required stage is pending.

## Workflows

| Workflow | What happens |
| --- | --- |
| [PhD vacancy and application](workflows/find-positions-and-tailor-cv/SKILL.md) | Find/verify PhDs → select → research dossier/checklist → approved personalized documents and optional PhD outreach → readiness/tracking/feedback |
| [Postdoc vacancy and application](workflows/find-postdocs-and-prepare-application/SKILL.md) | Find/verify postdocs → select → research contribution/independence and eligibility → personalized documents/readiness/tracking; cover-letter skill planned |
| [Master's programme and application](workflows/find-masters-and-prepare-application/SKILL.md) | Find/verify programmes → select → curriculum/admission/independent scholarship dossier → personalized documents/readiness/tracking |
| [Supervisor discovery and outreach](workflows/academic-application-workflow/SKILL.md) | Find supervisors/hosts → applicant selects verified PhD recipients → CV/confirmed interests → verify and approve inquiry/scientific link → draft and review → independent private tracker; postdoc hosts discovery only |

All four workflows use a [shared methodology](workflows/shared/workflow-methodology.md) with flexible entry, explicit selection and approval, verified dossier/checklist, evidence-based personalization, versioned profile, QA and continuous user-controlled tracking. Each workflow has a **separate private applicant workspace** (independent profile, evidence, documents and tracker); shared instructions do not imply shared data. Application workflows use adaptive preparation readiness (default ≥80 quality and ≥80 evidence coverage, mandatory gates independent), not admission probability. Supervisor outreach uses its own rubric and tracker, not application-readiness scoring. See [workspace structure](workflows/shared/workspace-management.md) and [readiness rubric](workflows/shared/application-readiness.md).

See the [workflow guide](workflows/README.md) for multi-stage usage and the [handoff contract](workflows/HANDOFF.md) for selection and approval gates. A workflow is optional; each skill above can be used alone.

## Repository structure

```text
academic-skills/
├── skills/
│   ├── discovery/
│   │   ├── find-phd-positions/
│   │   ├── find-postdoc-positions/
│   │   ├── find-masters-programs/
│   │   └── find-academic-supervisors/
│   ├── applications/
│   │   ├── tailor-resume/
│   │   └── write-motivation-letter/
│   └── outreach/
│       └── draft-phd-supervisor-emails/
├── workflows/
├── CONTRIBUTING.md
└── README.md
```

Read the [detailed standalone skill guide](skills/README.md) for the full methodological contracts and the [maintenance guidelines](CONTRIBUTING.md) before updating the independently usable skill packages. Python implementations, automated tests and agent development are maintained separately in [nordic-academic-agent](https://github.com/meroebeigi/nordic-academic-agent).

## About the project

**Apply to Scandinavia** is the community behind this project. Connect with us for academic application guidance, updates and discussion.

[Telegram channel](https://t.me/applytoscandinavian) · [Discussion group](https://t.me/applydenmarkfinland) · [Instagram](https://instagram.com/applytoscandinavian)

## License

A reuse license has not yet been selected.
