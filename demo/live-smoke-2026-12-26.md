# Public-source live smoke tests — 26 December 2026

Purpose: exercise the search-only official-source verification and normalized handoff for each discovery type. These are deliberately tiny, time-stamped smoke tests, not comprehensive country searches, not current listings after the check date, and not recommendations for any applicant. One institution page was checked per accepted record (four accepted records); no private candidate evidence, score, eligibility decision, contact details, outreach, or applications were used. All four snapshots are intentionally marked incomplete and must not replace a successful comprehensive or target-driven baseline. A future live search must recheck the original sources.

| Type and narrow test scope | Verified public record | Checked evidence / limitations |
| --- | --- | --- |
| PhD · Finland · trustworthy decision models | [Aalto University: Doctoral Researcher (Faithful justifications for automated decision-making)](https://www.aalto.fi/en/open-positions/doctoral-researcher-faithful-justifications-for-automated-decision-making) | Employer listing with application entry and closing date 7 February 2027, doctoral study path and four years full-time funding; initial contract two years with potential extension. Relevant MSc requirement. Early filling is possible, so recheck availability. |
| Postdoc · Denmark · translational medicine | [University of Copenhagen: BRIDGE postdoctoral fellowship call](https://employment.ku.dk/jobagent/?show=169159) | Official posting, application entry and deadline 9 February 2027 at 23:59 CET; two-year research appointment, doctorate or stated equivalence, mentor-team conditions and doctoral completion timing. Count the call once, not 14 separate duplicate records. The official call states no cover letter is needed; the workflow honors that instruction. |
| Master's · Finland · computer science | [Aalto University: Computer Science MSc (Technology)](https://www.aalto.fi/en/study-options/computer-science-master-of-science-technology) | Official programme page, 120 ECTS, two-year full-time, on-campus attendance generally required; application period 7 December 2026–5 January 2027. Relevant bachelor's qualification required; tuition and scholarship details shown. No individual applicant eligibility assessed. |
| Supervisor · Finland · machine learning and inverse problems | [Aalto University: institutional researcher profile](https://www.aalto.fi/en/people/simo-sarkka) | Current professor appointment, topic overlap, recent 2026 research outputs in the institutional record. No confirmation of recruiting a new doctoral candidate or of funding. No individual-fit assessment. |

## Negative checks

- A generic doctoral programme/admission page was excluded from the vacancy count.
- An [official postdoc listing with a November 2026 deadline](https://employment.ku.dk/jobagent?show=171702) was excluded as expired at the check date.
- No researcher was described as recruiting merely because the profile showed research activity.

The shared CLI handoff is a structural and export test, not a way to prove a website claim. The scope was intentionally limited to one accepted record per discovery type; source coverage, all remaining universities and unsearched sources are incomplete. Offline regression fixtures remain fictional and separate.

## Local CLI results

Each of the four normalized public-source snapshots passed `validate` and `normalize` with one accepted record, zero conflict-review records, and completeness false. The tool generated one Excel workbook and one CSV per type; the workbooks and CSVs were reopened and the record counts checked. No baseline promotion was attempted. The detailed snapshots are not bundled as standing listings, to avoid stale advice and unnecessary public record duplication.
