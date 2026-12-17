# Academic Skills

[![Weekly PhD tracker](https://github.com/meroebeigi/academic-skills/actions/workflows/weekly-phd-tracker.yml/badge.svg?branch=main)](https://github.com/meroebeigi/academic-skills/actions/workflows/weekly-phd-tracker.yml)

Reusable Codex skills for discovering academic opportunities, preparing applications, and drafting research outreach.

## About the project

I’m **Meroe Asgharbeigi**, the creator of Academic Skills. I’ve been helping people apply to universities and research positions in Scandinavia through **Apply to Scandinavia**. I built this collection so others can automate parts of their own academic applications, from finding supervisors and open positions to drafting outreach emails and tailoring their CVs.

- Telegram channel [@applytoscandinavian](https://t.me/applytoscandinavian)
- Telegram discussion group [@applydenmarkfinland](https://t.me/applydenmarkfinland)
- Instagram [@applytoscandinavian](https://instagram.com/applytoscandinavian)

## Portfolio — AI-assisted modernisation

I built this project to turn a manual academic vacancy search into a repeatable workflow. It demonstrates skills relevant to the ReDI AI-assisted modernisation internship, from writing Python tooling to designing prompts, checking outputs, and documenting how people use the workflow.

| Project evidence | What it demonstrates |
| --- | --- |
| [Python vacancy tracker](tools/weekly-phd-vacancy-tracker/README.md) | Converts inconsistent weekly Excel exports into a comparison report. It merges duplicate listings, detects deadline changes, and sends ambiguous records for human review. |
| [Codex workflows and prompts](#copy-ready-prompts) | Define inputs, source verification, and review points. Codex verifies openings, uses the tracker output to assess candidate fit, and tailors a CV for selected roles. |
| [GitHub Actions](.github/workflows/weekly-phd-tracker.yml) | Runs the Python tests and regenerates the demo report to verify that its worksheet names and cell values match the published example. |
| [End-to-end demo](demo/weekly-phd-results/README.md) | Gives a new reviewer a worked example with fictional Excel exports, the comparison report, and the final tailored CV. |

## Skills

[Standalone skill index](skills/README.md)

### Discovery

- Research programmes, eligibility, tuition, deadlines, and scholarships. Produces sourced Excel workbook. [Find master's programs](skills/discovery/find-masters-programs/SKILL.md)
- Identify and verify research-fit supervisors and collaborators. Produces sourced Excel shortlist and coverage. [Find academic supervisors](skills/discovery/find-academic-supervisors/SKILL.md)

### Applications

- **Resume and academic CV.** Create a master CV from the bundled LaTeX template, then tailor a separate version to a specific opportunity. [CV skill](skills/applications/tailor-resume/SKILL.md) · [LaTeX template and PDF](#latex-cv-template)
- **Motivation letter.** Draft a letter for a specific academic application using the applicant’s CV, goals, and the institution’s instructions. [Motivation letter skill](skills/applications/write-motivation-letter/SKILL.md)

### Outreach

- Prepare personalized initial and follow-up drafts. Produces word document with drafts and source notes. [Draft PhD supervisor emails](skills/outreach/draft-phd-supervisor-emails/SKILL.md)

## Workflows

[Workflow index](workflows/README.md)

Start with your existing CV or the [bundled LaTeX template](#latex-cv-template). Choose the workflow based on whether you want to contact professors or apply to advertised positions.

### Country scope and search sources

These workflows are designed for **Nordic countries of Denmark, Finland, Norway, and Sweden**. Name the country you want to search. Start with one country, and name each additional country if you want to expand the search. Other countries can be included by request. A worldwide search takes substantially more time and tokens, so narrow broad requests to a named country list first.

| Search | Starting sources |
| --- | --- |
| Professors | Official university staff directories, department and lab pages, and research portals such as the [University of Copenhagen Research Portal](https://researchprofiles.ku.dk/en/persons/). Check original publications or project pages for research fit and institutional pages for appointments and professional email addresses. |
| PhD and postdoc vacancies | Start with [EURAXESS](https://euraxess.ec.europa.eu/jobs/search) and [Academic Positions](https://academicpositions.com/find-jobs) for both role types. Add [FindAPhD](https://www.findaphd.com/PhDs/) for doctoral projects and [Jobbnorge](https://www.jobbnorge.no/en/available-jobs) for Norway. Filter by your chosen country and role type, check relevant university and lab career pages for openings missed by the boards, and verify each listing against the employer’s posting. |

### Find professors and prepare outreach

```mermaid
flowchart TD
    A["Provide a CV, research interests, and target country"] --> B["Search university, department, and lab sites"]
    B --> C["Verify appointments and research fit"]
    C --> D["Get a sourced Excel shortlist"]
    D --> E["Select professors and provide your inquiry and signature"]
    E --> F["Get a Word document with initial emails and conditional follow-ups"]
    F --> G["Review and send selected drafts"]
```

Use a master CV and research brief to find professors and build a verified Excel shortlist. Select recipients, then review a personalized initial email and one conditional follow-up per professor. Use the follow-up only after sending the initial email and receiving no reply. [Professor outreach workflow](workflows/academic-application-workflow/SKILL.md)

| Stage | What Codex asks you | What you get |
| --- | --- | --- |
| Search brief | What research topics or methods interest you? Which countries and constraints should the search cover? Do you want a focused or comprehensive search? | A verified Excel shortlist with official profiles, evidence of research fit, and search coverage. |
| Outreach | Which professors should receive drafts? What would you like to ask them, and how should you sign the email? | A Word document with a personalized initial email and one conditional follow-up per verified selected professor. |

[Copy the professor outreach prompt](#workflow--find-professors-and-prepare-outreach).

### Find PhD or postdoc positions and tailor the CV

```mermaid
flowchart TD
    A["Provide a master CV, role level, target country, and filters"] --> B["Search once or on a weekly schedule"]
    B --> C["Verify open roles and deadlines on employer sites"]
    C --> D["Compare eligibility, CV alignment, and skill gaps"]
    D --> E["Get a ranked shortlist with evidence"]
    E --> F{"Posting selected or covered by your rule?"}
    F -->|Yes| G["Get a tailored CV for that posting"]
    F -->|Awaiting selection| H["Review the shortlist and choose a posting"]
    H --> F
    F -->|No qualifying role| I["Report the result and continue if scheduled"]
```

Search university and lab sites and academic job boards for live openings. Compare each official description with the CV and record direct overlap, transferable experience, eligibility, and skill gaps. The shortlist explains whether each application looks strong, plausible, or a stretch based on the published criteria. Select the positions to pursue and get a separate tailored CV for each. [Position search and CV tailoring workflow](workflows/find-positions-and-tailor-cv/SKILL.md)

| Stage | What Codex asks you | What you get |
| --- | --- | --- |
| Search brief | Are you looking for PhD positions, postdocs, or both? Which topics and countries should it search? Are funding or start dates required? | A sourced Excel shortlist with official application links, deadlines, funding when stated, and the date each listing was checked. |
| Fit assessment | Can you clarify experience or qualifications where the CV leaves the evidence unclear? | A comparison of the posting’s criteria with your CV, showing direct overlap, transferable skills, eligibility, and gaps. Each role gets a reasoned qualitative assessment based on the published criteria. |
| CV tailoring | Which postings do you want to pursue? | A separate CV for each selected posting, with editable LaTeX and a PDF when compilation is available, subject to the employer’s format requirements. |

[Copy the position search and tailoring prompt](#workflow--find-phd-or-postdoc-positions-and-tailor-the-cv).

### Run the position workflow weekly

In a private ChatGPT desktop app project or Codex chat, provide your master CV, target country, role level, research focus, and hard filters. Install the position workflow and CV tailoring skill, make the repository checkout available to the project, and install the [Python tracker requirements](tools/weekly-phd-vacancy-tracker/requirements.txt). Pick a private output folder that is available to every run.

```mermaid
flowchart LR
    A["Codex searches and verifies openings"] --> B["Codex exports a dated Excel snapshot"]
    B --> C["Python compares it with the previous snapshot"]
    C --> D["Codex reviews changes and assesses CV fit"]
    D --> E["Codex tailors the CV for selected roles"]
```

| Step | What runs | What you get |
| --- | --- | --- |
| 1. Search and export | Codex checks the employer postings and writes the full set of verified matches to a dated workbook. The first successful search becomes the baseline. | A `Vacancies` sheet with institution, vacancy ID, title, country, deadline, source, and URL, plus a shortlist with funding and fit evidence. |
| 2. Compare | Python reads the previous and current workbooks, deduplicates entries, and compares title, country, and deadline by institution and vacancy ID. | An Excel report with **New**, **Changed**, **Needs review**, and **Not seen** tabs. |
| 3. Assess and tailor | Codex reviews the comparison, rechecks official postings, and compares the role criteria with your master CV. You select roles or authorize a selection rule in advance. | A report with eligibility, CV alignment, and gaps, plus a separate tailored CV for each selected role. |

For a manual run, use this command from the repository root. Replace the three paths with files in your private output folder.

```sh
python tools/weekly-phd-vacancy-tracker/tracker.py private/previous.xlsx private/current.xlsx --out private/weekly-report.xlsx
```

Test the search and export once, then ask Codex in the same project chat to schedule the full workflow. Confirm the cadence in **Scheduled** and keep the desktop app running when the task needs local files. [OpenAI scheduled tasks guide](https://learn.chatgpt.com/docs/automations?surface=app)

> Every Monday at 09:00 Europe/Copenhagen for eight weeks, run $find-positions-and-tailor-cv in this project. Use my master CV and search for funded coastal ecology PhDs in Denmark. Export all verified matches to a dated Excel snapshot in [private output folder] using the Python tracker schema. On the first successful run, establish a baseline. On later runs, compare against the last successful snapshot with the bundled Python tracker. Keep the prior baseline if the search or export is incomplete. Report new and changed openings, review flags, eligibility, CV alignment, and gaps. Draft one tailored CV only for the strongest new match that meets every published mandatory criterion based on my CV. Preserve the master CV and all prior drafts. Stop after eight runs.

[View the complete weekly run](demo/weekly-phd-results/README.md) · [Try the tracker with fictional Excel files](tools/weekly-phd-vacancy-tracker/README.md) · [See both workflows in action](demo/README.md)

### LaTeX CV template

[Download the PDF template](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/applications/tailor-resume/assets/academic-cv.pdf) to preview the layout. To customize your CV, download the [editable LaTeX source](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/applications/tailor-resume/assets/academic-cv.tex) and its [required LaTeX class](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/applications/tailor-resume/assets/cvhari.cls). Save both files in the same folder as `academic-cv.tex` and `cvhari.cls`. Fill in your details, remove unused sample sections, and compile the file in the same folder with either command.

```powershell
tectonic --untrusted academic-cv.tex
# Or, with pdfLaTeX installed
pdflatex -halt-on-error academic-cv.tex
```

Tectonic may need network access on the first run to fetch its LaTeX bundle. A successful build writes `academic-cv.pdf`. If you already have a CV, attach it privately in either workflow.

## Installation

Clone the repository to get the workflow, template, and companion skills together.

```sh
git clone https://github.com/meroebeigi/academic-skills.git
```

Copy each desired skill folder into your Codex skills directory, typically `~/.codex/skills/` (Windows: `%USERPROFILE%\.codex\skills\`). Copy the folder containing `SKILL.md`, not the enclosing category folder. If `CODEX_HOME` is configured, use its `skills` directory. Review existing versions before replacing them.

The repository keeps standalone skills in `skills/` and reusable workflows in `workflows/`. Both install as individual folders in the Codex skills directory.

```text
skills/
  find-masters-programs/SKILL.md
  find-academic-supervisors/SKILL.md
  tailor-resume/SKILL.md
  tailor-resume/assets/academic-cv.tex
  tailor-resume/assets/cvhari.cls
  tailor-resume/assets/academic-cv.pdf
  write-motivation-letter/SKILL.md
  draft-phd-supervisor-emails/SKILL.md
  find-positions-and-tailor-cv/SKILL.md
  academic-application-workflow/SKILL.md
```

## Python demo — Weekly PhD vacancy tracker

Compare two weekly Excel exports with a Python command. The tracker merges duplicate listings, prefers employer records, shows deadline changes, and flags ambiguous data for review. The tracker includes automated tests and fictional fixtures. The published demo contains the exports, report, and tailored CV. [Run the tracker](tools/weekly-phd-vacancy-tracker/README.md)

## Copy-ready prompts

Attach your CV and any supporting documents privately in Codex. Replace the bracketed fields before running a prompt. Each example specifies the inputs, the evidence to check, and the expected deliverable.

### Workflow — Find professors and prepare outreach

```text
Use $academic-application-workflow. I’ve attached my CV or academic notes. If I provided notes, create a master LaTeX CV from the bundled template. My research interests are [topics and methods]. Run a focused supervisor search in [country] and return up to [number] verified matches in Excel. Include official profile links, research-fit evidence, and search coverage.
Pause so I can select professors. For those I select, use [main inquiry] and [signature] to draft a personalized initial email and one conditional follow-up per professor. Deliver the drafts and source notes in a Word document. Label each follow-up for use only if the initial email is sent and goes unanswered.
```

### Workflow — Find PhD or postdoc positions and tailor the CV

```text
Use $find-positions-and-tailor-cv with my attached master CV. Search for open [PhD or postdoc] positions in [country] on [research topics or methods]. My hard filters are [funding, location, or start-date requirements].
Verify the original employer postings. Return an Excel shortlist with links, deadlines, date checked, funding when stated, and evidence for each fit assessment. Separate mandatory criteria from preferences and distinguish direct overlap, transferable experience, missing evidence, and confirmed gaps. Explain whether each application looks strong, plausible, or a stretch based on the published criteria.
Wait for my selections, then produce a separate CV for each selected posting while preserving my master CV. Use the required submission format, or provide editable LaTeX and a PDF if compilation is available.
```

For recurring searches, use the [weekly scheduling prompt](#run-the-position-workflow-weekly).

### Skill — Find master's programmes

```text
Use $find-masters-programs with my attached CV and transcript. Search [country] for full-time, on-campus programmes in [field] for [intake]. I can study in [language]. My language test details are [test, scores, and date, or no test taken]. My annual tuition budget is [amount and currency, or no limit]. Rank by [priorities].
Verify eligibility, prerequisites, tuition, deadlines, and scholarships against official sources. Return an Excel workbook with source links, dates checked, university coverage, and any unresolved eligibility questions.
```

### Skill — Find academic supervisors

```text
Use $find-academic-supervisors with my attached CV. Find up to [number] potential PhD supervisors in [country] whose work aligns with [research topic and methods]. Use [focused or comprehensive] search mode.
Verify current appointments on official pages and cite a relevant project or publication for each match. Include institutional email addresses when verifiable. Return a sourced Excel shortlist with research-fit evidence and university coverage.
```

### Skill — Create and tailor an academic CV

```text
Use $tailor-resume with my attached CV or academic notes. If I provided notes, first create a master CV from the bundled LaTeX template. Then tailor a separate version to this official posting: [URL or attached description]. Follow [page limit, language, and file format] if specified. Map mandatory and preferred criteria to evidence in my CV, then tailor the profile, research experience, education, and skills around the strongest supported matches.
Create a separate application-ready CV and keep my master CV intact. Flag material gaps in a separate note and preserve the original dates, credentials, and publication status.
```

### Skill — Write an academic motivation letter

```text
Use $write-motivation-letter with my attached CV and the official instructions at [link or attachment]. I’m applying to [programme or position]. My reasons for applying are [specific motivations], and my goal is [research or academic goal].
Answer each required question within [word limit]. Connect my documented experience to specific features of the opportunity. Ask me about any missing motivation or goals. Return a complete letter for my review, with any questions or source notes outside the draft.
```

### Skill — Draft PhD supervisor emails

```text
Use $draft-phd-supervisor-emails with my attached CV and supervisor workbook. Draft for [selected names or row IDs] only. My research interests are [topics], my main inquiry is [question], and my signature is [signature].
Verify each professor’s current affiliation, research, and professional email where available. Connect one verified project or publication to one relevant experience from my CV. Return a Word document with a personalized initial email and one conditional follow-up per verified recipient. Keep source notes outside the copy-ready drafts.
```

## Requirements and boundaries

These are instructions for an agent, not standalone executable applications. Discovery and outreach verification require live browsing. Spreadsheet and Word deliverables require suitable authoring tools; academic CV file generation requires tools for the requested format. Individual skills define their required inputs and verification steps.

Keep claims grounded in evidence. Distinguish verified facts, inferred fit, and unknowns. No skill guarantees admission, funding, supervision, or hiring. Drafting does not authorize sending emails or submitting applications.

## Maintaining the collection

Put workflow-specific Python or Java files in a `scripts/` folder beside that workflow’s `SKILL.md` so they travel with the installed skill. Use a top-level `scripts/` folder for shared tools that run from a repository checkout. Python is a practical choice for filtering and deduplicating postings, exporting Excel shortlists, and compiling LaTeX. Document the command, dependencies, and inputs in the workflow when adding a script.

See [CONTRIBUTING.md](CONTRIBUTING.md) for structure and review guidance. Skill names are stable invocation identifiers, even when the display title differs: `tailor-resume` is the academic CV skill.

## License

No reuse license has been selected yet. Add one before offering explicit redistribution or modification permissions.
