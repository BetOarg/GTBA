import importlib.util
import json
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HAS_TRIMESH = importlib.util.find_spec("trimesh") is not None


def gltf_json(path: Path) -> dict:
    data = path.read_bytes()
    length = struct.unpack("<I", data[12:16])[0]
    return json.loads(data[20 : 20 + length])


@unittest.skipUnless(HAS_TRIMESH, "requiere requirements-3d.txt")
class VehicleGlbTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "scripts"))

    def test_axes_pivots_and_shared_materials(self):
        import trimesh
        from vehicle_glb import export_vehicle

        def part(size, center):
            mesh = trimesh.creation.box(extents=size)
            mesh.apply_translation(center)
            mesh.visual.face_colors = [10, 20, 30, 255]
            return mesh

        # +X adelante, +Y izquierda, +Z arriba.
        parts = [("body", part([4.0, 2.0, 1.0], [0, 0, 0.8])), ("wheel_front_left", part([0.6, 0.2, 0.6], [1.4, 0.9, 0.3]))]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "car.glb"
            export_vehicle(parts, path)
            scene = trimesh.load(path, force="scene")
            data = gltf_json(path)
        width, height, length = scene.extents
        self.assertAlmostEqual(width, 2.0, places=5)
        self.assertAlmostEqual(height, 1.3, places=5)
        self.assertAlmostEqual(length, 4.0, places=5)
        self.assertAlmostEqual(scene.bounds[0][1], 0.0, places=5)
        pivot = scene.graph.get("wheel_front_left")[0][:3, 3]
        for value, expected in zip(pivot, (0.9, 0.3, 1.4)):
            self.assertAlmostEqual(value, expected, places=5)
        self.assertGreater(pivot[0], 0.0, "la izquierda del vehículo es +X en glTF")
        self.assertGreater(pivot[2], 0.0, "el frente del vehículo es +Z en glTF")
        self.assertEqual(len(data["materials"]), 1)

    def test_generators_run_from_a_clean_copy_and_stand_upright(self):
        import shutil
        import trimesh

        with tempfile.TemporaryDirectory() as folder:
            shutil.copytree(ROOT / "scripts", Path(folder) / "scripts")
            for name in ("generate_vehicle_proxies", "generate_falcon_1978_interior", "generate_dodge_1500_rural_1978"):
                subprocess.run([sys.executable, str(Path(folder) / "scripts" / f"{name}.py")], check=True, capture_output=True)
            files = sorted((Path(folder) / "Build" / "3D" / "Vehicles").glob("*.glb"))
            self.assertEqual(len(files), 5)
            for path in files:
                scene = trimesh.load(path, force="scene")
                width, height, length = scene.extents
                self.assertGreater(length, width, path.name)
                self.assertLess(abs(scene.bounds[0][1]), 0.05, f"{path.name}: no apoya en el suelo")

            falcon = trimesh.load(next(p for p in files if "Interior" in p.name), force="scene")
            self.assertGreater(falcon.graph.get("Steering_Wheel")[0][0, 3], 0.0, "volante a la izquierda (+X)")
            self.assertGreater(falcon.graph.get("Front_grille_dark")[0][2, 3], 0.0, "parrilla al frente (+Z)")


if __name__ == "__main__":
    unittest.main()
