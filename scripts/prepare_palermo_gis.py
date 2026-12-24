#!/usr/bin/env python3
"""Valida, recorta y reproyecta las capas BA Data para el barrio Palermo.

Requiere geopandas, shapely y pyproj. No modifica los originales descargados.
El AOI es el límite administrativo actual de Palermo, no una delimitación histórica de 1978.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import geopandas as gpd
from shapely.validation import make_valid

RESOURCE_IDS = {
    "roads": "2941f731-0a2e-4391-b8c9-a2912a80c081",
    "blocks": "78a97854-6930-4d1c-b345-deb43168d88d",
    "green_spaces": "2a9af960-02a3-44bb-b57e-0a8295f6e0e2",
    "neighborhoods": "1c3d185b-fdc9-474b-b41b-9bd960a3806e",
}
TARGET_CRS = "EPSG:32721"  # WGS 84 / UTM zone 21S; metric working CRS for CABA.


def normalize_text(value: object) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip().casefold()


def load_manifest(manifest_path: Path) -> dict:
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if data.get("errors"):
        raise RuntimeError("El manifiesto contiene errores; corregir/reintentar antes del procesamiento.")
    return data


def resource_path(manifest: dict, resource_id: str) -> Path:
    for entry in manifest.get("downloads", []):
        if entry.get("resource_id") == resource_id and entry.get("status") in {"downloaded", "already_exists"}:
            path = Path(entry["path"])
            if path.is_file():
                return path
    raise FileNotFoundError(f"No se encontró en el manifiesto el recurso {resource_id}.")


def read_layer(path: Path) -> tuple[gpd.GeoDataFrame, str]:
    layer = gpd.read_file(path)
    if layer.empty:
        raise ValueError(f"La capa está vacía: {path}")
    crs_note = "declarado_en_archivo"
    if path.suffix.lower() in {".geojson", ".json"}:
        if layer.crs is None:
            layer = layer.set_crs("EPSG:4326", allow_override=True)
            crs_note = "asumido_EPSG:4326_por_formato_GeoJSON_sin_CRS"
        elif layer.crs.to_epsg() == 4326:
            # GDAL/GeoPandas may infer RFC 7946's WGS84 CRS even when the file
            # has no explicit legacy "crs" member. Keep this provenance explicit.
            crs_note = "EPSG:4326_reconocido_por_GDAL_o_RFC7946;_validar_metadatos_fuente"
    elif layer.crs is None:
        raise ValueError(f"CRS ausente en {path}; no se asignará uno por conjetura.")
    if layer.geometry.name not in layer.columns:
        raise ValueError(f"No hay columna geométrica en {path}")
    layer = layer[layer.geometry.notna()].copy()
    if layer.empty:
        raise ValueError(f"No quedan geometrías no nulas en {path}")
    return layer, crs_note


def choose_name_column(frame: gpd.GeoDataFrame) -> str:
    for candidate in ("nombre", "barrio", "name", "NOMBRE"):
        if candidate in frame.columns:
            return candidate
    raise ValueError(f"No se encontró campo de nombre de barrio. Campos: {list(frame.columns)}")


def repair_geometries(frame: gpd.GeoDataFrame) -> tuple[gpd.GeoDataFrame, int]:
    invalid = ~frame.geometry.is_valid
    count = int(invalid.sum())
    if count:
        frame = frame.copy()
        frame.loc[invalid, frame.geometry.name] = frame.loc[invalid].geometry.apply(make_valid)
    return frame, count


def write_layer(frame: gpd.GeoDataFrame, gpkg: Path, layer_name: str, first: bool) -> None:
    if frame.empty:
        return
    frame.to_file(gpkg, layer=layer_name, driver="GPKG", mode="w" if first else "a")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("GIS/WorkingData/BAData/download-manifest.json"))
    parser.add_argument("--output", type=Path, default=Path("GIS/WorkingData/Palermo"))
    parser.add_argument("--aoi-name", default="Palermo")
    args = parser.parse_args()

    manifest = load_manifest(args.manifest)
    args.output.mkdir(parents=True, exist_ok=True)
    gpkg = args.output / "gtba_palermo_reference.gpkg"
    if gpkg.exists():
        gpkg.unlink()  # only derived output; source downloads remain untouched

    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "aoi_name": args.aoi_name,
        "aoi_semantics": "límite administrativo contemporáneo; no representa el perímetro de Palermo en 1978",
        "target_crs": TARGET_CRS,
        "layers": {},
        "warnings": [],
    }

    sources = {}
    for role, resource_id in RESOURCE_IDS.items():
        path = resource_path(manifest, resource_id)
        frame, crs_note = read_layer(path)
        frame, invalid_count = repair_geometries(frame)
        sources[role] = frame
        summary["layers"][role] = {
            "source_path": str(path),
            "source_crs": frame.crs.to_string(),
            "crs_interpretation": crs_note,
            "source_features": int(len(frame)),
            "invalid_geometries_repaired": invalid_count,
            "source_bounds": [float(x) for x in frame.total_bounds],
        }

    neighborhoods = sources["neighborhoods"]
    name_col = choose_name_column(neighborhoods)
    selected = neighborhoods[neighborhoods[name_col].map(normalize_text) == normalize_text(args.aoi_name)].copy()
    if selected.empty:
        values = sorted(set(neighborhoods[name_col].dropna().astype(str)))
        raise ValueError(f"No se encontró {args.aoi_name!r} en {name_col}. Valores disponibles: {values[:80]}")
    selected = selected.to_crs(TARGET_CRS)
    aoi_geom = selected.geometry.union_all()
    if aoi_geom.is_empty:
        raise ValueError("El polígono AOI de Palermo quedó vacío.")

    layers = [
        ("aoi_palermo_actual", selected),
    ]
    for role, output_name in (
        ("roads", "calles_palermo_actual"),
        ("blocks", "manzanas_palermo_actual"),
        ("green_spaces", "espacios_verdes_palermo_actual"),
    ):
        frame = sources[role].to_crs(TARGET_CRS)
        clipped = gpd.clip(frame, aoi_geom, keep_geom_type=True)
        clipped, repaired_after_clip = repair_geometries(clipped)
        summary["layers"][role]["features_after_clip"] = int(len(clipped))
        summary["layers"][role]["invalid_geometries_repaired_after_clip"] = repaired_after_clip
        summary["layers"][role]["clipped_bounds"] = (
            [float(x) for x in clipped.total_bounds] if not clipped.empty else None
        )
        if clipped.empty:
            summary["warnings"].append(f"La capa {role} no produjo entidades dentro del AOI.")
        layers.append((output_name, clipped))

    first = True
    for layer_name, frame in layers:
        if frame.empty:
            continue
        write_layer(frame, gpkg, layer_name, first)
        first = False

    if first:
        raise RuntimeError("No se pudo escribir ninguna capa en el GeoPackage.")
    summary["output_geopackage"] = str(gpkg)
    summary["output_size_bytes"] = gpkg.stat().st_size
    summary["status"] = "processed_not_historically_validated"
    report = args.output / "validation-report.json"
    report.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"GeoPackage: {gpkg}")
    print(f"Informe: {report}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ROJO: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(1)
