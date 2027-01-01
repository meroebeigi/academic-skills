# Nordic Academic Skills

Reusable AI instructions for finding academic opportunities and preparing evidence-based applications. Use a single skill for a specific task, or a workflow to combine skills into a larger application process.

This is the Nordic edition, covering Denmark, Sweden, Norway, Finland and Iceland. All five are searched by default; you can select fewer.

## Choose your edition

| Branch | Scope |
| --- | --- |
| [main](https://github.com/meroebeigi/academic-skills/tree/main) | General academic searches and applications |
| [nordic-academic-skills](https://github.com/meroebeigi/academic-skills/tree/nordic-academic-skills) | Denmark, Sweden, Norway, Finland and Iceland |

## Skills

| Skill | What it delivers |
| --- | --- |
| [find-phd-positions](skills/discovery/find-phd-positions/SKILL.md) | Verified advertised PhD projects, researcher vacancies and open cohort calls; Excel and CSV |
| [find-postdoc-positions](skills/discovery/find-postdoc-positions/SKILL.md) | Verified postdoc and equivalent PhD-required research roles; match and priority scores; Excel and CSV |
| [find-masters-programs](skills/discovery/find-masters-programs/SKILL.md) | Master's programmes, general/detailed assessment, eligibility, costs and scholarships; Excel and CSV |
| [find-academic-supervisors](skills/discovery/find-academic-supervisors/SKILL.md) | Verified potential PhD supervisors and postdoctoral hosts; role-specific compatibility, priority and relationship tracking; Excel and CSV |
| [tailor-resume](skills/applications/tailor-resume/SKILL.md) | Create, improve or tailor academic CVs; Word and PDF plus separate assessment, skills gaps, change log and development roadmap |
| [write-motivation-letter](skills/applications/write-motivation-letter/SKILL.md) | Target-specific motivation letters; interview, approved scientific narrative, weighted quality and separate source/assessment report |
| [draft-phd-supervisor-emails](skills/outreach/draft-phd-supervisor-emails/SKILL.md) | Approved PhD initial inquiries, permitted follow-ups, replies and meeting drafts or critical review; consolidated Word/PDF, separate assessment/source report and private tracker update |

Discovery supports search-only (no CV required) and candidate assessment (evidence required). Master's discovery additionally offers general or detailed academic assessment. The PhD and postdoc finders target 50 verified relevant vacancies in search-only mode or 50 confirmed eligible qualifying matches in assessment mode. Both retain qualifying results beyond target and report justified shortfalls. Postdoc discovery also reports verified conditional eligibility separately and uses a research-first application priority score. Master's discovery investigates every relevant recognized institution without a numerical cap; it reports verified conditional opportunities separately and uses independent admission, compatibility, priority and scholarship assessments. Supervisor discovery covers both PhD supervision and postdoctoral hosting, even without advertised recruitment; it offers focused or comprehensive research, separate compatibility models, and a private user-controlled tracker. A skill never needs to run the full workflow. The PhD correspondence skill uses supervisor discovery as its preferred handoff, supports independent review or actual-thread replies, and requires explicit strategy approval before drafting. It permits only one unanswered follow-up per inquiry after 10–14 calendar days from confirmed sending, when contact rules allow.

## Planned standalone skills

- `write-statement-of-purpose` — planned, not implemented.
- `write-academic-cover-letter` — planned, not implemented.
- `prepare-academic-interview` — planned, not implemented (future interview preparation, mock interviews and feedback integration).

Identify the actual required document by the institution's prompt. Use the motivation-letter skill only for true motivation letters; when an SOP or academic cover letter is required and its separate skill is unavailable, the letter stage is blocked, not replaced by a motivation letter. Continue verified discovery and selected CV preparation; explain pending documents and do not claim readiness.

## Search targets

| Discovery | Default |
| --- | --- |
| PhD | 50 verified relevant vacancies (search-only) or 50 qualifying eligible matches (assessment) |
| Postdoc | 50 verified relevant vacancies (search-only) or 50 confirmed qualifying matches (assessment); conditional opportunities separate |
| Master's | Comprehensive search of all relevant recognized institutions, no numerical maximum |
| Supervisors | Comprehensive by default (no cap); optional focused search targets 50 distinct qualifying researchers total |

For PhD and postdoc, finish the batch and include all qualifying matches found, even above target. Focused supervisor searches also retain qualifying surplus; comprehensive supervisor searches cover all relevant inventoried institutions without a cap. Search all selected countries; document limits and shortfalls.

## Workflows

| Workflow | What happens |
| --- | --- |
| [PhD vacancy and application](workflows/find-positions-and-tailor-cv/SKILL.md) | Find/verify PhDs → select → research dossier/checklist → approved personalized documents and optional PhD outreach → readiness/tracking/feedback |
| [Postdoc vacancy and application](workflows/find-postdocs-and-prepare-application/SKILL.md) | Find/verify postdocs → select → research contribution/independence and eligibility → personalized documents/readiness/tracking; cover-letter skill planned |
| [Master's programme and application](workflows/find-masters-and-prepare-application/SKILL.md) | Find/verify programmes → select → curriculum/admission/independent scholarship dossier → personalized documents/readiness/tracking |
| [Supervisor discovery and outreach](workflows/academic-application-workflow/SKILL.md) | Find supervisors/hosts → applicant selects verified PhD recipients → CV/confirmed interests → verify and approve inquiry/scientific link → draft and review → independent private tracker; postdoc hosts discovery only |

All four workflows use a [shared methodology](workflows/shared/workflow-methodology.md) with flexible entry, explicit selection and approval, verified dossier/checklist, evidence-based personalization, versioned profile, QA and continuous user-controlled tracking. Each workflow has a **separate private applicant workspace** (independent profile, evidence, documents and tracker); shared instructions do not imply shared data. Application workflows use adaptive preparation readiness (default ≥80 quality and ≥80 evidence coverage, mandatory gates independent), not admission probability. Supervisor outreach uses its own rubric and tracker, not application-readiness scoring. See [workspace structure](workflows/shared/workspace-management.md) and [readiness rubric](workflows/shared/application-readiness.md).

## Quick start

1. Clone the edition you want:

```sh
git clone --branch nordic-academic-skills --single-branch https://github.com/meroebeigi/academic-skills.git
```

2. Choose a skill above. Provide the full skill folder (including references and assets) to a compatible AI environment using its supported skill or document-loading method. For a workflow also provide its companion skills, the workflow's shared references and handoff guide; see the workflow guide.
3. Describe what you want and supply the relevant documents privately.

Example prompt:

```text
Use find-phd-positions to find active, funded PhD vacancies in Nordic countries related to my research interests. Use search-only mode and return verified official links, deadlines, and search coverage.
```

See the [skill usage guide and copy-ready prompts](skills/README.md) and [workflow guide](workflows/README.md) for all use cases, inputs and outputs.

## Nordic research sources

Use the [named institution inventory](skills/discovery/find-phd-positions/references/nordic-institutions.md) and [official website and vacancy directory](skills/discovery/find-phd-positions/references/nordic-institution-portals.md). Verify current opportunities on authoritative sources; a directory entry is not proof of a current vacancy.

## What this repository does not do

- It does not contain bundled Python tools, an independent agent runtime, or a scheduler. Work requires the host AI's access to appropriate search and document tools.
- It does not invent qualifications, vacancies, funding or admissions probabilities. Verify sources and report gaps.
- It never sends emails, creates mailbox drafts, schedules meetings, automatically follows up or submits applications. Keep real applicant materials private. Check institution-specific AI-assistance, authorship and declaration rules before preparing application documents.

## Contributing

Learn the [maintenance guidelines](CONTRIBUTING.md) before updating the independently usable skills and workflows. Python implementations, automated tests and full demos are maintained in a separate private agent development repository.

Created by Meroe Asgharbeigi for the [Apply to Scandinavia community](https://t.me/applytoscandinavian). A reuse license has not yet been selected.
