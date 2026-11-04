"""Simple patient dataset loading, auditing, and cleaning."""

from pathlib import Path
import json
import pandas as pd


REQUIRED_COLUMNS = ["patient_id", "age", "heart_rate", "department"]


class PatientDataset:
    def __init__(self, path):
        self.path = Path(path)
        self.raw = pd.read_csv(
            self.path,
            dtype={"patient_id": "string"},
            keep_default_na=False,
        )

        # Turn common missing markers into real missing values.
        for column in self.raw.columns:
            self.raw[column] = self.raw[column].replace(
                ["", "missing", "N/A", "-"], pd.NA
            )

    def validate_required(self):
        missing = []
        for column in REQUIRED_COLUMNS:
            if column not in self.raw.columns:
                missing.append(column)

        if missing:
            raise ValueError(f"Missing required columns: {missing}")

    def audit(self):
        self.validate_required()

        report = {
            "row_count": int(len(self.raw)),
            "column_count": int(len(self.raw.columns)),
            "missing_values": {
                column: int(count)
                for column, count in self.raw.isna().sum().items()
            },
            "exact_duplicates": int(self.raw.duplicated().sum()),
        }

        # Count invalid numeric entries.
        report["invalid_values"] = {}
        for column, minimum, maximum in [
            ("age", 0, 120),
            ("heart_rate", 30, 220),
        ]:
            numbers = pd.to_numeric(self.raw[column], errors="coerce")
            invalid = numbers.notna() & (
                (numbers < minimum) | (numbers > maximum)
            )
            report["invalid_values"][column] = int(invalid.sum())

        return report

    def clean(self):
        self.validate_required()
        cleaned = self.raw.drop_duplicates().copy()

        # Make sure each patient ID is present and unique.
        if cleaned["patient_id"].isna().any():
            raise ValueError("Some patient IDs are missing.")

        if cleaned["patient_id"].duplicated().any():
            raise ValueError("Some patient IDs are repeated.")

        # Standardize common department names.
        department_names = {
            "Gen Med": "General Medicine",
            "General Med": "General Medicine",
            "General-Med": "General Medicine",
            "Cardio": "Cardiology",
        }
        cleaned["department"] = cleaned["department"].replace(
            department_names
        )

        # Convert numeric columns, replace impossible values with missing,
        # and fill missing values using the column median.
        for column, minimum, maximum in [
            ("age", 0, 120),
            ("heart_rate", 30, 220),
        ]:
            cleaned[column] = pd.to_numeric(
                cleaned[column], errors="coerce"
            )
            invalid = (
                (cleaned[column] < minimum)
                | (cleaned[column] > maximum)
            )
            cleaned.loc[invalid, column] = pd.NA

            cleaned[column + "_imputed"] = cleaned[column].isna()
            median = cleaned[column].median()
            cleaned[column] = cleaned[column].fillna(median)

        return cleaned.reset_index(drop=True)

    def save_audit(self, report, output_path):
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

    def save_cleaned(self, cleaned, output_path):
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        cleaned.to_csv(output_path, index=False)
