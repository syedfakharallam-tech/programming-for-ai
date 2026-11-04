"""Simple tests for the patient dataset toolkit."""

import tempfile
import unittest
from pathlib import Path

from patient_dataset import PatientDataset


SAMPLE = """patient_id,age,heart_rate,department
P1,45,78,General Medicine
P2,,88,Gen Med
P3,67,missing,Cardiology
P3,67,missing,Cardiology
P4,130,86,Neurology
"""


class TestPatientDataset(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        path = Path(self.temp.name) / "sample.csv"
        path.write_text(SAMPLE, encoding="utf-8")
        self.dataset = PatientDataset(path)

    def test_row_count(self):
        self.assertEqual(len(self.dataset.raw), 5)

    def test_required_columns(self):
        self.dataset.validate_required()

    def test_duplicate_count(self):
        self.assertEqual(self.dataset.audit()["exact_duplicates"], 1)

    def test_clean_removes_duplicate(self):
        self.assertEqual(len(self.dataset.clean()), 4)

    def test_clean_fills_missing_numbers(self):
        cleaned = self.dataset.clean()
        self.assertFalse(cleaned["age"].isna().any())
        self.assertFalse(cleaned["heart_rate"].isna().any())

    def test_imputation_flags_exist(self):
        cleaned = self.dataset.clean()
        self.assertIn("age_imputed", cleaned.columns)
        self.assertIn("heart_rate_imputed", cleaned.columns)


if __name__ == "__main__":
    unittest.main()
