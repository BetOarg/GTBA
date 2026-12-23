from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Assets" / "Environment" / "catalog.csv"
REQUIRED_COLUMNS = {
    "asset_id", "family", "asset_name", "role", "priority",
    "dimensions_status", "pivot_rule", "collision_rule", "lod_plan",
    "material_strategy", "source_license", "evidence_status",
    "production_status", "notes",
}
EVIDENCE_STATUSES = {"VERIFICADO", "APROXIMADO", "ARTISTICO", "PENDIENTE"}
PRIORITIES = {"P0", "P1", "P2", "P3"}


def validate_catalog(path: Path = CATALOG) -> list[str]:
    errors: list[str] = []
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            columns = set(reader.fieldnames or [])
            missing = REQUIRED_COLUMNS - columns
            if missing:
                return [f"Missing columns: {', '.join(sorted(missing))}"]
            rows = list(reader)
    except (OSError, csv.Error) as exc:
        return [f"Cannot read environment catalog: {exc}"]

    seen: set[str] = set()
    for line_number, row in enumerate(rows, start=2):
        asset_id = (row.get("asset_id") or "").strip()
        if not asset_id:
            errors.append(f"Line {line_number}: asset_id is empty")
        elif asset_id in seen:
            errors.append(f"Line {line_number}: duplicate asset_id {asset_id!r}")
        seen.add(asset_id)

        for column in REQUIRED_COLUMNS - {"notes"}:
            if not (row.get(column) or "").strip():
                errors.append(f"Line {line_number}: {column} is empty")

        priority = (row.get("priority") or "").strip()
        if priority and priority not in PRIORITIES:
            errors.append(f"Line {line_number}: invalid priority {priority!r}")

        evidence = (row.get("evidence_status") or "").strip()
        if evidence and evidence not in EVIDENCE_STATUSES:
            errors.append(f"Line {line_number}: invalid evidence_status {evidence!r}")

        dimensions = (row.get("dimensions_status") or "").strip()
        if dimensions not in {"ARTISTIC_PENDING", "SOURCE_PENDING", "VERIFIED", "APPROXIMATED"}:
            errors.append(f"Line {line_number}: invalid dimensions_status {dimensions!r}")

    if not rows:
        errors.append("Environment catalog has no asset rows")
    return errors


def main() -> int:
    errors = validate_catalog()
    if errors:
        print("ROJO: environment catalog validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1
    print("VERDE: environment catalog columns, identifiers, priorities and evidence statuses validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
