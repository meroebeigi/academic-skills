# Academic Skills

Reusable Codex skills for discovering academic opportunities, preparing applications, and drafting research outreach.

## About the project

I’m **Meroe Asgharbeigi**, the creator of Academic Skills. I’ve been helping people apply to universities and research positions in Scandinavia through **Apply to Scandinavia**. I built this collection so others can automate parts of their own academic applications, from finding supervisors and open positions to drafting outreach emails and tailoring their CVs.

- Telegram channel [@applytoscandinavian](https://t.me/applytoscandinavian)
- Telegram discussion group [@applydenmarkfinland](https://t.me/applydenmarkfinland)
- Instagram [@applytoscandinavian](https://instagram.com/applytoscandinavian)

## Skills

### Discovery

- Research programmes, eligibility, tuition, deadlines, and scholarships. Produces sourced Excel workbook. [Find master's programs](skills/discovery/find-masters-programs/SKILL.md)
- Identify and verify research-fit supervisors and collaborators. Produces sourced Excel shortlist and coverage. [Find academic supervisors](skills/discovery/find-academic-supervisors/SKILL.md)

### Applications

- Adapt every applicable CV section for master's, PhD, or postdoctoral applications. Produces complete tailored academic CV. [Tailor academic CV](skills/applications/tailor-resume/SKILL.md)

### Outreach

- Prepare personalized initial and follow-up drafts. Produces word document with drafts and source notes. [Draft PhD supervisor emails](skills/outreach/draft-phd-supervisor-emails/SKILL.md)

## Workflows

Start with your existing CV or the [bundled LaTeX template](#latex-cv-template). Choose the workflow based on whether you want to contact professors or apply to advertised positions.

### Find professors and prepare outreach

Use a master CV and research brief to find professors and build a verified Excel shortlist. Select recipients, then review a personalized initial email and one conditional follow-up per professor. Use the follow-up only after sending the initial email and receiving no reply. [Professor outreach workflow](skills/workflows/academic-application-workflow/SKILL.md)

| Stage | What Codex asks you | What you get |
| --- | --- | --- |
| Search brief | What research topics or methods interest you? Which countries and constraints should the search cover? Do you want a focused or comprehensive search? | A verified Excel shortlist with official profiles, evidence of research fit, and search coverage. |
| Outreach | Which professors should receive drafts? What would you like to ask them, and how should you sign the email? | A Word document with a personalized initial email and one conditional follow-up per verified selected professor. |

> Use $academic-application-workflow with my CV to find PhD supervisors in coastal ecology in Denmark and Sweden. Let me select professors before you draft their initial emails and follow-ups.

### Find PhD or postdoc positions and tailor the CV

Search university and lab sites and academic job boards for live openings. Compare each official description with the CV and record direct overlap, transferable experience, eligibility, and skill gaps. The shortlist explains whether each application looks strong, plausible, or a stretch based on the published criteria. Select the positions to pursue and get a separate tailored CV for each. [Position search and CV tailoring workflow](skills/workflows/find-positions-and-tailor-cv/SKILL.md)

| Stage | What Codex asks you | What you get |
| --- | --- | --- |
| Search brief | Are you looking for PhD positions, postdocs, or both? Which topics and countries should it search? Are funding or start dates required? | A sourced Excel shortlist with official application links, deadlines, funding when stated, and the date each listing was checked. |
| Fit assessment | Can you clarify experience or qualifications where the CV leaves the evidence unclear? | A comparison of the posting’s criteria with your CV, showing direct overlap, transferable skills, eligibility, and gaps. Each role gets a reasoned qualitative assessment based on the published criteria. |
| CV tailoring | Which postings do you want to pursue? | A separate CV for each selected posting, with editable LaTeX and a PDF when compilation is available, subject to the employer’s format requirements. |

> Use $find-positions-and-tailor-cv to find funded coastal ecology postdocs in Denmark and Sweden. Compare each posting with my attached CV, flag gaps, and tailor my CV for the positions I select.

### Short demo with a fictional CV

Both workflows start with the same fictional CV excerpt. The sample results below illustrate what Codex returns. The professor and posting are fictional.

> **Alex Morgan** · MSc in Marine Ecology · Thesis on seagrass recovery after restoration · Used R for mixed-effects models and QGIS to map field sites · Collected sediment and vegetation samples · No documented experience with eDNA.

#### Find professors and prepare outreach

- **Provide** the CV, a research interest in seagrass restoration, and target countries such as Denmark and Sweden. Choose a search scope.
- **Review and select** professors from the Excel shortlist. A sample row might show **Dr. Robin Vale**, whose lab studies seagrass recovery after restoration, with a profile link, contact source, and a note connecting the lab’s work to Alex’s thesis.
- **Receive** a Word document with a personalized initial email and one conditional follow-up per selected professor. For example, the initial email connects Alex’s field sampling to the lab’s restoration work and asks whether the lab is accepting PhD students. The follow-up briefly restates that question for use if the initial email goes unanswered. Provide your preferred signature and main question before drafting.

#### Find PhD or postdoc positions and tailor the CV

- **Provide** the same CV, a target such as funded PhD positions in Denmark or Sweden, and any start-date or location constraints.
- **Review** an Excel shortlist. A sample **PhD in Coastal Habitat Recovery** posting requires an MSc and R and lists eDNA as preferred. Alex’s MSc, R, and thesis show direct alignment. QGIS is transferable to habitat mapping, and eDNA is a skill with no evidence in the CV. The assessment is **strong on the stated criteria**, with eDNA as a gap to discuss. Live results include the official link, deadline, and date checked.
- **Select** a posting and receive a separate tailored CV that leads with the seagrass thesis, R modelling, and field sampling. Codex returns editable LaTeX and a PDF when compilation is available.

### LaTeX CV template

[Download the PDF template](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/workflows/academic-application-workflow/assets/academic-cv.pdf) to preview the layout. To customize your CV, download the [editable LaTeX source](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/workflows/academic-application-workflow/assets/academic-cv.tex) and its [required LaTeX class](https://raw.githubusercontent.com/meroebeigi/academic-skills/refs/heads/main/skills/workflows/academic-application-workflow/assets/cvhari.cls). Save both files in the same folder as `academic-cv.tex` and `cvhari.cls`. Fill in your details, remove unused sample sections, and compile the file in the same folder with either command.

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

Category directories organize this repository; installed skills are individual folders:

```text
skills/
  find-masters-programs/SKILL.md
  find-academic-supervisors/SKILL.md
  tailor-resume/SKILL.md
  draft-phd-supervisor-emails/SKILL.md
  find-positions-and-tailor-cv/SKILL.md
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
