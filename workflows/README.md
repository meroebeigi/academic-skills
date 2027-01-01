# Nordic Academic Workflows

Combine standalone academic skills into a guided, applicant-controlled process, from verified opportunity discovery to selected application documents or approved PhD correspondence.

Created by **Meroe Asgharbeigi** through [Apply to Scandinavia](https://t.me/applytoscandinavian), to help applicants navigate unfamiliar academic application systems with accessible, evidence-based guidance.

**Nordic edition:** search Denmark, Sweden, Norway, Finland and Iceland by default, or select an exact subset. Use the general edition for other European countries.

[Choose a workflow](#available-workflows) · [How to use](#how-to-use) · [Approval gates](#approval-gates) · [Copy-ready prompts](#copy-ready-prompts) · [Readiness and quality](#readiness-and-quality) · [Private workspaces](#separate-private-workspaces) · [Tracking](#tracking-and-repeat-searches)

## Skill or workflow?

| Use a standalone skill when… | Use a workflow when… |
| --- | --- |
| You only want to find verified PhD vacancies, programmes or researchers. | You want to discover or verify opportunities, compare them, then prepare selected applications or outreach. |
| You already have one task such as CV improvement, motivation-letter review or a PhD email draft. | You want to connect discovery evidence, selection, target-specific research, document preparation, approvals and tracking in one process. |
| You do not need a coordinated set of stages. | You need to resume a multi-stage application from a private checkpoint and preserve versions, decisions and outstanding requirements. |

A workflow is **not an autonomous agent**. It coordinates the existing skills and has explicit applicant decisions. You can enter at the stage you need and stop after the requested work; you do not have to run every stage.

## Available workflows

| Workflow / prompt | What it delivers | Instructions |
| --- | --- | --- |
| [`find-positions-and-tailor-cv`](#find-positions-and-tailor-cv) | Find or verify PhD vacancies, assess candidacy, and prepare selected applications and optional permitted supervisor inquiry drafts. | [Open workflow](find-positions-and-tailor-cv/SKILL.md) |
| [`find-postdocs-and-prepare-application`](#find-postdocs-and-prepare-application) | Find or verify PhD-required research appointments, assess doctoral eligibility, contributions and independence, then prepare selected applications. | [Open workflow](find-postdocs-and-prepare-application/SKILL.md) |
| [`find-masters-and-prepare-application`](#find-masters-and-prepare-application) | Discover or verify master's programmes and intakes, assess admission and funding independently, then prepare selected applications. | [Open workflow](find-masters-and-prepare-application/SKILL.md) |
| [`academic-application-workflow`](#academic-application-workflow) | Find potential PhD supervisors and postdoctoral hosts; prepare approved, personalized PhD correspondence only for selected appropriate PhD recipients. | [Open workflow](academic-application-workflow/SKILL.md) |

All four workflows can be run independently and use their own private workspace. Read the [standalone skill guide](../skills/README.md) for individual tasks and the [main project README](../README.md) for installation and the project mission.

## How to use

### 1. Load the workflow and companion skills

Clone the edition, or use **Code → Download ZIP** in the selected branch on GitHub.

```sh
git clone --branch nordic-academic-skills --single-branch https://github.com/meroebeigi/academic-skills.git
```

Provide the complete selected workflow folder, `workflows/shared/`, [HANDOFF.md](HANDOFF.md), and all relevant companion skill folders (including `references/` and `assets/`). Keep relative paths together where possible.

| Environment | Invocation |
| --- | --- |
| Codex | Use the supported skill-loading mechanism to make the workflow, companion skills and shared references available; invoke by exact name, e.g. `$find-positions-and-tailor-cv`, in your chat prompt. |
| ChatGPT, Claude or another compatible assistant | Make the complete workflow, references and companion skills available via its supported project/skill mechanism or supply the files directly. Ask it to follow `SKILL.md` and `HANDOFF.md`. The `$` prefix is a Codex convention. |

Cloning alone does not install dependencies. Host web research, calculations, artifact generation and optional private persistence capabilities are required for corresponding stages. Report unavailable tools; no Python or scheduler is required. Agent implementation is separate: [Nordic Academic Agent](https://github.com/meroebeigi/nordic-academic-agent).

### 2. Choose your entry point

| Entry mode | What to provide | Where to stop |
| --- | --- | --- |
| Search-only | Confirmed research/study interests, countries, intake or dates, relevant restrictions. No CV. | Verified shortlist and coverage; no personal fit or eligibility score, no drafting. |
| Discovery and assessment | Search brief plus academic CV/profile (and relevant transcripts for master's assessment), further evidence as needed. | Verified assessed shortlist and reasoned recommendations; wait for explicit target selection. |
| Direct verification | Specific official vacancy/programme links or researcher IDs, relevant evidence if asking for assessment. | Verify only supplied targets; no forced full search or 50-result target. |
| Selected preparation | Explicit selected IDs, official requirements, CV/evidence, confirmed interests and appropriate approvals. | Prepare only supported and approved documents or PhD drafts; report gaps and next actions. |
| Review-only | Existing documents or correspondence and official requirements. | Critical assessment and actionable feedback, no unsolicited rewrite. |
| Resume | Authorized private checkpoint, previous selected IDs, evidence, versions, approvals and actual history. | Reverify changed facts and continue from the requested stage rather than restart. |

### 3. Understand how the workflows connect the skills

```mermaid
flowchart TD
    A["Confirm mode, brief and optional profile"] --> B["Discovery skill: find or verify"]
    B --> C["Verified shortlist and recommendations"]
    C --> D{"Explicit applicant selection?"}
    D -->|No| E["Return completed discovery; wait"]
    D -->|Yes| F["Target dossier and requirements"]
    F --> G{"Requested assistance supported and permitted?"}
    G -->|No| H["Report blocked stage; retain permitted work"]
    G -->|Yes| I["CV as needed; approve narrative or inquiry strategy"]
    I --> J["Selected motivation letter or PhD draft if applicable"]
    J --> K["Quality checks and applicant review"]
    K --> L["Private checkpoint and authorized tracker"]
```

See the [shared methodology](shared/workflow-methodology.md). Valid supplied selections, exact approvals or checkpoints may satisfy the applicable steps. Supervisor discovery for postdoc hosts stops at discovery/tracking; PhD correspondence is draft-only.

### 4. Search depth and assessment

| Discovery | Search-only | Candidate assessment |
| --- | --- | --- |
| PhD | Default 50 verified relevant vacancies | Default 50 verified eligible qualifying matches |
| Postdoc | Default 50 verified relevant vacancies | Default 50 confirmed qualifying matches; conditional opportunities separately |
| Master's | Comprehensive coverage of relevant recognized institutions, no numerical cap | Comprehensive, no numerical cap; conditional/unconfirmed eligibility separately |
| Supervisors/hosts | Comprehensive by default; optional focused target of 50 distinct verified relevant researchers total | Comprehensive or focused target of 50 qualifying researchers total, role-specific assessment |

Targets are across the selected countries, not per country. Finish the current batch, retain qualifying surplus and account for applicable source coverage. Report documented shortfalls or partial runs; do not pad results. In assessment, qualifying match is ≥60% with ≥80% evidence coverage, subject to the finder-specific mandatory eligibility, role authority, hard filters and other rules. Unknown is not failure or proof of eligibility. Preserve original finder scores, thresholds, separate priority and full output rules. Discovery-only has no personalized scores. The matching score is not a probability of admission, hiring, funding or supervision.

The [Nordic institution inventory](../skills/discovery/find-phd-positions/references/nordic-institutions.md) and [official websites and vacancy portal directory](../skills/discovery/find-phd-positions/references/nordic-institution-portals.md) are starting points. Follow the finder-specific coverage and verification rules; directory inclusion does not establish degree authority, vacancy status or personal eligibility.

### 5. Review and continue only when appropriate

Copy one of the prompts below, replace bracketed fields, provide only authorized relevant evidence privately and choose the stage you actually want. If a target is closed, ineligible or requires prohibited/unavailable assistance, keep completed work and report the exact issue rather than creating a misleading package.

## Approval gates

The workflow performs requested research and verification without repetitive approvals, then pauses for material decisions.

| Gate | What must happen |
| --- | --- |
| Brief | Confirm scope, mode, countries, interests if inferred, hard filters, depth and relevant preferences. |
| Selection | Applicant explicitly selects stable vacancy, programme/intake or researcher IDs; a ranked shortlist is not selection. Batch selection is allowed. |
| Eligibility and permissions | Verify current opportunity, mandatory eligibility, relevant official instructions, contact constraints, AI-assistance, authorship, disclosure and required format. Missing evidence remains unknown; defer or block readiness as appropriate. |
| Content strategy | For a new motivation narrative or outreach inquiry, explain genuine motivations, scientific/study connections, evidence, weaknesses, proposed commitments and attachments as applicable. Obtain explicit approval before drafting or materially rewriting; CV content uses confirmed evidence and targeted clarification. |
| Revision | Reapprove material changes to previously approved narrative, claims, target/recipient, scientific links or commitments. Silence is not approval. |
| Final review | Applicant reviews and approves the exact final version for independent personal use. Never infer authorization to send, submit, schedule or externally upload. |

Review-only is critique, not an automatic rewrite. If a gate is missing, deliver completed work, exact blockers and the next required decision. See the [approval reference](shared/approval-gates.md) and [private handoff contract](HANDOFF.md).

## Copy-ready prompts

Copy the prompt for your selected workflow, replace bracketed fields and attach relevant evidence privately. Omit irrelevant fields. Each workflow pauses at material decisions.

### find-positions-and-tailor-cv

**PhD vacancy discovery and application preparation** · [Full workflow instructions](find-positions-and-tailor-cv/SKILL.md)

**When to use:** You want to find advertised doctoral projects, PhD researcher positions or open cohort calls and prepare evidence-based materials for the positions you actually select. You can also start from a single known vacancy without running discovery.

**Companion skills:** [`find-phd-positions`](../skills/discovery/find-phd-positions/SKILL.md) · [`tailor-resume`](../skills/applications/tailor-resume/SKILL.md) · [`write-motivation-letter`](../skills/applications/write-motivation-letter/SKILL.md) · [`draft-phd-supervisor-emails (optional, approved)`](../skills/outreach/draft-phd-supervisor-emails/SKILL.md)

**Provide:** Countries, confirmed research topics/methods, funding/timing filters and mode. Academic CV/profile and necessary degree/language/other evidence for assessment and preparation. Official vacancy links or selected IDs, requested documents and checkpoint if available.

**How it runs**

1. Discover or verify active advertised PhD projects, researcher vacancies and cohort calls. Default 50 relevant vacancies (search-only) or 50 confirmed eligible qualifying matches; include funded, self-funded and verified unknown-funding roles unless a hard filter excludes them.
2. Return official evidence, fit/coverage if assessed and recommendations; the applicant selects vacancy IDs. Reverify eligibility, project, group/supervisors, methods, actual research contributions and mandatory/preferred requirements.
3. Prepare separately tailored CVs and approved true motivation letters only when permitted and required/requested. Official SOP/cover letter/other unsupported requirements stay blocked. Optional verified PhD supervisor outreach requires its own separate approval.
4. Complete document and application QA, record gaps, readiness and approved versions. Maintain authorized PhD tracker/checkpoint; no sending/submission.

**Receive:** Dated English Excel/CSV and source coverage; per-vacancy research dossier and requirement/evidence map; separate tailored CV and true motivation letter (Word/PDF or required official format), assessments and source/change reports; readiness quality/coverage and blockers, authorized private tracker or proposed updates; optional approved draft-only Word/PDF outreach collection with separate outreach assessment.

**Copy-ready prompt**

```text
Use $find-positions-and-tailor-cv and follow its SKILL.md, shared references and HANDOFF.md.

Mode: [search-only / discovery and assessment / verify supplied vacancy / prepare selected documents / review only / resume]
Countries: [all five Nordic countries by default / specify a Nordic subset]
Research topics and methods: [confirmed fields; propose from CV for my confirmation if needed]
Hard filters: [funding, timing, location or none]
Search target: [default 50 / another target]
Evidence: [academic CV/profile and necessary supporting evidence for assessment/preparation, or none for search-only]
Official vacancy links or selected IDs: [if available]
Requested documents or existing drafts: [if applicable]
Optional supervisor inquiry: [no / consider only if relevant, permitted and separately approved]
Private PhD workspace/checkpoint: [new / authorized existing records]

Find active advertised PhD opportunities or verify supplied targets directly. Verify official sources, deadlines, funding and mandatory eligibility; include unknown funding unless my hard filters exclude it. Follow the finder search targets, coverage and qualifying rules (match ≥60%, evidence coverage ≥80% in assessment); no personalized scores in search-only. Return dated English Excel/CSV and wait for my chosen vacancy IDs unless already explicitly supplied.
For selected targets, build a research/group dossier, requirement/evidence and skills-gap map, and official checklist; verify AI-assistance rules. Tailor evidence-based CVs; for true motivation letters obtain my explicit narrative/scientific connection approval before drafting. Do not substitute unavailable mandatory document types. Optional PhD outreach needs verified permission and separate approved strategy.
Deliver independent Word/PDF or official format, separate assessments/source reports, readiness score/coverage and exact blockers. Keep my private checkpoint/tracker only when authorized; obtain final exact-version approval. Do not send, schedule or submit.
```

[Back to workflows](#available-workflows)

### find-postdocs-and-prepare-application

**Postdoctoral vacancy discovery and application preparation** · [Full workflow instructions](find-postdocs-and-prepare-application/SKILL.md)

**When to use:** You are seeking postdoctoral positions, research fellow/scientist/associate positions or industrial R&D appointments explicitly requiring a PhD and primarily focused on research. Start from discovery or from a known position; the workflow is not for doctoral student vacancies or postdoc hosting emails.

**Companion skills:** [`find-postdoc-positions`](../skills/discovery/find-postdoc-positions/SKILL.md) · [`tailor-resume`](../skills/applications/tailor-resume/SKILL.md) · [`write-motivation-letter`](../skills/applications/write-motivation-letter/SKILL.md)

**Provide:** Countries, confirmed research directions, filters/preferences, mode and target. Academic CV/profile, actual doctoral status, documented individual contributions and outputs, and supporting evidence when needed. Official vacancy links or selected IDs, required documents and checkpoint if available.

**How it runs**

1. Discover or verify salaried postdocs, specific funded fellowships and equivalent research-focused PhD-required roles (including industrial R&D); verified unknown compensation allowed. Default 50 verified relevant vacancies or 50 confirmed qualifying matches; separate conditional eligibility never counts.
2. Recheck official doctoral award/completion rules (pending PhD only if permitted), mobility/fellowship eligibility, independence, research contributions and funding. Return original research match and research-first priority; applicant selects IDs.
3. Build role-specific research dossier and checklist, prepare independent tailored CVs and approved genuine motivation letters when appropriate. Do not invent publications, research plans, credentials or unsupported mandatory documents; report missing stages.
4. Assess readiness/QA and maintain authorized postdoc tracker; PhD supervisor email skill is not a substitute for postdoc outreach.

**Receive:** Dated English Excel/CSV of verified roles, original fit/priority, separated conditionals and coverage; doctoral/research contribution dossier and evidence/requirements map; supported independent Word/PDF or official-format documents, separate assessments/sources; readiness quality/coverage and unresolved mandatory items; authorized private tracker or proposed updates.

**Copy-ready prompt**

```text
Use $find-postdocs-and-prepare-application and follow its SKILL.md, shared references and HANDOFF.md.

Mode: [search-only / discovery and assessment / verify supplied vacancies / prepare selected documents / review only / resume]
Countries: [all five Nordic countries by default / specify a Nordic subset]
Research topics/methods: [confirmed or propose for my confirmation]
Doctoral status: [awarded with date / pending and expected completion, if assessing]
Hard filters: [role, funding, timing, mobility or none]
Optional preferences: [country, terms, duration or none]
Search target: [default 50 / another target]
Evidence: [academic CV/profile, individual contributions and output/doctoral evidence as needed, or none for search-only]
Official vacancy links or selected IDs: [if available]
Required documents/existing drafts: [if applicable]
Private postdoc workspace/checkpoint: [new / authorized existing records]

Find verified active postdocs and equivalent research-focused PhD-required roles or verify supplied targets directly. Check doctoral completion, eligibility, research duties and funding/compensation. Exclude appointments requiring applicants to secure their own external funding. Follow finder targets: default 50 verified relevant vacancies in search-only or 50 confirmed eligible qualifying matches (match ≥60%, coverage ≥80%) in assessment. Report sufficiently matched conditional opportunities separately; never count them toward 50. Preserve research contribution/independence match and research-first priority. Return English Excel/CSV and wait for my selected role IDs unless supplied.
For selected roles verify research/group, actual individual contributions, candidate evidence, official requirements and AI-assistance. Prepare tailored CVs and true motivation letters if appropriate; require my narrative/scientific connection approval before drafting. Mark unsupported mandatory SOP, academic cover letter, future research plan or other stages blocked; do not invent substitutes.
Deliver independent Word/PDF or required format, separate assessments, readiness quality/coverage and exact blockers. Preserve authorized private tracker/checkpoint and seek final exact-version approval. No postdoc hosting email drafts, sending, scheduling or submission.
```

[Back to workflows](#available-workflows)

### find-masters-and-prepare-application

**Master's programme discovery and application preparation** · [Full workflow instructions](find-masters-and-prepare-application/SKILL.md)

**When to use:** You want to investigate full-time on-campus master's programmes (including recognized joint and Erasmus Mundus degrees), compare admission, prerequisites, tuition and scholarships, and prepare selected applications. You may instead provide specific programme/intake links for direct verification.

**Companion skills:** [`find-masters-programs`](../skills/discovery/find-masters-programs/SKILL.md) · [`tailor-resume`](../skills/applications/tailor-resume/SKILL.md) · [`write-motivation-letter`](../skills/applications/write-motivation-letter/SKILL.md)

**Provide:** Countries, intake/year, confirmed study directions, language, hard filters and optional funding/budget preferences. CV and relevant transcripts for general/detailed assessment; official grade scale/language/course evidence as necessary. Programme/intake links or selected IDs, scholarship routes, official requirements and checkpoint if available.

**How it runs**

1. Search every relevant recognized institution (full-time on-campus English-default master's including joint/Erasmus Mundus), no numerical cap, or directly verify supplied programmes/intakes.
2. Assess academic prerequisites, grades, language, admission, tuition/costs and scholarship eligibility independently; conditional programmes separate from confirmed qualifying. Explain recommendations without university rankings; wait for programme/intake ID selection.
3. Build curriculum and study-goal dossier, requirement/evidence and separate scholarship checklists. Prepare selected independent CVs and approved genuine motivation letters only as officially accepted; do not substitute SOPs, official forms or credentials.
4. Verify application readiness and format, preserve separate admission and scholarship status and maintain authorized private master's tracker and target versions.

**Receive:** English Excel/CSV with verified programme/intake IDs, admission, fees/costs, scholarship routes, conditional status and coverage; curriculum/prerequisites, requirements and evidence dossier; supported Word/PDF or institutional-format documents, separate assessments/source reports; readiness quality/coverage, distinct scholarship status, authorized tracker or proposed updates.

**Copy-ready prompt**

```text
Use $find-masters-and-prepare-application and follow its SKILL.md, shared references and HANDOFF.md.

Mode: [search-only / general or detailed assessment / verify supplied programmes / prepare selected documents / review only / resume]
Countries: [all five Nordic countries by default / specify a Nordic subset]
Intake/year: [e.g. autumn 2027]
Study directions: [confirmed topics or propose for my approval from academic evidence]
Teaching language: [English by default / additional languages]
Hard filters: [or none]
Optional tuition, budget, scholarship or country preferences: [or none]
Evidence: [CV and relevant transcripts for assessment, or none for search-only]
Official programme/intake links or selected IDs: [if available]
Scholarship routes or existing documents: [if applicable]
Private master's workspace/checkpoint: [new / authorized existing records]

Discover all relevant recognized institutions without a numerical cap, or verify my supplied programme/intake targets directly. Use official university/national routes for full-time on-campus master's including joint/Erasmus Mundus. Verify intake, curriculum, admission/prerequisites, grades, language, tuition/costs and scholarship eligibility independently. In assessment use confirmed compatibility and priority models (balanced defaults; match ≥60%, coverage ≥80%), report conditionals separately; no university rankings, unofficial grade conversion, assumed awards or job predictions. Return English Excel/CSV, stable IDs and coverage; wait for my selected programme/intake IDs unless explicitly supplied.
Build a curriculum/study-goal dossier and mandatory/optional admission checklist with separate scholarship requirements. Check official AI-assistance and format rules. Tailor independent CVs and genuine motivation letters only if accepted, requested/required and permitted; wait for my narrative/study-connection approval before drafting. Mark unsupported required SOP, cover letter or official forms blocked; never invent qualifications.
Return Word/PDF or mandatory format, separate assessments/source reports, admission-readiness quality/coverage and blockers with separate scholarship status. Preserve authorized private checkpoint/tracker and obtain final exact-version approval. No submitting or sending.
```

[Back to workflows](#available-workflows)

### academic-application-workflow

**Academic supervisor discovery and PhD outreach** · [Full workflow instructions](academic-application-workflow/SKILL.md)

**When to use:** You want to identify researchers with relevant scientific interests and, for PhD supervision, develop individualized, truthful outreach. You may begin with a verified shortlist or actual correspondence. If seeking a postdoctoral host, the workflow covers discovery and relationship tracking only, not postdoc hosting email drafting.

**Companion skills:** [`find-academic-supervisors`](../skills/discovery/find-academic-supervisors/SKILL.md) · [`tailor-resume (as needed)`](../skills/applications/tailor-resume/SKILL.md) · [`draft-phd-supervisor-emails`](../skills/outreach/draft-phd-supervisor-emails/SKILL.md)

**Provide:** Countries, research questions/methods, PhD supervision/postdoc hosting/both, filters and depth. Academic CV/profile and confirmed interests for assessment/drafting; selected researcher IDs or official targets, purpose and signature. Actual thread/sent dates, prior follow-up status and candidate-confirmed next steps for reply/follow-up/meeting; private tracker/checkpoint if available.

**How it runs**

1. Discover or reverify a role-labelled shortlist of potential PhD supervisors and postdoctoral hosts. Comprehensive default, no cap; focused default 50 distinct qualifying researchers total. Separate verified role authority, funding/recruitment, contacts and research evidence; no personal scoring in search-only.
2. Postdoc-only goal stops at discovery/tracking. For verified appropriate PhD roles, obtain explicit selected IDs, reuse/create academic CV as needed or tailor independently for a real target only when requested.
3. Verify current official contact/role/research and approved single inquiry with scientific connection, attachment and commitment intention. Require separate strategy approval before drafting; initial messages, actual replies/meetings, one permitted unanswered follow-up or review-only.
4. Review with fixed outreach rubric, resolve critical issues, deliver consolidated draft-only correspondence and version authorized relationship tracker. Actual vs proposed events remain separate; no application readiness score.

**Receive:** Dated English Excel/CSV, role-specific verified shortlist, contact/research dossier and original compatibility/outreach priority when assessed; authorized CV if needed; approved consolidated Word/PDF PhD draft collection plus separate quality/evidence assessment, source report, blocked/skipped records and authorized relationship tracker or proposed updates.

**Copy-ready prompt**

```text
Use $academic-application-workflow and follow its SKILL.md, shared references and HANDOFF.md.

Mode: [search-only / candidate assessment / verify supplied shortlist / selected PhD inquiry / actual reply / eligible unanswered follow-up / meeting / review only / resume]
Countries: [all five Nordic countries by default / specify a Nordic subset]
Purpose: [PhD supervision / postdoctoral research hosting / both]
Research directions/methods: [confirmed or propose from CV for confirmation]
Depth: [comprehensive no cap / focused default 50 distinct qualifying researchers total or another total]
Hard filters/preferences: [recruitment, funding, timing or none]
Evidence: [academic CV/profile and confirmed interests when assessing/drafting, or none for search-only]
Selected PhD researcher IDs or official targets: [if available]
Inquiry, signature and funding/attachment preferences: [if outreach requested]
Actual correspondence, confirmed sent/reply/follow-up dates: [if applicable]
Private supervisor workspace/tracker/checkpoint: [new / authorized existing records]

Find or reverify suitable researchers, preserve stable IDs and verify appointment, research contributions, PhD authority/hosting eligibility, contact, funding and recruitment separately. Use role-specific compatibility (match ≥60%, coverage ≥80%) and research-first priority only when assessing. Return English Excel/CSV, role labels, stable IDs, actual coverage. STOP after discovery/tracking for postdoc-only hosts.
For selected appropriate verified PhD recipients, wait for my explicit selection unless already supplied, reuse/create master CV as needed (tailor a distinct CV only when requested for a real target). Verify contact/assistance rules and specific research; propose one inquiry, evidenced connection and commitments/attachment plan for my explicit approval BEFORE drafting.
Use actual threads for replies/meetings. One unanswered follow-up at most after normally 10–14 calendar days from confirmed actual sending, no response/prior unanswered follow-up and contact allowed; never assume sending. Review-only critiques without auto-rewriting.
Return consolidated editable Word/PDF drafts, separate quality/source assessment (target ≥80 quality and ≥80 evidence coverage; resolve critical issues), blocked/skipped accounting and authorized private relationship tracker or keyed proposals. Record actual vs proposed events; obtain exact-version review. No application-readiness score, postdoc emails, sending, mailbox drafts, scheduling or automatic follow-up.
```

[Back to workflows](#available-workflows)

## Readiness and quality

Application preparation readiness is a separate assessment used **only for selected PhD, postdoc or master's application preparation**. Discovery fit, practical priority, individual document quality and preparation readiness are different measures. Never estimate an applicant's admission/employment probability.

| Component | Default weight |
| --- | ---: |
| Scientific/academic alignment | 25% |
| Document quality | 20% |
| Requirement completeness | 20% |
| Evidence and factual integrity | 15% |
| Institutional compliance | 10% |
| Cross-document consistency | 10% |
| Total | 100% |

Default preparation target: **≥80% quality and ≥80% evidence coverage** for a definitive score. A higher quality threshold may be agreed; do not lower it. Adapt weights only to documented target requirements with transparent reasoning and, for material changes, applicant agreement. Unknown is not zero; known deficiencies count. Genuinely inapplicable components may be redistributed, but missing mandatory documents/evidence are never N/A.

Independent status gates must also pass:

| Status | Meaning |
| --- | --- |
| Ready for applicant submission review / not submitted | Mandatory eligibility confirmed, appropriate open target, required documents complete, compliance and per-skill critical issues resolved, file/consistency checks passed and definitive preparation score meets threshold; exact final applicant approval still required. |
| Ready for applicant to submit independently | All preceding criteria and actual recorded exact-version final approval. Not a claim of submission. |
| In preparation / incomplete | Missing or unverified evidence, documents, checks, coverage, quality or applicable approvals. Report next actions. |
| Blocked | Known mandatory requirement fails, target closed, prohibited support, unsupported mandatory document or unresolved critical factual/restriction issue. Do not prepare prohibited content or claim readiness. |

A high score cannot override a failed gate. Read the [readiness rubric](shared/application-readiness.md) and [quality assurance](shared/quality-assurance.md) for calculation, evidence coverage, and document checks.

The supervisor workflow (and optional PhD outreach) uses the **separate fixed [outreach quality rubric](../skills/outreach/draft-phd-supervisor-emails/references/scoring-methodology.md)**: target ≥80 quality and ≥80 evidence coverage for definitive scores, with mandatory critical-issue resolution. No application-readiness score for discovery-only or correspondence. Individual document skills retain their own assessment rules. Report any unavailable document rendering/open/inspection or export checks.

## Required documents and current limitations

| Document / stage | Current support |
| --- | --- |
| Academic CV | `tailor-resume`: master, improvement or selected independent tailored versions; separate assessment. |
| Genuine academic motivation letter | `write-motivation-letter`: only when official purpose and instructions allow it; approved narrative and scientific connections. |
| PhD supervisor email | `draft-phd-supervisor-emails`: only appropriate verified PhD recipients, explicit inquiry approval, draft-only. |
| Statement of purpose | `write-statement-of-purpose` planned, not implemented. |
| Academic cover letter | `write-academic-cover-letter` planned, not implemented. |
| Research proposal/future research plans, official qualification forms, certificates, referee letters, teaching portfolio | Identify official requirements, evidence and applicant action. No separate implemented skill here; retain applicant-provided documents for permitted completeness/consistency checks; do not fabricate or substitute documents. |
| Specialized interview preparation | `prepare-academic-interview` planned, not implemented. Record actual invitation/feedback and label specialized stage pending. |

Always route the actual official document purpose, not its title alone. If a required stage is unavailable, state that it is blocked rather than implying all documents are ready. Optional scholarship routes, optional outreach or other nonmandatory stages do not block unrelated admission/application readiness unless the official route requires them. Use [research and document routing](shared/research-and-document-routing.md) and [document-type identification](../skills/applications/write-motivation-letter/references/document-type-identification.md).

## Separate private workspaces

Each workflow has its **own independent, user-controlled workspace**. Shared references are instructions only, not a shared applicant database.

| Workflow | Example private workspace | Independent records |
| --- | --- | --- |
| PhD | `PhD_Applicant_Workspace/` | Own profile, discovery, selected vacancy dossiers/documents/QA, application tracker, optional PhD outreach history and development |
| Postdoc | `Postdoc_Applicant_Workspace/` | Own profile, doctoral/research evidence, selected vacancy dossiers/documents/QA and application tracker |
| Master's | `Masters_Applicant_Workspace/` | Own profile/transcripts, programme/intake discovery, curriculum and admission dossiers, separate scholarship routes, documents/QA and application tracker |
| Supervisor | `Supervisor_Outreach_Workspace/` | Own profile, research/contact dossiers, selected scientist IDs, correspondence and one private relationship tracker |

Example private PhD workspace layout:

```text
PhD_Applicant_Workspace/
├── 01_Master_Profile/
├── 02_Discovery/
├── 03_Application_Management/
├── 04_Applications/<vacancy_id>/
│   ├── Research_Dossier/
│   ├── Application_Documents/
│   └── Assessment_and_QA/
├── 05_Optional_Outreach/
├── 06_Interview_Preparation/    # planned specialized skill
└── 07_Academic_Development/
```

These are conceptual examples, outside public Git, not actual required paths. Only create requested/supported artifacts, maintain independent master records and preserve originals. No shared global profile or tracker, automatic linking or synchronization. Explicit applicant-authorized copies with provenance are allowed. See [workspace management](shared/workspace-management.md).

## Tracking and repeat searches

For application workflows, retain selected stable IDs/intakes, official deadlines and sources, eligibility and costs/funding, original fit/priority, readiness/coverage, requirement checks, profile/document versions, approval, blockers and next proposed action in the authorized private tracker. Recommend priorities using actual deadlines, fit, preferences, dependencies, outstanding requirements and readiness (not a new scientific score).

For the supervisor workflow, maintain a separate role-specific relationship tracker: one researcher ID, linked inquiry/thread IDs, draft versions, official restrictions, actual user-confirmed sent/reply/follow-up/meeting events vs proposed dates and notes. No cross-workspace merge. Only verified actual applicant-confirmed or authorized events advance submission, contact, interview, decision or offer statuses; never infer rejection causes or feedback.

Repeat searches only on request. Compare like-for-like snapshots, keep a clearly labelled partial run separate, preserve the last successful baseline, user-edited statuses and prior versions. Absence does not prove closure. Verify changed facts and update only authorized trackers (or provide keyed proposals). No automatic continuation, monitoring or scheduler.

See [tracking](shared/application-tracking.md), [preparation priority](shared/preparation-priority.md), [continuous improvement](shared/continuous-improvement.md) and [HANDOFF.md](HANDOFF.md).

## Shared references

| Reference | Purpose |
| --- | --- |
| [Methodology](shared/workflow-methodology.md) | Modular mode and sequence |
| [Candidate profile](shared/candidate-profile.md) | Dynamic evidence-backed own profile |
| [Approval gates](shared/approval-gates.md) | Explicit selection, narrative and final approval |
| [Research and document routing](shared/research-and-document-routing.md) | Dossier, official checklist, skill routing |
| [Readiness scoring](shared/application-readiness.md) | Adaptive application preparation score/coverage, independent gates |
| [Quality assurance](shared/quality-assurance.md) | Document, consistency and complete package QA |
| [Preparation priority](shared/preparation-priority.md) | Deadline/fit/complexity/readiness recommendations |
| [Tracker](shared/application-tracking.md) | Independent lifecycle/relationship history, repeat searches |
| [Workspaces](shared/workspace-management.md) | Separate private file organization |
| [Continuous improvement](shared/continuous-improvement.md) | Actual feedback, future interview skill and development |
| [Privacy](shared/privacy-and-integrity.md) | No external sharing or autonomous action |
| [Validation](shared/validation.md) | Portable acceptance checks; no executable automation |

## Verification and privacy

Follow the [portable acceptance checks](shared/validation.md) before delivery. The README describes intended behavior, not an executable autonomous test suite. Verify official sources at use time, disclose partial coverage and missing artifact checks, and keep applicant evidence in the user's private storage. No invented qualifications, contact information, events, funding or results. The actual work depends on the loaded skill instructions and host tools.

[Standalone skills and copy-ready prompts](../skills/README.md) · [Project overview](../README.md)
