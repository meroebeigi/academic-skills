# Academic discovery processing toolkit

Use this offline Python toolkit **after the AI-assisted discovery and verification step**. It supports four independent record types: `phd`, `postdoc`, `masters`, and `supervisor`. It validates structure, calculates weighted scores from supplied assessments, normalizes duplicates, compares successful search snapshots, and exports tabular data. Nothing in this tool performs live discovery, verifies a vacancy, assesses a person's evidence, or sends applications. The original weekly PhD Excel tracker remains available unchanged.

## Setup and CLI

Python 3.10+ and openpyxl for Excel output:

```sh
python -m pip install -r tools/academic-discovery/requirements.txt
cd tools/academic-discovery
python -m unittest discover -s tests -v
python discovery.py validate fixtures/phd.json
python discovery.py normalize fixtures/phd.json --out /tmp/normal-phd.json
python discovery.py export /tmp/normal-phd.json --out /tmp/phd.xlsx
python discovery.py export /tmp/normal-phd.json --out /tmp/phd.csv
python discovery.py compare previous-success.json current.json --out changes.json --baseline-out next-success.json
python discovery.py score private-assessment.json --out private-score.json
```

All existing output files are protected from overwrite. Outputs are local; keep candidate documents, applicant history, and application drafts private. CSV/XLSX exports escape formula-like strings; the known applicant notes, submission and application-status fields are omitted by default, but arbitrary metadata and sources may themselves contain personal information: **review the entire export before sharing publicly**. To include applicant-owned fields in a private export, use `--include-applicant-data`.

Fixtures are deliberately fictional and use `example.invalid`; they do not represent verified opportunities, institutions, or people. No private applicant data is included.

## Snapshot contract (schema version 1)

See [snapshot.schema.json](snapshot.schema.json) for the structural contract. The CLI applies additional validation, including actual calendar dates and record type agreement. Example (fictional):

```json
{
  "schema_version": 1,
  "type": "postdoc",
  "verified_on": "2026-01-01",
  "complete": true,
  "scope": {"countries": ["Example country"], "topics": ["Example topic"], "search_mode": "search-only"},
  "records": [
    {
      "id": "example-university:PD01",
      "type": "postdoc",
      "title": "Fictional research post",
      "institution": "Example University",
      "country": "Example country",
      "official_url": "https://example.invalid/PD01",
      "verified_on": "2026-01-01",
      "status": "fixture-not-verified",
      "sources": [{"url": "https://example.invalid/PD01", "note": "Fictional"}],
      "deadline": "unknown",
      "metadata": {"fixture": true},
      "coverage": {"fixture": true}
    }
  ]
}
```

- **Identity:** `id` is a stable institution/provider-scoped vacancy, programme or researcher identifier. Use official IDs where available; otherwise derive a consistent ID from the canonical official URL during discovery. This tool does not invent an ID. Keep the same ID across runs. `type` must match snapshot type. The original official URL and source evidence are retained; canonical URL strips known marketing tags and fragments only.
- **Scope:** record identical search inputs, filters, countries, completeness rules, and modes when comparing successive snapshots. Even one filter change means a different baseline. For comprehensive searches, set `complete` false unless the requested institutional coverage and verification are complete. For target-driven searches, set it true only when the documented agreed stopping rule is met or a justified smaller complete result is delivered. A valid JSON schema is not proof of actual completeness.
- **Dates and status:** ISO calendar dates; deadline may be `null`, `"rolling"` or `"unknown"`. Preserve source-specific deadlines, funding, contact details, supervisor role, etc. in additional record fields or metadata. Status must be explicit, not inferred; this tool does not infer a live application deadline.
- **Sources:** array of URLs or objects containing a URL; objects may preserve evidence notes, source dates and claims. Do not copy candidate documents into these fields. `coverage`, if supplied, is an object describing record-specific discovery coverage or gaps; use a separate metadata field for numeric personal match-evidence coverage.
- **Deduplication:** exact equivalent rows with the same stable ID merge source lists. Conflicting rows for an ID, or different IDs sharing a canonical URL, are retained in review records and withheld from the accepted set. A conflict makes the normalized snapshot incomplete. The review records retain original rows for human resolution.
- **Snapshot comparison:** `new`, `updated`, `unchanged`, `no_longer_verified`, `not_observed_partial`, and `needs_review` are returned separately. Source revisions or verification dates alone are not substantive fact changes. Absence from current results never proves a vacancy closed, programme disappeared, or researcher left. Prior applicant notes, application status and submission dates are preserved for known or returning IDs. A partial/conflicting snapshot cannot produce a replacement baseline; the comparison report remains available and a baseline request exits with status 2. First baseline: normalize the snapshot, inspect any reviews/limitations, and keep it only if complete.
- **Exports:** preserve extra type-specific record fields and structured JSON values, excluding the known private fields unless requested. Excel includes a Summary sheet with snapshot completeness, scope, and conflict count. CSV is the accepted-row table only; retain its companion normalized JSON snapshot for completeness and conflict reviews.

## Score contract

`score` reads a separate private assessment JSON object:

```json
{
  "type": "postdoc",
  "candidate_evidence": {"reference": "private assessed CV and publications"},
  "mandatory_eligibility": "unknown",
  "evidence": {"research": 0.9, "technical": 1, "outputs": 0.8, "doctoral": 1, "other": null}
}
```

For PhD, weights are research 30, academic 25, technical 20, experience 15, other 10. For postdoc: research alignment 30, technical methods 25, research outputs and independence (`outputs`) 25, doctoral background (`doctoral`) 10, other requirements 10. Supply AI-reviewed alignment values between 0 and 1, or null where evidence is missing. Keep criterion-specific evidence and rationale privately; the script calculates, does not assess evidence. No personal score without candidate evidence. Evidence coverage is the sum of weights for assessed criteria. Weighted score divides the known weighted alignments by known weight, multiplied by 100. Minimum evidence coverage is 80%; otherwise only a provisional score is returned. A definitive score at least 60 plus confirmed eligibility is required for recommendation. Eligibility is independent and can be `eligible`, `ineligible`, `unknown`, or `not_assessed`. For master's and supervisors, use their distinct qualitative/eligibility methods; this tool does not invent a numeric rubric.

The output of this calculation measures evidence alignment, not an admission or hiring probability.
