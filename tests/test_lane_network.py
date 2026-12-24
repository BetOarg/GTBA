import importlib.util
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts" / "validate_lane_network.py"
SPEC = importlib.util.spec_from_file_location("validate_lane_network", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class LaneNetworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "Data" / "Schemas" / "lane-network.schema.json").read_text(encoding="utf-8"))
        cls.example = json.loads((ROOT / "Data" / "Examples" / "lane-network-synthetic.json").read_text(encoding="utf-8"))

    def test_schema_is_valid_and_example_matches(self):
        Draft202012Validator.check_schema(self.schema)
        self.assertEqual(list(Draft202012Validator(self.schema).iter_errors(self.example)), [])

    def test_synthetic_example_is_semantically_valid(self):
        self.assertEqual(MODULE.validate_network(self.example), [])

    def test_unknown_lane_reference_is_rejected(self):
        network = json.loads(json.dumps(self.example))
        network["connections"][0]["from_lane"] = "MISSING"
        self.assertTrue(any("unknown from_lane" in error for error in MODULE.validate_network(network)))

    def test_disconnected_lane_connection_is_rejected(self):
        network = json.loads(json.dumps(self.example))
        network["lanes"][1]["from_node"] = "N_START"
        self.assertTrue(any("do not meet" in error for error in MODULE.validate_network(network)))

    def test_lane_endpoint_must_match_node(self):
        network = json.loads(json.dumps(self.example))
        network["lanes"][0]["points_m"][-1] = [41, 0]
        self.assertTrue(any("last point does not match" in error for error in MODULE.validate_network(network)))

    def test_signal_must_control_incoming_lane(self):
        network = json.loads(json.dumps(self.example))
        network["signals"][0]["controlled_incoming_lanes"] = ["L_OUT"]
        self.assertTrue(any("does not enter its node" in error for error in MODULE.validate_network(network)))

    def test_stop_must_reference_existing_lane(self):
        network = json.loads(json.dumps(self.example))
        network["stops"][0]["lane_id"] = "MISSING"
        self.assertTrue(any("unknown lane" in error for error in MODULE.validate_network(network)))


if __name__ == "__main__":
    unittest.main()
