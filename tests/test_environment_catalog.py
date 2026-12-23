import csv
import tempfile
import unittest
from pathlib import Path

from scripts.validate_environment_catalog import validate_catalog


class EnvironmentCatalogTests(unittest.TestCase):
    def test_repository_catalog_is_valid(self):
        self.assertEqual(validate_catalog(), [])

    def test_duplicate_asset_ids_are_rejected(self):
        source = Path(__file__).resolve().parents[1] / "Assets" / "Environment" / "catalog.csv"
        with source.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            rows = list(reader)
            headers = reader.fieldnames
        rows.append(dict(rows[0]))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.csv"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
            self.assertTrue(any("duplicate asset_id" in error for error in validate_catalog(path)))

    def test_invalid_evidence_status_is_rejected(self):
        source = Path(__file__).resolve().parents[1] / "Assets" / "Environment" / "catalog.csv"
        with source.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            rows = list(reader)
            headers = reader.fieldnames
        rows[0]["evidence_status"] = "HISTORICAL_BUT_UNSOURCED"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.csv"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
            self.assertTrue(any("invalid evidence_status" in error for error in validate_catalog(path)))


if __name__ == "__main__":
    unittest.main()
