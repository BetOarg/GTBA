#!/usr/bin/env python3
"""Exporta capas GIS a coordenadas locales para Unreal; exige origen explícito medido.

Las coordenadas de salida son metros relativos al origen. Unreal normalmente usa
centímetros: multiplicar X/Y por 100 al importar. Convención: X=Este, Y=Norte, Z=arriba.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

import geopandas as gpd
from shapely.affinity import translate
from shapely.geometry import Point, mapping

EXPECTED_CRS = "EPSG:32721"
LAYERS = {
    "roads": "calles_palermo_actual",
    "blocks": "manzanas_palermo_actual",
    "green_spaces": "espacios_verdes_palermo_actual",
}


def python_value(value):
    if value is None:
        return None
    if hasattr(value, "item"):
        try:
            value = value.item()
        except (ValueError, TypeError):
            pass
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gpkg", type=Path, default=Path("GIS/WorkingData/Palermo/gtba_palermo_reference.gpkg"))
    parser.add_argument("--origin-easting", type=float, required=True,
                        help="coordenada Este UTM del punto de origen, medida en QGIS")
    parser.add_argument("--origin-northing", type=float, required=True,
                        help="coordenada Norte UTM del punto de origen, medida en QGIS")
    parser.add_argument("--output", type=Path, default=Path("GIS/WorkingData/Palermo/unreal_local_geometry.json"))
    args = parser.parse_args()

    if not math.isfinite(args.origin_easting) or not math.isfinite(args.origin_northing):
        raise ValueError("Las coordenadas del origen deben ser números finitos.")
    if not args.gpkg.is_file():
        raise FileNotFoundError(args.gpkg)

    aoi = gpd.read_file(args.gpkg, layer="aoi_palermo_actual")
    if aoi.crs is None or aoi.crs.to_string() != EXPECTED_CRS:
        raise ValueError(f"AOI debe estar en {EXPECTED_CRS}; CRS recibido: {aoi.crs}")
    origin = Point(args.origin_easting, args.origin_northing)
    if not aoi.geometry.union_all().covers(origin):
        raise ValueError("El origen indicado no cae dentro del AOI de Palermo.")

    result = {
        "schema": "gtba-unreal-local-geometry-v1",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_geopackage": str(args.gpkg),
        "source_crs": EXPECTED_CRS,
        "origin": {
            "easting_m": args.origin_easting,
            "northing_m": args.origin_northing,
            "selection": "explicit_user_measured_qgis_coordinate",
        },
        "coordinate_convention": {
            "x": "east_meters_relative_to_origin",
            "y": "north_meters_relative_to_origin",
            "z": "0_until_elevation_data_exists",
            "unreal_axis_mapping": "X=East, Y=North, Z=Up",
            "unreal_scale": "1 meter = 100 centimeters",
        },
        "layers": {},
        "warnings": [
            "La base deriva de cartografía contemporánea, no de una reconstrucción histórica 1978.",
            "Las coordenadas Z son cero; no representan relieve ni cotas.",
            "No se incluyen mallas 3D, anchos de calzada ni perfiles de elevación.",
        ],
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    for role, layer_name in LAYERS.items():
        frame = gpd.read_file(args.gpkg, layer=layer_name)
        if frame.empty:
            result["layers"][role] = {"feature_count": 0, "features": []}
            continue
        if frame.crs is None or frame.crs.to_string() != EXPECTED_CRS:
            raise ValueError(f"La capa {layer_name} no está en {EXPECTED_CRS}")
        features = []
        for index, row in frame.iterrows():
            geom = row.geometry
            if geom is None or geom.is_empty:
                continue
            local_geom = translate(geom, xoff=-args.origin_easting, yoff=-args.origin_northing)
            props = {
                str(key): python_value(value)
                for key, value in row.drop(labels=[frame.geometry.name]).to_dict().items()
            }
            features.append({
                "id": int(index) if isinstance(index, int) else str(index),
                "properties": props,
                "geometry": mapping(local_geom),
            })
        result["layers"][role] = {"feature_count": len(features), "features": features}

    args.output.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
    print(f"Export local generado: {args.output}")
    print("Coordenadas en metros relativos; convertir a centímetros al importar en Unreal.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ROJO: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(1)
