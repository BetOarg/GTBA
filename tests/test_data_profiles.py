import importlib.util
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts" / "validate_data_profiles.py"
SPEC = importlib.util.spec_from_file_location("validate_data_profiles", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class DataProfileTests(unittest.TestCase):
    def test_schemas_are_valid_draft_2020_12(self):
        for name in ("vehicle-profile.schema.json", "traffic-profile.schema.json"):
            schema = json.loads((ROOT / "Data" / "Schemas" / name).read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)

    def test_examples_validate_against_schemas(self):
        pairs = (
            ("vehicle-profile.schema.json", "vehicle-falcon-player.json"),
            ("traffic-profile.schema.json", "traffic-palermo-afternoon.json"),
        )
        for schema_name, example_name in pairs:
            with self.subTest(example=example_name):
                schema = json.loads((ROOT / "Data" / "Schemas" / schema_name).read_text(encoding="utf-8"))
                example = json.loads((ROOT / "Data" / "Examples" / example_name).read_text(encoding="utf-8"))
                self.assertEqual(list(Draft202012Validator(schema).iter_errors(example)), [])

    def test_traffic_weights_sum_to_one(self):
        example = json.loads((ROOT / "Data" / "Examples" / "traffic-palermo-afternoon.json").read_text(encoding="utf-8"))
        self.assertAlmostEqual(sum(item["weight"] for item in example["vehicles"]), 1.0, places=6)

    def test_vehicle_and_traffic_ids_exist_in_catalog(self):
        rows = MODULE.csv.DictReader((ROOT / "Assets" / "Vehicles" / "catalog.csv").open(encoding="utf-8-sig", newline=""))
        known = {row["asset_id"] for row in rows}
        vehicle = json.loads((ROOT / "Data" / "Examples" / "vehicle-falcon-player.json").read_text(encoding="utf-8"))
        traffic = json.loads((ROOT / "Data" / "Examples" / "traffic-palermo-afternoon.json").read_text(encoding="utf-8"))
        self.assertIn(vehicle["asset_id"], known)
        self.assertTrue(all(item["asset_id"] in known for item in traffic["vehicles"]))

    def test_historical_traffic_requires_methodology_and_references(self):
        schema = json.loads((ROOT / "Data" / "Schemas" / "traffic-profile.schema.json").read_text(encoding="utf-8"))
        profile = json.loads((ROOT / "Data" / "Examples" / "traffic-palermo-afternoon.json").read_text(encoding="utf-8"))
        profile["weight_basis"] = "historical_data"
        profile["evidence_status"] = "reviewed"
        self.assertTrue(list(Draft202012Validator(schema).iter_errors(profile)))


if __name__ == "__main__":
    unittest.main()
