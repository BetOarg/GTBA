import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "validate_vehicle_catalog.py"
SPEC = importlib.util.spec_from_file_location("validate_vehicle_catalog", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class VehicleCatalogTests(unittest.TestCase):
    def test_repository_catalog_is_valid(self):
        rows = MODULE.load_catalog()
        self.assertEqual(MODULE.validate(rows), [])

    def test_duplicate_ids_are_rejected(self):
        row = {
            "asset_id": "DUP-001", "category": "car", "base_model": "Example",
            "variant_or_configuration": "sedan", "1978_presence": "unknown",
            "role": "traffic", "priority": "P3", "production_status": "backlog",
            "evidence_status": "needs_research", "notes": "test",
        }
        self.assertTrue(any("Duplicate asset IDs" in error for error in MODULE.validate([row, row])))

    def test_invalid_production_state_is_rejected(self):
        row = {
            "asset_id": "TEST-001", "category": "car", "base_model": "Example",
            "variant_or_configuration": "sedan", "1978_presence": "unknown",
            "role": "traffic", "priority": "P3", "production_status": "done",
            "evidence_status": "needs_research", "notes": "test",
        }
        self.assertTrue(any("invalid production_status" in error for error in MODULE.validate([row])))

    def test_validated_is_not_a_catalog_state(self):
        row = {
            "asset_id": "TEST-002", "category": "car", "base_model": "Example",
            "variant_or_configuration": "sedan", "1978_presence": "unknown",
            "role": "traffic", "priority": "P3", "production_status": "validated",
            "evidence_status": "needs_research", "notes": "test",
        }
        self.assertTrue(any("invalid production_status" in error for error in MODULE.validate([row])))


if __name__ == "__main__":
    unittest.main()
