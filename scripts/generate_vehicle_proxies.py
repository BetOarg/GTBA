#!/usr/bin/env python3
"""Generate generic GTBA vehicle scale proxies as GLB.

Requires Python 3.10+ and trimesh.
All dimensions are artistic gameplay placeholders, not historical or factory data.
"""
from pathlib import Path
import trimesh

OUT = Path(__file__).resolve().parent.parent / "Build" / "3D" / "Vehicles"
OUT.mkdir(parents=True, exist_ok=True)

BODY = [0.62, 0.64, 0.66, 255]
GLASS = [0.20, 0.29, 0.34, 255]
RUBBER = [0.045, 0.045, 0.045, 255]
METAL = [0.38, 0.39, 0.40, 255]
LAMP = [0.88, 0.84, 0.68, 255]

def box(extents, center, color):
    mesh = trimesh.creation.box(extents=extents)
    mesh.apply_translation(center)
    mesh.visual.face_colors = color
    return mesh

def wheel(radius, width, center):
    mesh = trimesh.creation.cylinder(radius=radius, height=width, sections=12)
    mesh.apply_transform(trimesh.transformations.rotation_matrix(1.57079632679, [1, 0, 0]))
    mesh.apply_translation(center)
    mesh.visual.face_colors = RUBBER
    return mesh

def export_sedan():
    # Generic sedan silhouette. This is NOT a Ford Falcon body.
    parts = [
        box([4.70, 1.82, 0.48], [0, 0, 0.55], BODY),
        box([2.30, 1.52, 0.72], [-0.05, 0, 1.10], BODY),
        box([1.95, 1.42, 0.48], [-0.08, 0, 1.22], GLASS),
        box([0.12, 1.84, 0.18], [2.34, 0, 0.57], METAL),
        box([0.12, 1.84, 0.18], [-2.34, 0, 0.57], METAL),
    ]
    for x in (-1.48, 1.48):
        for y in (-0.94, 0.94):
            parts.append(wheel(0.32, 0.18, [x, y, 0.34]))
    for y in (-0.58, 0.58):
        parts.append(box([0.10, 0.12, 0.16], [2.38, y, 0.73], LAMP))
    scene = trimesh.Scene()
    for i, part in enumerate(parts):
        scene.add_geometry(part, node_name=f"SedanProxyPart_{i:02d}")
    scene.metadata.update({
        "asset_id": "VEH-PROXY-001",
        "type": "generic_sedan_proxy",
        "evidence_status": "ARTISTICO",
        "dimensions_m_placeholder": [4.70, 1.82, 1.48],
        "historical_claim": "NONE",
    })
    scene.export(OUT / "VEH-PROXY-001_Generic_Sedan.glb")

def export_bus():
    # Generic city-bus volume. This is NOT a Mercedes-Benz LO 1114 body.
    parts = [
        box([10.50, 2.48, 2.05], [0, 0, 1.55], BODY),
        box([7.70, 2.50, 0.86], [-0.15, 0, 2.33], GLASS),
        box([10.50, 2.50, 0.30], [0, 0, 0.53], METAL),
        box([0.08, 2.10, 0.82], [5.29, 0, 2.38], GLASS),
        box([0.08, 2.10, 0.72], [-5.29, 0, 2.34], GLASS),
    ]
    for x in (-3.55, 3.55):
        for y in (-1.29, 1.29):
            parts.append(wheel(0.48, 0.24, [x, y, 0.50]))
    for y in (-0.78, 0.78):
        parts.append(box([0.08, 0.12, 0.18], [5.31, y, 1.25], LAMP))
    scene = trimesh.Scene()
    for i, part in enumerate(parts):
        scene.add_geometry(part, node_name=f"BusProxyPart_{i:02d}")
    scene.metadata.update({
        "asset_id": "VEH-PROXY-002",
        "type": "generic_city_bus_proxy",
        "evidence_status": "ARTISTICO",
        "dimensions_m_placeholder": [10.50, 2.48, 3.10],
        "historical_claim": "NONE",
    })
    scene.export(OUT / "VEH-PROXY-002_Generic_City_Bus.glb")

if __name__ == "__main__":
    export_sedan()
    export_bus()
    print(f"Generated 2 generic vehicle proxies in {OUT}")
