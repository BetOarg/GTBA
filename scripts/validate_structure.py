from pathlib import Path
import csv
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
    "Data/Reference/stadium-state-timeline.csv",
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

evidence_path = ROOT / "Data/Templates/historical-evidence-register.csv"
if not evidence_path.is_file():
    print("ROJO: falta Data/Templates/historical-evidence-register.csv.")
    sys.exit(1)

with evidence_path.open(encoding="utf-8", newline="") as evidence_file:
    reader = csv.DictReader(evidence_file)
    required_columns = {
        "entity_id", "entity_type", "sector_id", "source_id", "source_url",
        "geometry_status", "evidence_level", "confidence", "notes",
    }
    missing_columns = required_columns - set(reader.fieldnames or [])
    if missing_columns:
        print(f"ROJO: faltan columnas en el registro histórico: {sorted(missing_columns)}")
        sys.exit(1)

    for line_number, row in enumerate(reader, start=2):
        if None in row:
            print(f"ROJO: columnas adicionales o CSV mal formado en línea {line_number}.")
            sys.exit(1)
        missing_values = [key for key in required_columns if not (row.get(key) or "").strip()]
        if missing_values:
            print(f"ROJO: campos obligatorios vacíos en línea {line_number}: {sorted(missing_values)}")
            sys.exit(1)
        try:
            confidence = float(row["confidence"])
        except (TypeError, ValueError):
            print(f"ROJO: confidence no numérico en línea {line_number}.")
            sys.exit(1)
        if not 0.0 <= confidence <= 1.0:
            print(f"ROJO: confidence fuera de rango [0, 1] en línea {line_number}.")
            sys.exit(1)

timeline_path = ROOT / "Data/Reference/stadium-state-timeline.csv"
with timeline_path.open(encoding="utf-8", newline="") as timeline_file:
    timeline = csv.DictReader(timeline_file)
    timeline_required = {
        "stadium_id", "year_or_interval", "component_or_state",
        "evidence_status", "source_id", "source_url",
        "modeling_decision", "open_questions",
    }
    missing_timeline_columns = timeline_required - set(timeline.fieldnames or [])
    if missing_timeline_columns:
        print(f"ROJO: faltan columnas en la cronología de estadios: {sorted(missing_timeline_columns)}")
        sys.exit(1)
    for line_number, row in enumerate(timeline, start=2):
        if None in row or any(not (row.get(key) or "").strip() for key in timeline_required):
            print(f"ROJO: fila incompleta o mal formada en cronología de estadios, línea {line_number}.")
            sys.exit(1)

readme = (ROOT / "README.md").read_text(encoding="utf-8")
if "no existe un proyecto Unreal .uproject" not in readme:
    print("ROJO: README debe distinguir la fundación documental de un proyecto Unreal compilable.")
    sys.exit(1)

print(f"VERDE: estructura documental válida ({len(REQUIRED_FILES)} archivos comprobados) registro histórico CSV consistente y cronología de estadios válida.")
