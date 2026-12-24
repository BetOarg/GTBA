from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "Data" / "Schemas"
EXAMPLE_DIR = ROOT / "Data" / "Examples"
CATALOG = ROOT / "Assets" / "Vehicles" / "catalog.csv"
TOLERANCE = 1e-6


def read_json(path: Path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def validate_schema(schema_path: Path) -> list[str]:
    try:
        schema = read_json(schema_path)
        Draft202012Validator.check_schema(schema)
    except (OSError, json.JSONDecodeError, Exception) as exc:
        return [f"{schema_path.relative_to(ROOT)}: invalid JSON Schema: {exc}"]
    return []


def main() -> int:
    errors: list[str] = []
    schema_paths = {
        "vehicle-profile": SCHEMA_DIR / "vehicle-profile.schema.json",
        "traffic-profile": SCHEMA_DIR / "traffic-profile.schema.json",
    }
    schemas = {}
    for key, path in schema_paths.items():
        if not path.is_file():
            errors.append(f"Missing schema: {path.relative_to(ROOT)}")
            continue
        try:
            schema = read_json(path)
            Draft202012Validator.check_schema(schema)
            schemas[key] = schema
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid schema: {exc}")

    try:
        with CATALOG.open(encoding="utf-8-sig", newline="") as stream:
            catalog_rows = list(csv.DictReader(stream))
        catalog_ids = {row["asset_id"] for row in catalog_rows}
    except (OSError, csv.Error, KeyError) as exc:
        errors.append(f"Cannot read vehicle catalog: {exc}")
        catalog_ids = set()

    example_specs = [
        ("vehicle-profile", "vehicle-profile.schema.json", "vehicle-falcon-player.json"),
        ("traffic-profile", "traffic-profile.schema.json", "traffic-palermo-afternoon.json"),
    ]
    for key, schema_name, example_name in example_specs:
        schema = schemas.get(key)
        path = EXAMPLE_DIR / example_name
        if not path.is_file():
            errors.append(f"Missing example: {path.relative_to(ROOT)}")
            continue
        try:
            instance = read_json(path)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
            continue
        if schema:
            for error in Draft202012Validator(schema).iter_errors(instance):
                location = ".".join(str(part) for part in error.absolute_path) or "<root>"
                errors.append(f"{path.relative_to(ROOT)} [{location}]: {error.message}")

        if key == "vehicle-profile":
            asset_id = instance.get("asset_id")
            if asset_id not in catalog_ids:
                errors.append(f"{path.relative_to(ROOT)}: asset_id {asset_id!r} is absent from catalog")
        else:
            vehicles = instance.get("vehicles", [])
            total = sum(item.get("weight", 0) for item in vehicles)
            if not math.isclose(total, 1.0, rel_tol=0.0, abs_tol=TOLERANCE):
                errors.append(f"{path.relative_to(ROOT)}: vehicle weights sum to {total}, expected 1.0")
            for item in vehicles:
                asset_id = item.get("asset_id")
                if asset_id not in catalog_ids:
                    errors.append(f"{path.relative_to(ROOT)}: asset_id {asset_id!r} is absent from catalog")

    if errors:
        print("ROJO: data profile validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print("VERDE: JSON Schemas, examples, catalog references and traffic weights validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
