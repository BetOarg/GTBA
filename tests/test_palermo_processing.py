import importlib.util
import tempfile
import unittest
from pathlib import Path

import geopandas as gpd
from shapely.geometry import LineString, Polygon

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "prepare_palermo_gis.py"
SPEC = importlib.util.spec_from_file_location("prepare_palermo_gis", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class PalermoProcessingTests(unittest.TestCase):
    def test_normalize_text(self):
        self.assertEqual(MODULE.normalize_text("  PALERMO   "), "palermo")

    def test_choose_name_column(self):
        frame = gpd.GeoDataFrame({"nombre": ["Palermo"]}, geometry=[Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])], crs="EPSG:4326")
        self.assertEqual(MODULE.choose_name_column(frame), "nombre")

    def test_repair_geometries_counts_invalid_features(self):
        bowtie = Polygon([(0, 0), (1, 1), (0, 1), (1, 0), (0, 0)])
        frame = gpd.GeoDataFrame({"id": [1]}, geometry=[bowtie], crs="EPSG:4326")
        repaired, count = MODULE.repair_geometries(frame)
        self.assertEqual(count, 1)
        self.assertTrue(repaired.geometry.iloc[0].is_valid)

    def test_geojson_without_crs_uses_rfc7946_default(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.geojson"
            path.write_text(
                '{"type":"FeatureCollection","features":[{"type":"Feature","properties":{"nombre":"Palermo"},"geometry":{"type":"Polygon","coordinates":[[[0,0],[1,0],[1,1],[0,1],[0,0]]]}}]}',
                encoding="utf-8",
            )
            frame, note = MODULE.read_layer(path)
            self.assertEqual(frame.crs.to_epsg(), 4326)
            self.assertIn("EPSG:4326", note)

    def test_resource_path_requires_manifest_entry_and_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "layer.geojson"
            path.write_text("{}", encoding="utf-8")
            manifest = {"downloads": [{"resource_id": "abc", "path": str(path), "status": "downloaded"}]}
            self.assertEqual(MODULE.resource_path(manifest, "abc"), path)
            with self.assertRaises(FileNotFoundError):
                MODULE.resource_path(manifest, "missing")


if __name__ == "__main__":
    unittest.main()
