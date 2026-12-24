import importlib.util
import math
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "export_unreal_local.py"
SPEC = importlib.util.spec_from_file_location("export_unreal_local", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class UnrealExportTests(unittest.TestCase):
    def test_nan_property_becomes_json_null(self):
        self.assertIsNone(MODULE.python_value(float("nan")))

    def test_numpy_scalar_is_converted_to_python_scalar(self):
        try:
            import numpy as np
        except ImportError:
            self.skipTest("NumPy is not installed")
        self.assertEqual(MODULE.python_value(np.int64(7)), 7)

    def test_expected_crs_is_metric_utm_21s(self):
        self.assertEqual(MODULE.EXPECTED_CRS, "EPSG:32721")


if __name__ == "__main__":
    unittest.main()
