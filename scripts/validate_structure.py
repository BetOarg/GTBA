from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md",
    "CONTRIBUTING.md",
    ".gitignore",
    ".gitattributes",
    "requirements-gis.txt",
    "requirements-validation.txt",
    "docs/vision-del-juego.md",
    "docs/mapa-buenos-aires-1978.md",
    "docs/arquitectura.md",
    "docs/investigacion-historica.md",
    "docs/tecnologias.md",
    "docs/roadmap.md",
    "docs/recursos-y-licencias.md",
    "docs/registro-activos-3d.md",
    "docs/plan-produccion-activos.md",
    "docs/investigacion-vehiculos-emergencia.md",
    "docs/unreal/perfiles-configurables-vehiculos-trafico.md",
    "docs/unreal/contrato-red-vial-carriles.md",
    "docs/unreal/levantamiento-red-vial-palermo.md",
    "Data/Templates/palermo-lane-survey.csv",
    "Data/Schemas/vehicle-profile.schema.json",
    "Data/Schemas/traffic-profile.schema.json",
    "Data/Schemas/lane-network.schema.json",
    "Data/Examples/vehicle-falcon-player.json",
    "Data/Examples/traffic-palermo-afternoon.json",
    "Data/Examples/lane-network-synthetic.json",
    "Assets/Vehicles/catalog.csv",
    "scripts/validate_vehicle_catalog.py",
    "scripts/validate_data_profiles.py",
    "scripts/validate_lane_network.py",
    "tests/test_vehicle_catalog.py",
    "tests/test_data_profiles.py",
    "tests/test_lane_network.py",
    "docs/descarga-badata-gis.md",
    "scripts/fetch_badata_resources.py",
    "scripts/prepare_palermo_gis.py",
    "scripts/create_palermo_qgis_project.py",
    "scripts/export_unreal_local.py",
    "tests/test_badata_downloader.py",
    "tests/test_palermo_processing.py",
    "tests/test_unreal_export.py",
    "UnrealProject/README.md",
    "Blender/README.md",
    "GIS/README.md",
]

missing = [path for path in REQUIRED_FILES if not (ROOT / path).is_file()]
if missing:
    print("ROJO: faltan archivos requeridos:")
    for path in missing:
        print(f" - {path}")
    sys.exit(1)

readme = (ROOT / "README.md").read_text(encoding="utf-8")
if "no existe un proyecto Unreal .uproject" not in readme:
    print("ROJO: README debe distinguir la fundación documental de un proyecto Unreal compilable.")
    sys.exit(1)

print(f"VERDE: estructura documental válida ({len(REQUIRED_FILES)} archivos comprobados).")
