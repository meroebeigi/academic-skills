# Postdoctoral candidate assessment

Assess only when requested with supplied candidate evidence. Scores quantify documented compatibility with official role criteria, not likelihood of employment, funding, interview or immigration approval.

## Mandatory eligibility (independent of score)
Extract each explicitly mandatory criterion and its authoritative source. Consider doctoral discipline and completion/award deadline, years-since-PhD or career-break/mobility rules, residency/citizenship/funding conditions, mandatory methods/experience, language and certifications, and application-specific documents only where published. Check work authorization/sponsorship terms only from official role or program rules; do not invent nationality or immigration conclusions. Distinguish required and preferred criteria.

Label each applicable criterion **meets**, **does not meet**, **unknown**, or **not applicable** with actual candidate evidence and official rule. Overall **eligible** only when all mandatory applicable criteria are supported; **ineligible** if any explicitly mandatory criterion is confirmed unmet; **eligibility unconfirmed** if an applicable mandatory requirement remains unknown. Missing or unpublished evidence is not proof of failure. Never assume a defense means a degree was awarded, or a CV lacking a skill means absence.

## Approved weighted fit rubric

| Category | Weight | Assess |
| --- | ---: | --- |
| Research alignment (`research`) | 30% | Direct overlap with the stated research questions, subject and project objectives; defensible interdisciplinary transfer. |
| Technical methods (`technical`) | 25% | Demonstrated experimental, computational, quantitative, theoretical or field methods relevant to advertised duties. |
| Research outputs and independence (`outputs`) | 25% | Documented contributions, publications and their status, software/datasets, patents or research presentations, independent project leadership and collaboration as relevant. |
| Doctoral background (`doctoral`) | 10% | Relevant doctorate discipline, topic and doctoral preparation; completion requirements remain separately checked as eligibility. |
| Other role requirements (`other`) | 10% | Other published preferences such as collaboration, supervision, grant writing, communication or teaching. |

Record official criterion, source URL, candidate evidence, rationale and gaps for each category. Avoid double-counting criteria. Different distinct contributions may support different categories. Preserve research output status (published, accepted, preprint, submitted, in preparation) and only documented applicant contributions; do not infer quality from publication count or prestige, or authorship contribution from order. Assess independence proportionately to the career-stage role.

Use 1.0 for direct well-supported alignment, 0.5 for meaningful partial/transferable alignment, 0.0 for confirmed lack of alignment and intermediate values for explicit reasoned evidence. Use null for insufficient official criteria or candidate evidence; missing evidence is never automatically zero.

## Deterministic calculation

The weight sum is 100. Evidence coverage = sum of weights for known categories. Weighted alignment = sum(weight × alignment). Fit = 100 × weighted alignment / evidence coverage, rounded to two decimals, if coverage > 0 else null. Use the bundled deterministic helper.

A definitive score requires coverage >=80. Below 80, report only a clearly labeled provisional score with its coverage and missing evidence; it never meets the definitive match threshold. Example: research 0.8, technical 1.0, outputs 0.6, doctoral 1.0, other unknown gives coverage 90 and definitive score 82.22.

A definitive score >=60 meets the fit threshold; recommend only with eligibility supported and all hard filters satisfied. Ineligible vacancies belong in Ineligible Positions regardless of score; below-threshold definitive matches stay excluded from reported matches with a private reason; eligibility-unconfirmed and provisional results are separately labeled, not recommendations. No personal assessment in search-only mode.
