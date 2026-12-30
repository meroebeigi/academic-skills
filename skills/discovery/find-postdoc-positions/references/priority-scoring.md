# Research-first application priority scoring

Use only in candidate-assessment mode for confirmed qualifying and eligible-unconfirmed conditional opportunities with a definitive research match ≥60 and evidence coverage ≥80. Do not alter the research match, eligibility, verification or target counting. Priority is a planning aid, not a hiring probability; never rank conditional opportunities as confirmed recommendations.

## Default weights and criterion values

| Criterion | Weight | Value (0–100) |
| --- | ---: | --- |
| Research match | 65% | Unrounded definitive research match from [scoring methodology](scoring-methodology.md). |
| Deadline urgency | 15% | Known remaining calendar days: 0–3 = 100; 4–7 = 85; 8–14 = 70; 15–30 = 50; >30 = 25. Explicitly open rolling without fixed deadline = 25 (ongoing, no invented deadline). An independently verified open vacancy with no determinable deadline urgency is unknown. Check actual time/timezone where published before treating a vacancy as active. |
| Funding and employment terms | 10% | Evaluate stated soft salary/stipend/contract/benefit preferences against official terms: 100 meets, 50 partly meets, 0 documented mismatch; intermediate values only with explicit rationale. Unknown vacancy information stays unknown. No salary or currency estimates; compare only compatible amounts and basis. |
| Country preference | 5% | 100 preferred first-tier country, 50 acceptable lower-tier country, 0 explicitly least preferred but not excluded; if a numeric preference scale is explicitly provided, map to 0–100 transparently. Country hard filters always apply before scoring. |
| Contract duration | 5% | 100 preferred range, 50 acceptable but outside preferred range, 0 documented mismatch with soft preference. Explicit permanent or fixed-term requirements are handled as stated; unknown duration stays unknown. |

Confirm optional soft preferences in the search brief when supplied. If applicant is indifferent or does not state a preference, mark that preference criterion **not applicable**, not zero or neutral. Use the same applicability across the comparable run; deadline and match always apply. No country ordering is inferred from country selection. Do not reward salary simply for being larger without a candidate preference or a comparable published basis; funding inclusion by itself is not a soft preference.

## Adaptive calculation

Let A be the sum of original weights for applicable criteria. For each applicable criterion, effective weight = original weight × 100 / A. Nonapplicable preference weights are removed proportionally; never redistribute them to only one favored factor. Let K be the sum of original weights for criteria with known values among applicable criteria. Priority coverage = 100 × K / A. Priority score = sum(original weight × criterion value) / K if K > 0; null otherwise. For complete results K=A. If an applicable vacancy fact is unknown, do not mark it not applicable: retain its effective weight in coverage, label the score **incomplete**, display missing criteria, and treat the calculated known-only result as provisional priority, not a complete score. Round display to two decimals; compare unrounded values.

Example: candidate has no country, contract-duration or funding preference; A=80. Match 80, deadline 100, K=80 gives priority (65×80 + 15×100)/80 = 83.75; effective weights 81.25% and 18.75%. If funding preference is supplied but compensation unavailable, A=90, K=80, priority coverage 88.89% and known-only priority 83.75 marked incomplete.

## Sorting and transparency

For confirmed matches, sort complete priority scores descending, then incomplete scores descending in a visibly labeled subgroup, then match descending, earliest known application deadline (rolling/unknown last), then stable key. Never hide that incomplete priority values have shorter evidence coverage. Apply the same ordering separately to the Conditional Opportunities sheet without suggesting these are confirmed eligible. Provide original and effective weights, component values, statuses, rationale, coverage and missing information in Match Analysis; report priority score and status in the position/conditional lists. Use deadline sort alone for search-only, without ranking research compatibility or applicant preferences.

Flag deadlines independently at 3, 7, 14 and 30 calendar days (most urgent threshold first); rolling or unknown has no invented urgency alert. Priority does not change the 50 confirmed-match target or research-fit threshold. Recalculate urgency when comparing reports; distinguish elapsed time from actual vacancy changes.
