"""Run the patient dataset toolkit."""

from pathlib import Path
import json
from patient_dataset import PatientDataset


HERE = Path(__file__).resolve().parent
dataset = PatientDataset(HERE / "data" / "patients_messy.csv")

report = dataset.audit()
cleaned = dataset.clean()

dataset.save_audit(report, HERE / "output" / "audit.json")
dataset.save_cleaned(cleaned, HERE / "output" / "patients_clean.csv")

print("Audit report:")
print(json.dumps(report, indent=4))
print("\nCleaned rows:", len(cleaned))
print("Files saved in the output folder.")
