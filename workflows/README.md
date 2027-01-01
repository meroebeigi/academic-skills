# Academic workflows

Four independently usable workflows coordinate standalone skills. Provide the selected workflow, [shared reference folder](shared/workflow-methodology.md), [handoff](HANDOFF.md) and named companion skills to your AI environment. No bundled Python, autonomous agent runtime, scheduler, mail sending or application submission.

This Nordic edition searches Denmark, Sweden, Norway, Finland and Iceland by default or an explicitly selected subset. For other European countries use main.

| Workflow | Companion standalone skills | Specialization |
| --- | --- | --- |
| [PhD vacancy and application](find-positions-and-tailor-cv/SKILL.md) | [PhD finder](../skills/discovery/find-phd-positions/SKILL.md), [CV](../skills/applications/tailor-resume/SKILL.md), [motivation letter](../skills/applications/write-motivation-letter/SKILL.md), optional permitted [PhD outreach](../skills/outreach/draft-phd-supervisor-emails/SKILL.md) | Verified PhD vacancies, research dossier, eligibility and original fit, applicant-selected tailored package and optional approved supervisor correspondence |
| [Postdoc vacancy and application](find-postdocs-and-prepare-application/SKILL.md) | [Postdoc finder](../skills/discovery/find-postdoc-positions/SKILL.md), [CV](../skills/applications/tailor-resume/SKILL.md), [motivation letter](../skills/applications/write-motivation-letter/SKILL.md) | Doctoral eligibility, research outputs/independence, conditional opportunities separate, role-specific application package |
| [Master's programme and application](find-masters-and-prepare-application/SKILL.md) | [Master's finder](../skills/discovery/find-masters-programs/SKILL.md), [CV](../skills/applications/tailor-resume/SKILL.md), [motivation letter](../skills/applications/write-motivation-letter/SKILL.md) | Comprehensive programme discovery, academic/grade/language, tuition/cost/scholarship separately, curriculum and intake-specific application package |
| [Supervisor discovery and outreach](academic-application-workflow/SKILL.md) | [Supervisor finder](../skills/discovery/find-academic-supervisors/SKILL.md), [CV](../skills/applications/tailor-resume/SKILL.md) as needed, [PhD emails](../skills/outreach/draft-phd-supervisor-emails/SKILL.md) | Verified PhD supervisors/postdoc hosts, approved PhD-only initial/reply/eligible follow-up/meeting drafts or review, private relationship tracker; postdoc hosts discovery only |

## How to use

1. Choose mode: search-only (no CV), candidate assessment, direct verification of supplied targets, selected document preparation, review-only or resume. Confirm interests, country scope and hard filters/preference.
2. Discover/verify with the corresponding skill; retain its actual Excel/CSV, evidence and coverage, scoring/eligibility rules. AI recommends; applicant explicitly selects stable IDs.
3. For selected targets, build specific research or programme dossier and official mandatory/optional checklist. Confirm candidate evidence, verify current instructions and AI-assistance restrictions, classify gaps; approve scientific/narrative connections before drafting.
4. Prepare separately personalized approved documents, grouping related targets to reuse evidence within own workspace. CV and genuine motivation letters currently supported. Route actual document purpose; `write-statement-of-purpose` and `write-academic-cover-letter` planned, unsupported mandatory stage blocked. No surrogate documents.
5. Individual document assessment + cross-document consistency + complete application gates. Application readiness: adaptive default weights 25/20/20/15/10/10, ≥80 quality and ≥80 evidence coverage by default (higher quality permitted), eligibility, completeness, compliance, artifact checks and final approval separate. Not admission probability. For outreach use fixed outreach quality rubric; no application score. Deliver Word/PDF or official format, separate assessments and source notes; state any missing checks.
6. In own workspace keep private tracker and independent versions, proposed preparation priority, actual applicant-confirmed events, optional comparative searches, feedback/development. No automatic contact or submission, no scheduled actions. `prepare-academic-interview` is planned, pending until available.

## Separate workspaces

Each workflow has its **own private workspace**: independent applicant profile, evidence, discovery snapshots, per-target documents/assessments, application or relationship tracker and version history. The shared references are methodology only, not a shared applicant database. No automatic data sharing or synchronization; applicant may explicitly supply authorized copies of evidence if desired. See [workspace examples](shared/workspace-management.md).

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

### Example prompts

```text
Use find-positions-and-tailor-cv with my selected Nordic countries and research interests. Return the shortlist first and wait for my selected PhD IDs. Then prepare the verified requirements dossier and only requested documents in my independent PhD workspace.
```
```text
Use find-postdocs-and-prepare-application for this official vacancy link and my CV. Verify doctoral eligibility and research contribution requirements; return readiness gaps before proposing documents.
```
```text
Use find-masters-and-prepare-application for these selected programme/intake IDs. Reverify academic admission and scholarship eligibility separately, and prepare required supported documents after my approval.
```
```text
Use academic-application-workflow with my current supervisor shortlist. Recommend appropriate PhD roles, wait for me to choose and approve the scientific connection and inquiry. Keep all correspondence draft-only in my separate supervisor workspace.
```

[View standalone skills and prompts](../skills/README.md) · [Back to project overview](../README.md)
