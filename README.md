# Academic Skills

[![Weekly PhD tracker](https://github.com/meroebeigi/academic-skills/actions/workflows/weekly-phd-tracker.yml/badge.svg?branch=main)](https://github.com/meroebeigi/academic-skills/actions/workflows/weekly-phd-tracker.yml)

Codex workflows for finding academic opportunities, preparing supervisor outreach, and tailoring your CV. Designed for **Denmark, Finland, Norway, and Sweden**, with other named countries supported on request.

[Workflows](#workflows) · [All demos and tests](demo/README.md) · [Installation](#installation) · [Copy-ready prompts](#copy-ready-prompts)

## Workflows

Start with your current CV or the [LaTeX template](#latex-cv-template). Choose a target country and the workflow that fits your next step.

### Find professors and prepare outreach

| You provide | Codex delivers |
| --- | --- |
| Your CV, research interests, and target country. After reviewing the shortlist, select professors and provide your inquiry and signature. | An Excel shortlist with verified profiles and research fit, then a Word file with one initial email and one conditional follow-up per selected professor. |

Use the follow-up if you sent the initial email and received no reply.

[Workflow instructions](workflows/academic-application-workflow/SKILL.md) · [Copy the outreach prompt](#workflow--find-professors-and-prepare-outreach) · [See sample outputs](demo/README.md#find-professors-and-prepare-outreach)

### Find PhD or postdoc positions and tailor the CV

| You provide | Codex delivers |
| --- | --- |
| Your CV, target role and country, research interests, and any funding or start-date requirements. Then select the positions to pursue. | An Excel shortlist with verified openings, deadlines, eligibility, CV alignment, and skill gaps. You get a separate tailored CV for each selected role. |

[Workflow instructions](workflows/find-positions-and-tailor-cv/SKILL.md) · [Copy the position-search prompt](#workflow--find-phd-or-postdoc-positions-and-tailor-the-cv) · [See the end-to-end demo](demo/weekly-phd-results/README.md)

### Country scope and search sources

Start with one country and name each additional country you want to include.

| Search | Starting sources |
| --- | --- |
| Professors | Official university directories and lab pages for affiliations and contact details, plus publications or project pages for research fit. [University of Copenhagen Research Portal](https://researchprofiles.ku.dk/en/persons/) |
| PhD and postdoc vacancies | [EURAXESS](https://euraxess.ec.europa.eu/jobs/search) · [Academic Positions](https://academicpositions.com/find-jobs) · relevant university and research institute career pages |
| PhD projects and vacancies | [FindAPhD](https://www.findaphd.com/PhDs/) · [PhDScanner](https://www.phdscanner.com/) |
| PhD programmes and admissions leads | [PhDportal](https://www.phdportal.com/) · official doctoral admissions pages |
| Additional source for Norway | [Jobbnorge](https://www.jobbnorge.no/en/available-jobs) |

The [position-discovery skill](skills/discovery/find-phd-positions/SKILL.md), also used by the position workflow, searches all applicable sources for the selected countries and disciplines, records coverage limits, and confirms opportunities against official institution postings. Programme listings alone do not establish that a funded vacancy is available.

### Run the position workflow weekly

```mermaid
flowchart LR
    A["Codex finds and verifies openings"] --> B["Codex exports a dated Excel snapshot"]
    B --> C["Python compares it with the previous snapshot"]
    C --> D["Codex checks changes and assesses CV fit"]
    D --> E["Codex tailors the CV for selected roles"]
```

1. Install `find-phd-positions`, `find-positions-and-tailor-cv`, `tailor-resume` and the [tracker requirements](tools/weekly-phd-vacancy-tracker/requirements.txt). In a private Codex project, provide your CV and search filters and choose a persistent output folder. Run once to establish a baseline.
2. Ask Codex to run weekly in the same project and confirm the schedule in **Scheduled**. Leave the computer and desktop app running for tasks that use local files. [OpenAI scheduled tasks guide](https://learn.chatgpt.com/docs/automations?surface=app)
3. Review the report for new openings, changes, and records that need review. Select roles for tailoring, or authorize a selection rule in advance.

<details>
<summary>Copy the weekly scheduling prompt</summary>

```text
Every Monday at 09:00 Europe/Copenhagen for eight weeks, run $find-positions-and-tailor-cv in this project. Use my master CV and search for funded coastal ecology PhDs in Denmark. Export all verified matches to a dated Excel snapshot in [private output folder] using the Python tracker schema. On the first successful run, establish a baseline. On later runs, compare against the last successful snapshot with the bundled Python tracker. Keep the prior baseline if the search or export is incomplete. Report new and changed openings, review flags, eligibility, CV alignment, and gaps. Draft one tailored CV only for the strongest new match that meets every published mandatory criterion based on my CV. Preserve the master CV and all prior drafts. Stop after eight runs.
```

</details>

[Run the Python tracker manually](tools/weekly-phd-vacancy-tracker/README.md) · [Open the Excel exports, comparison report, and tailored CV](demo/weekly-phd-results/README.md)

## Skills

| Task | Standalone skills |
| --- | --- |
| Discovery | [Find master's programmes](skills/discovery/find-masters-programs/SKILL.md) · [Find academic supervisors](skills/discovery/find-academic-supervisors/SKILL.md) · [Find PhD and postdoc positions](skills/discovery/find-phd-positions/SKILL.md) |
| Applications | [Create and tailor an academic CV](skills/applications/tailor-resume/SKILL.md) · [Write a motivation letter](skills/applications/write-motivation-letter/SKILL.md) |
| Outreach | [Draft PhD supervisor emails](skills/outreach/draft-phd-supervisor-emails/SKILL.md) |

[Skill index](skills/README.md) · [Workflow index](workflows/README.md)

### LaTeX CV template

Save the source and class file together. Replace the placeholders and run `tectonic --untrusted academic-cv.tex` or `pdflatex -halt-on-error academic-cv.tex`. Tectonic may need network access the first time it downloads its packages.

[PDF preview](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/applications/tailor-resume/assets/academic-cv.pdf) · [Editable LaTeX](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/applications/tailor-resume/assets/academic-cv.tex) · [Required class file](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/applications/tailor-resume/assets/cvhari.cls)

## Installation

```sh
git clone https://github.com/meroebeigi/academic-skills.git
```

Copy each folder you want to install, including any bundled assets, from [`skills/`](skills/) or [`workflows/`](workflows/) into your Codex skills directory. Copy the folder that contains `SKILL.md`. The usual location is `~/.codex/skills/` or `%USERPROFILE%\.codex\skills\` on Windows. Use `CODEX_HOME/skills` if you configured a different home directory.

Keep your CV, search results, and email drafts in a private folder. Review drafts and tailored CVs before sending or submitting them.

## Copy-ready prompts

Expand a prompt, replace the bracketed fields, and attach your source documents privately in Codex.

### Workflow — Find professors and prepare outreach

<details>
<summary>Show prompt</summary>

```text
Use $academic-application-workflow. I’ve attached my CV or academic notes. If I provided notes, create a master LaTeX CV from the bundled template. My research interests are [topics and methods]. Run a focused supervisor search in [country] and return up to [number] verified matches in Excel. Include official profile links, research-fit evidence, and search coverage.
Pause so I can select professors. For those I select, use [main inquiry] and [signature] to draft a personalized initial email and one conditional follow-up per professor. Deliver the drafts and source notes in a Word document. Label each follow-up for use only if the initial email is sent and goes unanswered.
```

</details>

### Workflow — Find PhD or postdoc positions and tailor the CV

<details>
<summary>Show prompt</summary>

```text
Use $find-positions-and-tailor-cv with my attached master CV. Search for open [PhD or postdoc] positions in [country] on [research topics or methods]. My hard filters are [funding, location, or start-date requirements].
Verify the original employer postings. Return an Excel shortlist with links, deadlines, date checked, funding when stated, and evidence for each fit assessment. Separate mandatory criteria from preferences and distinguish direct overlap, transferable experience, missing evidence, and confirmed gaps. Explain whether each application looks strong, plausible, or a stretch based on the published criteria.
Wait for my selections, then produce a separate CV for each selected posting while preserving my master CV. Use the required submission format, or provide editable LaTeX and a PDF if compilation is available.
```

</details>

### Skill — Find master's programmes

<details>
<summary>Show prompt</summary>

```text
Use $find-masters-programs with my attached CV and transcript. Search [country] for full-time, on-campus programmes in [field] for [intake]. I can study in [language]. My language test details are [test, scores, and date, or no test taken]. My annual tuition budget is [amount and currency, or no limit]. Rank by [priorities].
Verify eligibility, prerequisites, tuition, deadlines, and scholarships against official sources. Return an Excel workbook with source links, dates checked, university coverage, and any unresolved eligibility questions.
```

</details>

### Skill — Find academic supervisors

<details>
<summary>Show prompt</summary>

```text
Use $find-academic-supervisors with my attached CV. Find up to [number] potential PhD supervisors in [country] whose work aligns with [research topic and methods]. Use [focused or comprehensive] search mode.
Verify current appointments on official pages and cite a relevant project or publication for each match. Include institutional email addresses when verifiable. Return a sourced Excel shortlist with research-fit evidence and university coverage.
```

</details>

### Skill — Find PhD and postdoc positions

<details>
<summary>Show prompt</summary>

```text
Use $find-phd-positions to search for open [PhD or postdoc] positions in [country or named countries] on [research topics and methods]. My hard filters are [funding, location, start date, or other requirements].
Search all applicable sources, verify the official institution postings, deduplicate results, and return a sourced Excel shortlist with funding, deadlines, eligibility requirements, and search coverage. If I attach my CV, also assess my research fit, eligibility, and skill gaps. Do not tailor my CV or contact anyone.
```

</details>

### Skill — Create and tailor an academic CV

<details>
<summary>Show prompt</summary>

```text
Use $tailor-resume with my attached CV or academic notes. If I provided notes, first create a master CV from the bundled LaTeX template. Then tailor a separate version to this official posting: [URL or attached description]. Follow [page limit, language, and file format] if specified. Map mandatory and preferred criteria to evidence in my CV, then tailor the profile, research experience, education, and skills around the strongest supported matches.
Create a separate application-ready CV and keep my master CV intact. Flag material gaps in a separate note and preserve the original dates, credentials, and publication status.
```

</details>

### Skill — Write an academic motivation letter

<details>
<summary>Show prompt</summary>

```text
Use $write-motivation-letter with my attached CV and the official instructions at [link or attachment]. I’m applying to [programme or position]. My reasons for applying are [specific motivations], and my goal is [research or academic goal].
Answer each required question within [word limit]. Connect my documented experience to specific features of the opportunity. Ask me about any missing motivation or goals. Return a complete letter for my review, with any questions or source notes outside the draft.
```

</details>

### Skill — Draft PhD supervisor emails

<details>
<summary>Show prompt</summary>

```text
Use $draft-phd-supervisor-emails with my attached CV and supervisor workbook. Draft for [selected names or row IDs] only. My research interests are [topics], my main inquiry is [question], and my signature is [signature].
Verify each professor’s current affiliation, research, and professional email where available. Connect one verified project or publication to one relevant experience from my CV. Return a Word document with a personalized initial email and one conditional follow-up per verified recipient. Keep source notes outside the copy-ready drafts.
```

</details>

## Portfolio — AI-assisted modernisation

I built this project for the kind of work the ReDI internship describes: turning a manual process into repeatable tooling, defining where an agent needs evidence or human review, and making the result easy for someone else to run.

| Evidence | What it demonstrates |
| --- | --- |
| [Python tracker](tools/weekly-phd-vacancy-tracker/README.md) | Normalizes and deduplicates Excel exports and surfaces ambiguous records for review. |
| [Codex prompts](#copy-ready-prompts) | Specify inputs, verification rules, and handoffs between search, review, and tailoring. |
| [GitHub Actions](.github/workflows/weekly-phd-tracker.yml) | Checks the six skills, both workflow examples and the regenerated tracker reports. |
| [Worked example](demo/weekly-phd-results/README.md) | Shows a reviewer exactly what goes in and what comes out. |

## About the project

I’m **Meroe Asgharbeigi**. Through **Apply to Scandinavia**, I’ve helped people apply to universities and research positions in Scandinavia. I built Academic Skills so more applicants can automate parts of that work.

[Telegram channel](https://t.me/applytoscandinavian) · [Discussion group](https://t.me/applydenmarkfinland) · [Instagram](https://instagram.com/applytoscandinavian)

## Maintaining the collection

Standalone skills live in `skills/`, workflows in `workflows/`, and shared executable tools in `tools/`. A script used by only one installed workflow can live beside its `SKILL.md`. [Contribution guide](CONTRIBUTING.md)

## License

A reuse license has yet to be selected.
