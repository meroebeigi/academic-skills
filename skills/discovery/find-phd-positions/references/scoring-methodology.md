# PhD candidate assessment and scoring

## Purpose

Evaluate fit against the advertised project and published criteria using supplied candidate evidence. The score measures documented alignment, not an admission probability. Keep mandatory eligibility, match score and evidence coverage independent.

When no candidate evidence is supplied, perform vacancy discovery only. Do not assign personalized eligibility or match scores based on a research-interest list.

## Mandatory eligibility

Check each explicitly applicable requirement separately before ranking:
- Degree level, required discipline, degree completion timing, official equivalency or recognition, required credits or prerequisite courses.
- Mandatory GPA, grade or degree classification, using only official equivalencies where necessary.
- Accepted language evidence, component scores, explicit exemptions or later submission rules.
- Required experience, methods, certifications and application-specific documents where stated as mandatory.
- Nationality, residency, mobility, funding eligibility or visa-related requirements when explicitly stated by the position or official rules.

Classify each requirement as **meets**, **does not meet**, **unknown**, or **not applicable**. Explain the candidate evidence and official rule. Use overall **eligible** only when all applicable mandatory requirements are supported, **ineligible** if any explicitly mandatory criterion is confirmed unmet, and **eligibility unconfirmed** if an applicable mandatory requirement remains unresolved. Do not equate unpublished or missing evidence with a confirmed failure. Do not promise institutional recognition or admission.

Ineligible positions belong in Ineligible Positions, not recommendations, regardless of research fit. Do not award extra GPA points or convert grades unofficially.

## Weighted fit rubric

For each category, record the vacancy criterion, source URL, candidate evidence, alignment and evidence gaps.

| Category | Weight | Assess |
| --- | ---: | --- |
| Research alignment (`research`) | 30% | Direct overlap with the research question, subject matter and project objectives; credible interdisciplinary alignment. |
| Academic background (`academic`) | 25% | Relevant degrees, discipline, coursework, thesis background and preparation for doctoral study. GPA is excluded from scoring. |
| Technical methods (`technical`) | 20% | Demonstrated experimental, computational, theoretical or analytical methods relevant to the advertised work. |
| Research experience and publications (`experience`) | 15% | Documented thesis or project contributions, research independence appropriate to career stage, outputs and publications; preserve their actual status. |
| Other position requirements (`other`) | 10% | Relevant communication, collaboration, teaching, professional experience or other published preferences not already represented above. |

Avoid double-counting the same criterion across categories. A single clearly documented project may support multiple independent categories when it demonstrates distinct relevant evidence.

Assign each category an alignment in [0, 1] or null:
- **1.0:** direct, well-supported alignment with relevant published criteria.
- **0.5:** meaningful partial or transferable alignment with an identified gap.
- **0.0:** confirmed lack of alignment or a documented gap; do not assign zero solely because evidence is missing.
- **Intermediate values:** justified with specific evidence and remaining gaps.
- **null:** insufficient official criteria or candidate evidence to make a defensible assessment.

Record why each value was chosen; do not guess missing qualifications or use absence from a CV as decisive proof that a skill is absent.

## Deterministic calculation

The category weights total 100. Apply the formula below and cross-check calculations with a calculator or other available deterministic tool when possible.

- Evidence coverage = sum of weights for categories with known alignment values.
- Weighted alignment = sum of category weight × alignment for known categories.
- Score = 100 × weighted alignment / evidence coverage, rounded to two decimals, when coverage is nonzero.
- With zero coverage, no numerical score can be computed.

Use 80% evidence coverage as the minimum for a definitive score. Below 80%, withhold the definitive score and report any calculable score as provisional with its coverage and missing evidence. Do not use a provisional score to claim the 60% match threshold has been met.

Example: research 0.8, academic 1.0, technical 0.5, experience 0.7 and other unknown yield 90% coverage and a definitive fit score of 77.22. The score does not establish eligibility.

## Recommendation rules

- A definitive score of 60 or above meets the fit threshold; it may be recommended only if all mandatory requirements and hard filters are supported.
- A definitive score below 60 is below threshold and is excluded from reported matches. Preserve the exclusion reason in the private working record.
- A provisional assessment remains separate from definitive recommendations, regardless of its numerical value.
- An unresolved mandatory requirement remains an explicit eligibility limitation even when fit is high.
- An eligibility failure overrides every score.
- Never describe fit as a probability of admission, interview, funding or selection. Do not rank missing evidence as demonstrated alignment.
