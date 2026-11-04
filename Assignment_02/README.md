# Student Dataset Audit Toolkit

## Files

- `patient_dataset.py`: code to load, check, audit, clean, and save the data.
- `demo.py`: runs the program.
- `test_patient_dataset.py`: simple automated tests.
- `data/patients_messy.csv`: input CSV.
- `data/personal_cases.csv`: extra practice cases.
- `output/audit.json`: generated audit report.
- `output/patients_clean.csv`: generated cleaned data.
- `AI_USE.md`: AI-use disclosure.

## Run

From the course repository root, use the existing environment:

```powershell
uv run python Assignment_02/demo.py
uv run python -m unittest discover -s Assignment_02 -p "test_*.py" -v
```

## Rules

- Required columns are `patient_id`, `age`, `heart_rate`, and `department`.
- Common missing markers are treated as missing.
- Exact duplicate rows are removed.
- Age must be 0–120.
- Heart rate must be 30–220.
- Invalid or missing numeric values are filled with the column median.
- The program writes an audit JSON and a cleaned CSV.

## Important

The CSV included here is only the nine-row sample, not the complete 100-row file expected for the assignment. Replace it with the original instructor-provided `patients_messy.csv` before submission. Keep the original source file unchanged.
