import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "validate_vehicle_library.py"
SPEC = importlib.util.spec_from_file_location("validate_vehicle_library", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class VehicleLibraryTests(unittest.TestCase):
    CATALOG = {"CAR-001": {"production_status": "research", "evidence_status": "pending"}}

    def check(self, body: str) -> list[str]:
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "README.md").write_text(body, encoding="utf-8")
            return MODULE.validate(self.CATALOG, Path(folder), ())

    def test_repository_library_is_synchronised(self):
        self.assertEqual(MODULE.validate(MODULE.load_catalog()), [])

    def test_matching_index_is_accepted(self):
        self.assertEqual(self.check("**Registros actuales:** 1.\n\n| CAR-001 | X | `research` | `pending` |\n"), [])

    def test_missing_record_and_wrong_count_are_rejected(self):
        errors = self.check("**Registros actuales:** 1.\n")
        self.assertTrue(any("falta en los índices" in e for e in errors))
        self.assertTrue(any("declara 1 registros" in e for e in errors))

    def test_state_mismatch_and_broken_link_are_rejected(self):
        errors = self.check("**Registros actuales:** 1.\n\n| CAR-001 | X | `backlog` | `pending` |\n\n[x](no-existe.md)\n")
        self.assertTrue(any("estado 'backlog'" in e for e in errors))
        self.assertTrue(any("enlace roto" in e for e in errors))

    def test_dossier_without_rights_and_bad_manifest_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            dossier = Path(folder) / "CAR-001_Ejemplo"
            dossier.mkdir()
            (dossier / "README.md").write_text("# Ficha\n", encoding="utf-8")
            (dossier / "manifest.csv").write_text("reference_id,rights_status\nA,\n\n", encoding="utf-8")
            errors = MODULE.validate(self.CATALOG, Path(folder), ())
        self.assertTrue(any("no informa derechos" in e for e in errors))
        self.assertTrue(any("sin rights_status" in e for e in errors))
        self.assertTrue(any("0 columnas" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
