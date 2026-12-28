# PhD candidate assessment and scoring

## Purpose

Evaluate fit against the advertised project and published criteria using supplied candidate evidence. The score measures documented alignment, not an admission probability. Keep mandatory eligibility, match score and evidence coverage independent.

When candidate assessment is requested, require a readable CV or structured academic profile, confirm any proposed research fields, and request transcripts, GPA/grading scale, language results and additional evidence only when a specific criterion requires them. Use supplied evidence; no candidate-only fields or personal scores in search-only mode. Do not assign personalized eligibility or match scores from research interests alone.

## Mandatory eligibility

Check each explicitly applicable requirement separately before ranking:
- Degree level, required discipline, degree completion timing, official equivalency or recognition, required credits or prerequisite courses.
- Mandatory GPA, grade or degree classification, using only official equivalencies where necessary.
- Accepted language evidence, component scores, explicit exemptions or later submission rules.
- Required experience, methods, certifications and application-specific documents where stated as mandatory.
- Nationality, residency, mobility, funding eligibility or visa-related requirements when explicitly stated by the position or official rules.

Classify each requirement as **meets**, **does not meet**, **unknown**, or **not applicable**. Explain the candidate evidence and official rule. Use overall **eligible** only when all applicable mandatory requirements are supported, **ineligible** if any explicitly mandatory criterion is confirmed unmet, and **eligibility unconfirmed** if an applicable mandatory requirement remains unresolved. Do not equate unpublished or missing evidence with a confirmed failure. Do not promise institutional recognition or admission.

Confirmed-ineligible positions remain in private working records; report only aggregate counts and reason categories in delivered coverage and summary, regardless of research fit. Do not award extra GPA points or convert grades unofficially.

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

## Recommendation rules and qualifying target

A current candidate-assessed vacancy counts as one qualifying match only when all of the following hold: unique official active vacancy, relevant research, confirmed hard filters, overall **eligible** (all applicable mandatory requirements supported), **definitive fit score ≥ 60**, and **evidence coverage ≥ 80**. Both the score and coverage are assessed separately; the qualifying threshold uses the score calculated and rounded as specified above.

- A confirmed mandatory failure overrides all scores and is classified ineligible.
- Unknown applicable mandatory eligibility remains eligibility-unconfirmed even if a definitive score meets the fit threshold.
- Coverage below 80% with confirmed eligibility is provisional; report a provisional value privately if calculable, not a definitive match.
- A definitive score below 60 with confirmed eligibility is below threshold.
- All of these unsuccessful candidate assessments are kept in private working records, not in any delivered workbook/CSV individual rows. Aggregate exclusion counts and reason categories are included in coverage and summary only. Do not invent qualifications or silently change the fit or evidence thresholds to reach 50.
- For candidate assessment, continue to the requested count of distinct verified eligible qualifying matches across selected countries (default 50), not merely 50 discovered relevant advertisements. Search-only never computes personal scores; it counts verified relevant opportunities meeting discovery filters.
- Never describe fit as a probability of admission, interview, funding or selection. Do not rank missing evidence as demonstrated alignment.

For reconciliation, classify each distinct verified relevant candidate-assessed record into exactly one primary outcome using precedence: confirmed ineligible; eligibility-unconfirmed; eligible but provisional/insufficient evidence; eligible definitive below threshold; eligible definitive qualifying. Preserve separate eligibility, fit and coverage values and all reason categories privately. Unverified leads, duplicate discoveries and vacancies failing discovery/open-status requirements are tracked outside the distinct verified relevant count.
