"""Read a startup snapshot and export LS01–03 references; never change the input or DW."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


def score_band(value):
    if value is None or not 0 <= value <= 10:
        return "Unknown"
    return ["0–<2", "2–<4", "4–<6", "6–<8", "8–10"][min(int(value // 2), 4)]


def experience_band(value):
    if value is None or value < 0:
        return "Unknown"
    return "<5 years" if value < 5 else "5–<10 years" if value < 10 else "10+ years"


def summary(rows):
    n = len(rows)
    failed = sum(row["failed"] for row in rows)
    return {"n": n, "failed": failed, "failure_rate": failed / n if n else None}


def groups(rows, *fields):
    buckets = defaultdict(list)
    for row in rows:
        buckets[tuple(row[field] for field in fields)].append(row)
    return [{**dict(zip(fields, key)), **summary(subset)} for key, subset in sorted(buckets.items())]


def pareto(rows):
    counts = Counter(row["failure_reason"] for row in rows if row["failed"])
    failed = sum(counts.values())
    running = 0
    result = []
    for label, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        running += count
        result.append({"reason": label, "count": count, "share": count / failed,
                       "cumulative_share": running / failed})
    return result


def references(rows):
    return {"kpi": summary(rows), "LS01": {"industry": groups(rows, "industry"), "pareto": pareto(rows)},
            "LS02": {"profile": groups(rows, "founder_profile"),
                     "experience": groups(rows, "experience_band"),
                     "matrix": groups(rows, "experience_band", "founder_profile")},
            "LS03": {"conflict": groups(rows, "conflict_band"),
                     "completeness": groups(rows, "completeness_band"),
                     "matrix": groups(rows, "conflict_band", "completeness_band"),
                     "mean_conflict": sum(r["conflict"] for r in rows) / len(rows) if rows else None,
                     "mean_completeness": sum(r["completeness"] for r in rows) / len(rows) if rows else None}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    source = args.csv.resolve(strict=True)
    output = args.output_dir.resolve()
    if source == output or output.is_file():
        raise ValueError("Output must be a directory distinct from the input CSV")
    checks = []

    def check(name, passed):
        checks.append({"case": name, "pass": bool(passed)})
        if not passed:
            raise ValueError("Source failed validation: " + name)

    check("score boundaries", [score_band(x) for x in [None, -1, 0, 2, 4, 6, 8, 10, 11]] ==
          ["Unknown", "Unknown", "0–<2", "2–<4", "4–<6", "6–<8", "8–10", "8–10", "Unknown"])
    check("experience boundaries", [experience_band(x) for x in [None, -1, 0, 5, 10]] ==
          ["Unknown", "Unknown", "<5 years", "5–<10 years", "10+ years"])
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        needed = {"startup_id", "industry", "funding_path", "founding_year", "failed", "outcome",
                  "failure_reason", "founder_prior_exits", "domain_experience_years",
                  "cofounder_conflict", "team_completeness"}
        check("required source fields", needed <= set(reader.fieldnames or []))
        rows = list(reader)
    check("unique startup grain", len(rows) == len({r["startup_id"] for r in rows}) and all(r["startup_id"] for r in rows))
    check("required values present", all(all(r[k] not in [None, ""] for k in needed) for r in rows))
    check("binary failed", {r["failed"] for r in rows} == {"0", "1"})
    profiles = {"0": "First-time", "1": "Prior venture", "2": "Prior successful exit"}
    for row in rows:
        row["failed"] = int(row["failed"])
        row["founder_profile"] = profiles[row["founder_prior_exits"]]
        row["experience_band"] = experience_band(float(row["domain_experience_years"]))
        row["conflict"] = float(row["cofounder_conflict"])
        row["completeness"] = float(row["team_completeness"])
        row["conflict_band"] = score_band(row["conflict"])
        row["completeness_band"] = score_band(row["completeness"])
    check("outcome and failure reason", all(bool(r["failed"]) == (r["outcome"] == "failed") ==
          (r["failure_reason"] != "survived") for r in rows))
    scopes = {"all": {}, "tech_saas": {"industry": "tech_saas"},
              "bootstrapped": {"funding_path": "bootstrapped"},
              "combined": {"industry": "tech_saas", "funding_path": "bootstrapped", "founding_year": "2017"},
              "year_2008": {"founding_year": "2008"}, "year_2021": {"founding_year": "2021"},
              "empty_1900": {"founding_year": "1900"}}
    subsets = {name: [r for r in rows if all(r[k] == v for k, v in filters.items())]
               for name, filters in scopes.items()}
    # CSV Upload uses COUNT to avoid native reaggregation warnings; reject a changed grain.
    for name, subset in subsets.items():
        check(name + "/COUNT equals COUNT_DISTINCT", len(subset) == len({r["startup_id"] for r in subset})
              and all(r["startup_id"].strip() for r in subset))
    refs = {name: references(subset) for name, subset in subsets.items()}
    check("project baseline", refs["all"]["kpi"] == {"n": 48000, "failed": 31587, "failure_rate": 31587 / 48000})
    check("combined baseline", refs["combined"]["kpi"]["n"] == 211 and refs["combined"]["kpi"]["failed"] == 136)
    check("LS01 dynamic Pareto order", [x["count"] for x in refs["combined"]["LS01"]["pareto"]] == [56, 36, 16, 10, 8, 5, 4, 1])
    for name, ref in refs.items():
        for report, field in [("LS01", "industry"), ("LS02", "profile"), ("LS02", "experience"),
                              ("LS02", "matrix"), ("LS03", "conflict"), ("LS03", "completeness"), ("LS03", "matrix")]:
            values = ref[report][field]
            check(name + "/" + report + "/" + field + "/preserve totals",
                  sum(x["n"] for x in values) == ref["kpi"]["n"] and sum(x["failed"] for x in values) == ref["kpi"]["failed"])
        check(name + "/Pareto total", sum(x["count"] for x in ref["LS01"]["pareto"]) == ref["kpi"]["failed"])
    check("LS02 nine cells", len(refs["all"]["LS02"]["matrix"]) == 9)
    check("LS03 twenty-five cells", len(refs["all"]["LS03"]["matrix"]) == 25)
    check("empty means BLANK", refs["empty_1900"]["kpi"]["failure_rate"] is None)
    output.mkdir(parents=True, exist_ok=True)
    result = {"checked_at": datetime.now(timezone.utc).isoformat(), "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "checks": checks, "passed": True, "ui_verified": False, "scopes": refs}
    (output / "looker_references.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"passed": True, "checks": len(checks), "scopes": len(refs), "ui_verified": False, "output": str(output / "looker_references.json")}))


if __name__ == "__main__":
    main()
