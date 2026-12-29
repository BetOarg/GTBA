"""Comprueba que los índices de Assets/Vehicles/Library coincidan con catalog.csv.

El catálogo es la fuente de verdad: este validador solo informa, no modifica archivos.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Assets" / "Vehicles" / "catalog.csv"
LIBRARY = ROOT / "Assets" / "Vehicles" / "Library"
ARCHIVE = ROOT / "archivo-automotor-argentino"

ROW = re.compile(r"^\| ([A-Z]{3}-\d{3}) \|.*\| `([^`]+)` \| `([^`]+)` \|\s*$", re.M)
COUNT = re.compile(r"^\*\*Registros actuales:\*\* (\d+)", re.M)
SUMMARY = re.compile(r"\]\(Library/([^)]+)\) — (\d+) registros")
ASSET_ID = re.compile(r"\b(?:CAR|TAX|BUS|TRK|UTL|EMG|MOT|AGR)-\d{3}\b")
LINK = re.compile(r"\]\(([^)#\s]+)")
RIGHTS = re.compile(r"licencia|derecho|copyright|redistribu", re.I)
DOSSIER = re.compile(r"^([A-Z]{3}-\d{3})_")


def load_catalog(path: Path = CATALOG) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return {row["asset_id"]: row for row in csv.DictReader(stream)}


def validate(
    catalog: dict[str, dict[str, str]], library: Path = LIBRARY, extra: tuple[Path, ...] = (ARCHIVE,)
) -> list[str]:
    errors: list[str] = []
    seen: dict[str, str] = {}

    for path in sorted(library.rglob("README.md")):
        text = path.read_text(encoding="utf-8")
        name = path.relative_to(library).as_posix()
        count = COUNT.search(text)
        if count:
            rows = ROW.findall(text)
            if int(count.group(1)) != len(rows):
                errors.append(f"{name}: declara {count.group(1)} registros y lista {len(rows)}")
            for asset_id, state, evidence in rows:
                if asset_id in seen:
                    errors.append(f"{asset_id}: listado en {seen[asset_id]} y en {name}")
                seen[asset_id] = name
                record = catalog.get(asset_id)
                if record is None:
                    errors.append(f"{name}: {asset_id} no existe en el catálogo")
                    continue
                if state != record["production_status"]:
                    errors.append(f"{name}: {asset_id} estado {state!r}, catálogo {record['production_status']!r}")
                if evidence != record["evidence_status"]:
                    errors.append(f"{name}: {asset_id} evidencia {evidence!r}, catálogo {record['evidence_status']!r}")
        dossier = DOSSIER.match(path.parent.name)
        if dossier and dossier.group(1) not in catalog:
            errors.append(f"{name}: dossier con ID inexistente")
        if dossier and not RIGHTS.search(text):
            errors.append(f"{name}: la ficha no informa derechos o licencia")

    for path in sorted(library.rglob("manifest.csv")):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            header, *rows = list(csv.reader(stream)) or [[]]
        name = path.relative_to(library).as_posix()
        for number, row in enumerate(rows, start=2):
            if len(row) != len(header):
                errors.append(f"{name}: fila {number} con {len(row)} columnas, se esperaban {len(header)}")
            elif not dict(zip(header, row)).get("rights_status", "").strip():
                errors.append(f"{name}: fila {number} sin rights_status")

    for asset_id in catalog:
        if asset_id not in seen:
            errors.append(f"{asset_id}: falta en los índices de Library")

    summary = library.parent / "README.md"
    if summary.exists() and library == LIBRARY:
        for target, count in SUMMARY.findall(summary.read_text(encoding="utf-8")):
            listed = len(ROW.findall((library / target).read_text(encoding="utf-8")))
            if int(count) != listed:
                errors.append(f"Assets/Vehicles/README.md: {target} dice {count} registros y lista {listed}")

    for folder in (library, *extra):
        for path in sorted(folder.rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            for asset_id in sorted(set(ASSET_ID.findall(text)) - set(catalog)):
                errors.append(f"{path.name} ({path.parent.name}): cita {asset_id}, que no existe en el catálogo")
            for link in LINK.findall(text):
                if not link.startswith(("http://", "https://", "mailto:")) and not (path.parent / link).exists():
                    errors.append(f"{path.name} ({path.parent.name}): enlace roto {link}")
    return errors


def main() -> int:
    catalog = load_catalog()
    errors = validate(catalog)
    if errors:
        print(f"ROJO: {len(errors)} diferencias entre catálogo e índices:")
        for error in errors:
            print(f" - {error}")
        return 1
    print(f"VERDE: índices sincronizados con el catálogo ({len(catalog)} registros) y enlaces locales válidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
