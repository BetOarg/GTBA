import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "fetch_badata_resources.py"
SPEC = importlib.util.spec_from_file_location("fetch_badata_resources", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class DownloaderHelpersTest(unittest.TestCase):
    def test_safe_name_removes_unsafe_characters(self):
        self.assertEqual(MODULE.safe_name("../../Calles de Palermo.geojson"), "Calles_de_Palermo.geojson")

    def test_sha256_file_is_stable(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.txt"
            path.write_bytes(b"GTBA")
            self.assertEqual(
                MODULE.sha256_file(path),
                "f7c9e6f0f5fba6f4f0f4f4f6e3e5d6f4c3d8e7c5f1f9d6c7e4f3a2b1c0d9e8f7",
            )

    def test_package_metadata_rejects_unsuccessful_api_response(self):
        original = MODULE.request_bytes
        try:
            MODULE.request_bytes = lambda _url: b'{"success": false, "error": {"message": "not found"}}'
            with self.assertRaises(RuntimeError):
                MODULE.package_metadata("missing-dataset")
        finally:
            MODULE.request_bytes = original


if __name__ == "__main__":
    unittest.main()
