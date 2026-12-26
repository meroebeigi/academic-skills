"""Deterministic processing; does not discover, interpret or verify web evidence."""
from __future__ import annotations

import argparse
import copy
import csv
import json
import re
import sys
import tempfile
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TYPES = {"phd", "postdoc", "masters", "supervisor"}
WEIGHTS = {
    "phd": {"research": 30, "academic": 25, "technical": 20, "experience": 15, "other": 10},
    "postdoc": {"research": 30, "technical": 25, "outputs": 25, "doctoral": 10, "other": 10},
}
ELIGIBILITY = {"eligible", "ineligible", "unknown", "not_assessed"}
CORE = ("id", "type", "title", "institution", "country", "official_url", "verified_on",
        "status", "sources", "deadline", "metadata", "applicant_notes", "coverage")
APPLICANT_FIELDS = {"applicant_notes", "application_status", "submission_date"}
VOLATILE_FIELDS = {"verified_on", "sources"} | APPLICANT_FIELDS
TRACKING_QUERY = {"fbclid", "gclid", "msclkid"}

def canonical_url(value):
    """Normalize safe URL components, remove fragments and known marketing tags only."""
    if not isinstance(value, str) or not value.strip() or any(c.isspace() for c in value):
        raise ValueError("URL must be a nonempty http(s) URL with no whitespace")
    p = urlsplit(value)
    if p.scheme.lower() not in ("http", "https") or not p.hostname or p.username or p.password:
        raise ValueError("URL must be http(s) without credentials")
    try:
        port = p.port
    except ValueError as exc:
        raise ValueError("URL has invalid port") from exc
    host = p.hostname.lower()
    if ":" in host:
        host = "[" + host + "]"
    if port and (p.scheme.lower(), port) not in {("http", 80), ("https", 443)}:
        host += ":" + str(port)
    query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in TRACKING_QUERY]
    # Preserve query ordering and path, which may be significant.
    return urlunsplit((p.scheme.lower(), host, p.path or "/", urlencode(query), ""))

def iso_date(value, label):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError(f"{label} must be YYYY-MM-DD")
    return date.fromisoformat(value)

def nonempty(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be nonempty text")
    return value.strip()

def record_key(record):
    # ID must be stable and scoped by provider/institution, supplied by discovery.
    return record["type"], record["id"]

def source_url(source):
    if isinstance(source, str):
        return canonical_url(source)
    if isinstance(source, dict) and "url" in source:
        return canonical_url(source["url"])
    raise ValueError("sources entries must be URLs or objects containing a url")

def normalize_record(record, discovery_type):
    if not isinstance(record, dict):
        raise ValueError("record must be an object")
    result = copy.deepcopy(record)
    for field in ("id", "type", "title", "institution", "country", "status"):
        result[field] = nonempty(record.get(field), field)
    if result["type"] != discovery_type:
        raise ValueError("record type differs from snapshot type")
    canonical_url(record.get("official_url"))
    # Preserve original official link, derive canonical URL separately for identity checks.
    result["canonical_url"] = canonical_url(result["official_url"])
    iso_date(record.get("verified_on"), "verified_on")
    sources = record.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("sources must contain at least one source URL")
    for source in sources:
        source_url(source)
        if isinstance(source, dict) and source.get("verified_on") is not None:
            iso_date(source["verified_on"], "source.verified_on")
    deadline = record.get("deadline")
    if deadline is not None and deadline not in ("rolling", "unknown"):
        iso_date(deadline, "deadline")
    if record.get("metadata") is not None and not isinstance(record["metadata"], dict):
        raise ValueError("metadata must be an object")
    if record.get("coverage") is not None and not isinstance(record["coverage"], dict):
        raise ValueError("coverage must be an object describing sources/limitations")
    return result

def normalize_snapshot(data):
    if not isinstance(data, dict):
        raise ValueError("snapshot must be an object")
    if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise ValueError("schema_version must equal 1")
    kind = data.get("type")
    if kind not in TYPES:
        raise ValueError("unsupported snapshot type")
    iso_date(data.get("verified_on"), "snapshot.verified_on")
    if type(data.get("complete")) is not bool:
        raise ValueError("complete must be boolean")
    if not isinstance(data.get("scope"), dict) or not data["scope"]:
        raise ValueError("scope must be a nonempty object recording search filters")
    if not isinstance(data.get("records"), list):
        raise ValueError("records must be a list")
    snapshot = copy.deepcopy(data)
    snapshot["records"] = [normalize_record(row, kind) for row in data["records"]]
    return snapshot

def comparable(record):
    # Sources and date may change when reverifying unchanged facts. Preserve them in every snapshot.
    return {k: v for k, v in record.items()
            if k not in VOLATILE_FIELDS and k not in {"canonical_url", "official_url"}} | {
        "official_url": record["canonical_url"]
    }

def deduplicate(snapshot):
    """Identical factual rows merge sources; contradictions remain in review records."""
    groups = defaultdict(list)
    for record in snapshot["records"]:
        groups[record_key(record)].append(record)
    accepted, reviews = {}, []
    duplicates = 0
    for key, rows in groups.items():
        duplicates += len(rows) - 1
        if any(comparable(row) != comparable(rows[0]) or
               any(row.get(k) != rows[0].get(k) for k in APPLICANT_FIELDS)
               for row in rows[1:]):
            reviews.append({"reason": "conflicting rows with same id", "ids": [key[1]], "records": rows})
            continue
        selected = copy.deepcopy(max(rows, key=lambda x: x["verified_on"]))
        selected["sources"] = []
        for row in rows:
            for source in row["sources"]:
                if source not in selected["sources"]:
                    selected["sources"].append(source)
        accepted[key] = selected
    by_url = defaultdict(list)
    for key, row in accepted.items():
        by_url[row["canonical_url"]].append(key)
    for keys in by_url.values():
        if len(keys) > 1:
            reviews.append({"reason": "canonical URL shared by different ids; review identity",
                            "ids": [key[1] for key in keys], "records": [accepted[key] for key in keys]})
            for key in keys:
                del accepted[key]
    clean = copy.deepcopy(snapshot)
    clean["records"] = [accepted[k] for k in sorted(accepted)]
    # Retain conflict rows for review, not accepted records.
    clean["deduplication"] = {"duplicate_count": duplicates, "needs_review": reviews}
    if reviews:
        clean["complete"] = False
    return clean

def prepare(data):
    normalized = normalize_snapshot(data)
    prior_review = normalized.get("deduplication", {}).get("needs_review", [])
    clean = deduplicate(normalized)
    if prior_review:
        clean["deduplication"]["needs_review"] = prior_review + clean["deduplication"]["needs_review"]
        clean["complete"] = False
    return clean

def compare(previous, current):
    previous, current = prepare(previous), prepare(current)
    if previous["type"] != current["type"] or previous["scope"] != current["scope"]:
        raise ValueError("snapshots must have the same discovery type and exact search scope")
    if not previous["complete"]:
        raise ValueError("previous successful baseline must be complete and conflict-free")
    if current["verified_on"] < previous["verified_on"]:
        raise ValueError("current snapshot is older than baseline")
    old = {record_key(x): x for x in previous["records"]}
    new = {record_key(x): x for x in current["records"]}
    report = {"type": current["type"], "scope": current["scope"], "current_complete": current["complete"],
              "new": [], "updated": [], "unchanged": [], "no_longer_verified": [], "not_observed_partial": [],
              "needs_review": current["deduplication"]["needs_review"]}
    blocked = {identity for issue in report["needs_review"] for identity in issue["ids"]}
    history = copy.deepcopy(previous.get("applicant_history", {}))
    merged = copy.deepcopy(current)
    merged["records"] = []
    for key, record in new.items():
        latest = copy.deepcopy(record)
        before = old.get(key)
        if before is None:
            for field, value in history.get(latest["id"], {}).items():
                if field in APPLICANT_FIELDS:
                    latest[field] = copy.deepcopy(value)
            report["new"].append(latest)
        else:
            # Applicant-created notes/status from the prior baseline carry forward.
            for field in APPLICANT_FIELDS:
                if field in before:
                    latest[field] = copy.deepcopy(before[field])
            facts_before, facts_after = comparable(before), comparable(latest)
            changed = sorted(k for k in set(facts_before) | set(facts_after)
                             if facts_before.get(k) != facts_after.get(k))
            if changed:
                report["updated"].append({"id": key[1], "changed_fields": changed,
                                          "previous": before, "current": latest})
            else:
                report["unchanged"].append(latest)
        merged["records"].append(latest)
    for key in sorted(old.keys() - new.keys()):
        if key[1] in blocked:
            continue
        group = "no_longer_verified" if current["complete"] else "not_observed_partial"
        report[group].append(old[key])
    # Preserve applicant-owned fields for records not seen on later complete runs in a history map.
    for key, record in old.items():
        values = {k: record[k] for k in APPLICANT_FIELDS if k in record}
        if values:
            history[key[1]] = values
    merged["applicant_history"] = history
    report["interpretation"] = "Absence does not establish closure, ineligibility or departure."
    report["baseline_ready"] = current["complete"]
    return report, merged if current["complete"] else None

def score(kind, evidence, candidate_evidence, mandatory_eligibility):
    if kind not in WEIGHTS:
        raise ValueError("personal weighted scoring is supported only for phd and postdoc")
    if mandatory_eligibility not in ELIGIBILITY:
        raise ValueError("mandatory_eligibility must be eligible/ineligible/unknown/not_assessed")
    if not isinstance(evidence, dict) or set(evidence) - set(WEIGHTS[kind]):
        raise ValueError("evidence must be an object with known rubric criteria")
    if not candidate_evidence:
        if any(v is not None for v in evidence.values()):
            raise ValueError("candidate evidence required before personal scoring")
        return {"score": None, "provisional_score": None, "coverage": 0,
                "mandatory_eligibility": "not_assessed", "recommendation": "not_assessed"}
    known = [(w, evidence.get(k)) for k, w in WEIGHTS[kind].items() if evidence.get(k) is not None]
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not 0 <= v <= 1 for w, v in known):
        raise ValueError("rubric alignments must be between 0 and 1 or null")
    coverage = sum(w for w, v in known)
    value = round(100 * sum(w * v for w, v in known) / coverage, 2) if coverage else None
    definitive = value if coverage >= 80 else None
    if mandatory_eligibility == "ineligible":
        recommendation = "ineligible"
    elif coverage < 80:
        recommendation = "insufficient_evidence"
    elif definitive < 60:
        recommendation = "below_threshold"
    elif mandatory_eligibility != "eligible":
        recommendation = "eligibility_unconfirmed"
    else:
        recommendation = "recommended"
    return {"score": definitive, "provisional_score": value if coverage < 80 else None,
            "coverage": coverage, "mandatory_eligibility": mandatory_eligibility,
            "recommendation": recommendation}

def safe_cell(value):
    if isinstance(value, (dict, list)):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True)
    if isinstance(value, str) and (value.lstrip().startswith(("=", "+", "-", "@")) or
                                  value.startswith(("\t", "\r", "\n"))):
        return "'" + value
    return value

def output_rows(snapshot):
    fields = list(CORE) + sorted({k for row in snapshot["records"] for k in row if k not in CORE})
    return fields, [[safe_cell(row.get(field)) for field in fields] for row in snapshot["records"]]

def export(snapshot, path, include_applicant_data=False):
    # Applicant notes/history can be sensitive; exclude from default exports.
    snapshot = prepare(snapshot)
    if not include_applicant_data:
        for record in snapshot["records"]:
            for key in APPLICANT_FIELDS:
                record.pop(key, None)
    fields, rows = output_rows(snapshot)
    if not include_applicant_data:
        indices = [i for i, key in enumerate(fields) if key not in APPLICANT_FIELDS]
        fields, rows = [fields[i] for i in indices], [[row[i] for i in indices] for row in rows]
    if path.suffix.lower() not in {".csv", ".xlsx"}:
        raise ValueError("export extension must be .csv or .xlsx")
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise ValueError("refusing to overwrite an existing export")
    with tempfile.NamedTemporaryFile(dir=path.parent, suffix=path.suffix, delete=False) as handle:
        temp = Path(handle.name)
    try:
        if path.suffix.lower() == ".csv":
            with temp.open("w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file)
                writer.writerow(fields)
                writer.writerows(rows)
        else:
            from openpyxl import Workbook
            from openpyxl.styles import Alignment, Font
            from openpyxl.utils import get_column_letter
            wb = Workbook()
            ws = wb.active
            ws.title = "Records"
            ws.append(fields)
            for row in rows:
                ws.append(row)
                for cell in ws[ws.max_row]:
                    if isinstance(cell.value, str):
                        cell.data_type = "s"
                    cell.alignment = Alignment(vertical="top", wrap_text=True)
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            for cell in ws[1]:
                cell.font = Font(bold=True)
                ws.column_dimensions[get_column_letter(cell.column)].width = 28
            summary = wb.create_sheet("Summary")
            for key, value in (("type", snapshot["type"]), ("complete", snapshot["complete"]),
                               ("verified_on", snapshot["verified_on"]), ("scope", snapshot["scope"]),
                               ("records", len(rows)), ("conflict_reviews", len(snapshot["deduplication"]["needs_review"]))):
                summary.append((key, safe_cell(value)))
            wb.save(temp)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)

def read_json(path):
    with path.open(encoding="utf-8") as file:
        return json.load(file)

def write_json(path, data):
    if path.exists():
        raise ValueError(f"refusing to overwrite existing file: {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".json", mode="w", encoding="utf-8", delete=False) as file:
        temp = Path(file.name)
        try:
            json.dump(data, file, ensure_ascii=False, indent=2, allow_nan=False)
            file.write("\n")
        except Exception:
            temp.unlink(missing_ok=True)
            raise
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd in ("validate", "normalize", "export"):
        p = sub.add_parser(cmd)
        p.add_argument("snapshot", type=Path)
        if cmd != "validate":
            p.add_argument("--out", type=Path, required=True)
        if cmd == "export":
            p.add_argument("--include-applicant-data", action="store_true")
    p = sub.add_parser("compare")
    p.add_argument("previous", type=Path)
    p.add_argument("current", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--baseline-out", type=Path)
    p = sub.add_parser("score")
    p.add_argument("assessment", type=Path)
    p.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "validate":
            clean = prepare(read_json(args.snapshot))
            print(json.dumps({"valid": True, "complete": clean["complete"],
                              "records": len(clean["records"]), "needs_review": len(clean["deduplication"]["needs_review"])}))
        elif args.command == "normalize":
            write_json(args.out, prepare(read_json(args.snapshot)))
        elif args.command == "export":
            export(read_json(args.snapshot), args.out, args.include_applicant_data)
        elif args.command == "compare":
            report, baseline = compare(read_json(args.previous), read_json(args.current))
            if args.baseline_out and baseline is not None:
                if args.baseline_out == args.out or args.baseline_out.exists():
                    raise ValueError("baseline output must be a new path distinct from the report")
            write_json(args.out, report)
            if args.baseline_out:
                if baseline is None:
                    print("Partial/conflicting snapshot: baseline not written.", file=sys.stderr)
                    return 2
                write_json(args.baseline_out, baseline)
        else:
            a = read_json(args.assessment)
            write_json(args.out, score(a["type"], a["evidence"], a.get("candidate_evidence"),
                                      a.get("mandatory_eligibility", "not_assessed")))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
