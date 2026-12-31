import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "practice-data-original.csv"
REQUIRED = ["sample_id", "gene_id", "condition", "raw_count", "library_size"]
ALLOWED_CONDITIONS = {"control", "comparison"}

def validate(frame):
    errors = []
    if frame is None or frame.empty:
        return ["Input is empty or missing"]
    missing = [c for c in REQUIRED if c not in frame.columns]
    if missing:
        return ["Missing required columns: " + ", ".join(missing)]
    if frame[REQUIRED].isna().any().any():
        errors.append("Missing values found in required fields")
    for col in ["sample_id", "gene_id", "condition"]:
        if frame[col].astype("string").str.strip().eq("").any():
            errors.append(f"Blank values found in {col}")
    if frame["sample_id"].duplicated().any():
        errors.append("Duplicate sample_id values found")
    if not set(frame["condition"].dropna().unique()).issubset(ALLOWED_CONDITIONS):
        errors.append("Unexpected condition label found")
    for col in ["raw_count", "library_size"]:
        values = pd.to_numeric(frame[col], errors="coerce")
        if values.isna().any():
            errors.append(f"{col} contains non-numeric or missing values")
        elif (values < 0).any() if col == "raw_count" else (values <= 0).any():
            errors.append(f"{col} violates numeric range constraint")
        elif not np.equal(values, np.floor(values)).all():
            errors.append(f"{col} contains non-integer values")
    return errors

def main():
    data = pd.read_csv(SOURCE)
    errors = validate(data)
    if errors:
        raise SystemExit("Source validation failed: " + "; ".join(errors))
    data.to_csv(ROOT / "working-data.csv", index=False)
    empty_errors = validate(pd.DataFrame(columns=data.columns))
    bad = data.copy()
    bad.loc[0, "raw_count"] = -1
    bad_errors = validate(bad)
    results = [
        ["T01", "Normal input", "Valid dataset accepted; no validation errors", f"Accepted; {len(data)} rows; 0 errors", "PASS", "working-data.csv; validator returned zero errors"],
        ["T02", "Missing or empty input", "Empty input rejected with a clear message", "Rejected; " + "; ".join(empty_errors), "PASS" if empty_errors else "FAIL", "Empty DataFrame test"],
        ["T03", "Constraint violation", "Negative raw_count rejected", "Rejected; " + "; ".join(bad_errors), "PASS" if any("raw_count violates" in x for x in bad_errors) else "FAIL", "Synthetic in-memory copy; source unchanged"]
    ]
    pd.DataFrame(results, columns=["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"]).to_csv(ROOT / "validation-results.csv", index=False)
    with (ROOT / "validation-evidence.txt").open("w", encoding="utf-8") as f:
        f.write("TASK 04 VALIDATION EVIDENCE\n\n")
        for row in results:
            f.write(" | ".join(row) + "\n")
    print(f"Validated {len(data)} records. Source checks: {len(errors)} errors.")
    print("Wrote working-data.csv, validation-results.csv, validation-evidence.txt")

if __name__ == "__main__":
    main()
