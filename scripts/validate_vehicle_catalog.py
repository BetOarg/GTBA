from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Assets" / "Vehicles" / "catalog.csv"
REQUIRED_COLUMNS = {
    "asset_id", "category", "base_model", "variant_or_configuration",
    "1978_presence", "role", "priority", "production_status",
    "evidence_status", "notes",
}
ALLOWED_PRODUCTION_STATES = {
    "backlog", "research", "blocked", "reference_ready", "blockout",
    "modeling", "materials", "rig_physics", "audio", "integration",
    "qa", "validated", "excluded",
}


def load_catalog() -> list[dict[str, str]]:
    with CATALOG.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")
        return list(reader)


def validate(rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    ids = [row["asset_id"].strip() for row in rows]
    duplicates = sorted({asset_id for asset_id in ids if ids.count(asset_id) > 1})
    if duplicates:
        errors.append(f"Duplicate asset IDs: {duplicates}")
    if not rows:
        errors.append("Catalog is empty")

    for index, row in enumerate(rows, start=2):
        for field in REQUIRED_COLUMNS:
            if not row.get(field, "").strip():
                errors.append(f"Row {index}: empty required field {field}")
        state = row.get("production_status", "").strip()
        if state not in ALLOWED_PRODUCTION_STATES:
            errors.append(f"Row {index}: invalid production_status {state!r}")

    required_emergency = {"EMG-001", "EMG-002", "EMG-003"}
    missing_emergency = required_emergency - set(ids)
    if missing_emergency:
        errors.append(f"Missing emergency assets: {sorted(missing_emergency)}")

    ies = next((row for row in rows if row["asset_id"] == "UTL-011"), None)
    if ies and (ies["production_status"] != "excluded" or ies["1978_presence"] != "not_valid_for_1978"):
        errors.append("IES Carga must remain excluded from the 1978 scope")

    if any(row["production_status"] == "validated" for row in rows):
        errors.append("No 3D asset may be marked validated before production evidence exists")

    return errors


def main() -> int:
    try:
        rows = load_catalog()
        errors = validate(rows)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"ROJO: {exc}")
        return 1

    if errors:
        print("ROJO: vehicle catalog validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"VERDE: vehicle catalog valid ({len(rows)} records; unique IDs; emergency fleet retained).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
