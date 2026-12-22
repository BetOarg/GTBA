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

    def test_format_without_url_extension_gets_real_extension(self):
        self.assertEqual(MODULE.FORMAT_SUFFIX["geojson"], ".geojson")
        self.assertEqual(MODULE.FORMAT_SUFFIX["shp"], ".zip")

    def test_sha256_file_is_stable(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.txt"
            path.write_bytes(b"GTBA")
            self.assertEqual(
                MODULE.sha256_file(path),
                "7939f76c82f653f97e97dcb4b8d57507a7963c3117850d2b3aedca90e41b5e38",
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
