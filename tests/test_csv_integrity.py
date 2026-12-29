import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {"node_modules", "Build", "WorkingData", ".git"}


class CsvIntegrityTests(unittest.TestCase):
    def test_every_csv_is_rectangular_and_has_no_blank_rows(self):
        errors = []
        for path in sorted(ROOT.rglob("*.csv")):
            if SKIP & set(path.relative_to(ROOT).parts):
                continue
            with path.open(encoding="utf-8-sig", newline="") as stream:
                header, *rows = list(csv.reader(stream))
            for number, row in enumerate(rows, start=2):
                if len(row) != len(header):
                    errors.append(f"{path.relative_to(ROOT)} registro {number}: {len(row)} columnas, se esperaban {len(header)}")
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
