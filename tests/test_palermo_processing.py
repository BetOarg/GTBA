import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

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

    def test_end_to_end_synthetic_processing_writes_geopackage(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_specs = {
                "roads": (MODULE.RESOURCE_IDS["roads"], gpd.GeoDataFrame(
                    {"id": [1]}, geometry=[LineString([(-58.46, -34.57), (-58.39, -34.57)])], crs="EPSG:4326")),
                "blocks": (MODULE.RESOURCE_IDS["blocks"], gpd.GeoDataFrame(
                    {"id": [1]}, geometry=[Polygon([(-58.44, -34.56), (-58.42, -34.56), (-58.42, -34.58), (-58.44, -34.58)])], crs="EPSG:4326")),
                "green_spaces": (MODULE.RESOURCE_IDS["green_spaces"], gpd.GeoDataFrame(
                    {"nombre": ["Parque de prueba"]}, geometry=[Polygon([(-58.435, -34.565), (-58.425, -34.565), (-58.425, -34.575), (-58.435, -34.575)])], crs="EPSG:4326")),
                "neighborhoods": (MODULE.RESOURCE_IDS["neighborhoods"], gpd.GeoDataFrame(
                    {"nombre": ["Palermo"]}, geometry=[Polygon([(-58.45, -34.55), (-58.40, -34.55), (-58.40, -34.60), (-58.45, -34.60)])], crs="EPSG:4326")),
            }
            entries = []
            for role, (resource_id, frame) in source_specs.items():
                path = root / f"{role}.geojson"
                frame.to_file(path, driver="GeoJSON")
                entries.append({"resource_id": resource_id, "path": str(path), "status": "downloaded"})
            manifest_path = root / "manifest.json"
            manifest_path.write_text(json.dumps({"downloads": entries, "errors": []}), encoding="utf-8")
            output = root / "output"
            with patch.object(sys, "argv", ["prepare_palermo_gis.py", "--manifest", str(manifest_path), "--output", str(output)]):
                self.assertEqual(MODULE.main(), 0)
            gpkg = output / "gtba_palermo_reference.gpkg"
            self.assertTrue(gpkg.is_file())
            layers = set(gpd.list_layers(gpkg)["name"])
            self.assertIn("aoi_palermo_actual", layers)
            self.assertIn("calles_palermo_actual", layers)
            self.assertIn("manzanas_palermo_actual", layers)
            self.assertIn("espacios_verdes_palermo_actual", layers)


if __name__ == "__main__":
    unittest.main()
