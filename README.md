# Academic Skills

Reusable Codex skills for discovering academic opportunities, preparing applications, and drafting research outreach.

## Apply to Scandinavia

This skill collection is shared by **Apply to Scandinavia**.

خوشحال می‌شویم اگر ما را به دوستانتان معرفی کنید.

- **Telegram channel / کانال تلگرام:** [@applytoscandinavian](https://t.me/applytoscandinavian)
- **Discussion group / گروه تبادل:** [@applydenmarkfinland](https://t.me/applydenmarkfinland)
- **Instagram / اینستاگرام:** [@applytoscandinavian](https://instagram.com/applytoscandinavian)

## Skills

### Discovery

- Research programmes, eligibility, tuition, deadlines, and scholarships. Produces sourced Excel workbook. [Find master's programs](skills/discovery/find-masters-programs/SKILL.md)
- Identify and verify research-fit supervisors and collaborators. Produces sourced Excel shortlist and coverage. [Find academic supervisors](skills/discovery/find-academic-supervisors/SKILL.md)

### Applications

- Adapt every applicable CV section for master's, PhD, or postdoctoral applications. Produces complete tailored academic CV. [Tailor academic CV](skills/applications/tailor-resume/SKILL.md)

### Outreach

- Prepare personalized initial and follow-up drafts. Produces word document with drafts and source notes. [Draft PhD supervisor emails](skills/outreach/draft-phd-supervisor-emails/SKILL.md)

## Workflows

### Academic application workflow

The [academic application workflow skill](skills/workflows/academic-application-workflow/SKILL.md) connects CV creation, supervisor discovery, outreach, tailoring, and position searches.

[Download the PDF template](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/workflows/academic-application-workflow/assets/academic-cv.pdf) to preview the layout. To customize your CV, download the [editable LaTeX source](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/workflows/academic-application-workflow/assets/academic-cv.tex) and its [required LaTeX class](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/workflows/academic-application-workflow/assets/cvhari.cls). Save both files in the same folder as `academic-cv.tex` and `cvhari.cls`. Fill in your details, remove unused sample sections, and compile the file in the same folder with either command.

```powershell
tectonic --untrusted academic-cv.tex
# Or, with pdfLaTeX installed
pdflatex -halt-on-error academic-cv.tex
```

Tectonic may need network access on the first run to fetch its LaTeX bundle. A successful build writes `academic-cv.pdf`. If you already have a CV, attach it in Codex and start at supervisor discovery.

### How the automation works

```mermaid
flowchart TD
    A["Academic notes or existing CV"] --> B["Reusable LaTeX CV and PDF"]
    B --> C["Verified supervisor shortlist"]
    C --> D["Personalized outreach drafts"]
    D --> E{"Posting selected?"}
    E -->|Yes| F["Tailored CV for that posting"]
    E -->|No| G["Live search for open positions"]
    F --> G
    G -->|Applicant selects a posting| F
```

| Step | What Codex does | What the applicant provides or reviews |
| --- | --- | --- |
| 1. Create a CV | Uses academic evidence to fill the LaTeX template and compiles a PDF when a compiler is available. | Academic notes or an existing CV, plus a review of the master CV. |
| 2. Find professors | Searches official university and lab sources. Produces a shortlist with profile links, fit evidence, and search coverage. | Research interests, target countries, and search preferences. |
| 3. Draft outreach | Reuses the master CV and supervisor shortlist to draft individualized PhD emails for review. | Recipients or shortlist, the main inquiry, and a signature. The applicant chooses which drafts to send. |
| 4. Tailor the CV | Matches a posting’s criteria to evidence from the master CV and creates a separate version for that target. | A selected posting or programme description and a review of the tailored CV. |
| 5. Find open positions | Searches university and lab vacancy pages and academic job boards. Deduplicates listings and records deadlines, funding when stated, and official links. | Target level, location, and any funding or start-date requirements. |

### Try it with an example

After [installing the skills](#installation), attach your notes or CV privately in Codex and use this sample prompt. Adapt the research area and countries to your search.

> Use $academic-application-workflow. Create a LaTeX CV from my attached notes, then use it to find PhD supervisors in coastal ecology in Denmark and Sweden. Prepare drafts that ask whether they are accepting PhD students. Search for open positions and use the posting I select to tailor my CV.

The workflow carries the **master CV** into discovery, outreach, and tailoring. It passes the **verified supervisor shortlist** into outreach and the **selected posting** into tailoring. You can resume from any existing artifact, including by attaching the CV in a new chat. Keep completed CVs and drafts private.

## Installation

Clone the repository to get the workflow, template, and companion skills together.

```sh
git clone https://github.com/meroebeigi/academic-skills.git
```

Copy each desired skill folder into your Codex skills directory, typically `~/.codex/skills/` (Windows: `%USERPROFILE%\.codex\skills\`). Copy the folder containing `SKILL.md`, not the enclosing category folder. If `CODEX_HOME` is configured, use its `skills` directory. Review existing versions before replacing them.

Category directories organize this repository; installed skills are individual folders:

```text
skills/
  find-masters-programs/SKILL.md
  find-academic-supervisors/SKILL.md
  tailor-resume/SKILL.md
  draft-phd-supervisor-emails/SKILL.md
  academic-application-workflow/SKILL.md
  academic-application-workflow/assets/academic-cv.tex
  academic-application-workflow/assets/cvhari.cls
```

## Example requests

- `Use $find-masters-programs to find programmes in my selected countries using my CV and transcript.`
- `Use $find-academic-supervisors to find researchers matching my CV and research interests.`
- `Use $tailor-resume to adapt my academic CV to this PhD posting, including Research Experience.`
- `Use $draft-phd-supervisor-emails with my CV and supervisor workbook to prepare email drafts.`

Supply the inputs requested by each skill. Do not commit candidate CVs, transcripts, contact lists, generated drafts, or application documents to this repository.

## Requirements and boundaries

These are instructions for an agent, not standalone executable applications. Discovery and outreach verification require live browsing. Spreadsheet and Word deliverables require suitable authoring tools; academic CV file generation requires tools for the requested format. Individual skills define their required inputs and verification steps.

Keep claims grounded in evidence. Distinguish verified facts, inferred fit, and unknowns. No skill guarantees admission, funding, supervision, or hiring. Drafting does not authorize sending emails or submitting applications.

## Maintaining the collection

See [CONTRIBUTING.md](CONTRIBUTING.md) for structure and review guidance. Skill names are stable invocation identifiers, even when the display title differs: `tailor-resume` is the academic CV skill.

## License

No reuse license has been selected yet. Add one before offering explicit redistribution or modification permissions.
