# Task 04 — Document Limitations

## Contents
- `practice-data-original.csv` — unchanged supplied synthetic input.
- `working-data.csv` — separate working copy; no values were altered.
- `data-dictionary.csv` — supplied field descriptions.
- `limitations-report.md` — limitations report and interpretation.
- `validation-results.csv` — completed three-case validation template.
- `validation-evidence.txt` — expected/observed outcomes and evidence notes.
- `validate_data.py` — reproducible validation script.

## Requirements
Python 3.9 or later; pandas and NumPy.

```bash
pip install pandas numpy
python validate_data.py
```

Run the command from this folder. The script reads `practice-data-original.csv`, validates it, and writes a fresh `working-data.csv`, `validation-results.csv`, and `validation-evidence.txt`. It does not overwrite the original input. The negative-count test is performed on a separate in-memory synthetic copy.

## Validation rules
Required fields: `sample_id`, `gene_id`, `condition`, `raw_count`, `library_size`. Sample IDs must be unique; IDs and condition must not be blank; condition must be `control` or `comparison`; `raw_count` must be a non-negative integer; `library_size` must be a positive integer. Empty input is rejected. Missing values are reported, not imputed.

## Important limitation
The dataset is fictional. It has no batch metadata or documented experimental provenance, so batch effects cannot be evaluated and the values must not be treated as experimental or clinical evidence.
