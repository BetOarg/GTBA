#!/usr/bin/env python3
"""Low-poly, evidence-informed blockout of the Argentine 1978 Dodge 1500 M 1.8 Rural.

Original procedural geometry. Not a scan, licensed replica, or final production model.
Requires Python 3.10+ and trimesh.
Axes: forward +X, left/right +/-Y, up +Z. Units: metres.
Published Rural envelope used as target: 4.267 x 1.588 x 1.365 m; wheelbase 2.489 m.
"""
from pathlib import Path
import trimesh

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Assets" / "Vehicles" / "CAR-013_Dodge_1500_M18_Rural_1978_Blockout.glb"
OUT.parent.mkdir(parents=True, exist_ok=True)
COL = {
    "paint": [0.62, 0.19, 0.12, 255], "glass": [0.12, 0.20, 0.24, 210],
    "rubber": [0.025, 0.025, 0.025, 255], "chrome": [0.70, 0.71, 0.68, 255],
    "black": [0.035, 0.035, 0.035, 255], "lamp": [0.91, 0.78, 0.46, 255],
    "tail": [0.58, 0.045, 0.035, 255], "hub": [0.55, 0.56, 0.53, 255],
}
parts = []

def box(name, ext, pos, color="paint"):
    m = trimesh.creation.box(extents=ext)
    m.apply_translation(pos)
    m.visual.face_colors = COL[color]
    parts.append((name, m))

def cylinder(name, radius, depth, pos, color, sections=20):
    m = trimesh.creation.cylinder(radius=radius, height=depth, sections=sections)
    m.apply_transform(trimesh.transformations.rotation_matrix(1.57079632679, [1, 0, 0]))
    m.apply_translation(pos)
    m.visual.face_colors = COL[color]
    parts.append((name, m))

def panel(name, vertices, color="glass"):
    m = trimesh.Trimesh(vertices=vertices, faces=[[0, 1, 2], [0, 2, 3]], process=True)
    m.visual.face_colors = COL[color]
    parts.append((name, m))

# Main envelope: front and rear extremities remain within +/-2.1335 m.
box("Lower_body_sill", [3.86, 1.55, 0.18], [0.00, 0, 0.48])
box("Passenger_body", [3.70, 1.55, 0.48], [-0.02, 0, 0.76])
box("Front_fenders_blockout", [0.90, 1.60, 0.18], [1.40, 0, 0.72])
box("Hood", [1.12, 1.53, 0.10], [1.55, 0, 1.04])
box("Front_cowl", [0.30, 1.48, 0.16], [0.72, 0, 1.08])

# Wagon-specific extended roof and rear cargo volume; deliberately simplified surfaces.
box("Extended_wagon_roof", [2.18, 1.34, 0.12], [-0.40, 0, 1.29])
box("Rear_quarter_upper", [1.20, 1.49, 0.24], [-1.24, 0, 1.04])
box("Tailgate_lower", [0.12, 1.50, 0.62], [-2.00, 0, 0.84])
box("Rear_bumper", [0.14, 1.70, 0.12], [-2.065, 0, 0.49], "chrome")
box("Front_bumper", [0.14, 1.70, 0.12], [2.065, 0, 0.50], "chrome")

# Window apertures: front door, rear door and long rear-quarter glazing on both sides.
for side in (-1, 1):
    y = side * 0.785
    for tag, x, z, h in [("A", 0.68, 1.16, 0.34), ("B", -0.18, 1.16, 0.34),
                         ("C", -1.05, 1.16, 0.34), ("D", -1.72, 1.12, 0.28)]:
        box(f"{tag}_pillar_side_{side}", [0.065, 0.065, h], [x, y, z])
    panel(f"Front_door_glass_{side}", [[0.58, side*0.79, 1.28], [0.58, side*0.79, 1.02],
                                      [-0.10, side*0.79, 1.02], [-0.10, side*0.79, 1.28]])
    panel(f"Rear_door_glass_{side}", [[-0.25, side*0.79, 1.28], [-0.25, side*0.79, 1.02],
                                     [-0.96, side*0.79, 1.02], [-0.96, side*0.79, 1.28]])
    panel(f"Rear_quarter_glass_{side}", [[-1.13, side*0.79, 1.27], [-1.13, side*0.79, 1.02],
                                        [-1.68, side*0.79, 1.02], [-1.68, side*0.79, 1.23]])
    box(f"Front_door_handle_{side}", [0.14, 0.035, 0.035], [0.20, side*0.80, 0.88], "chrome")
    box(f"Rear_door_handle_{side}", [0.14, 0.035, 0.035], [-0.70, side*0.80, 0.88], "chrome")
    box(f"Side_mirror_{side}", [0.13, 0.12, 0.10], [0.73, side*0.84, 1.10], "chrome")
    box(f"Rear_lamp_cluster_{side}", [0.12, 0.17, 0.34], [-1.91, side*0.70, 0.86], "tail")
    box(f"Rear_lamp_reverse_{side}", [0.13, 0.12, 0.10], [-1.92, side*0.70, 0.70], "lamp")

panel("Front_windscreen", [[0.78, -0.66, 1.27], [0.78, 0.66, 1.27],
                           [0.48, 0.66, 1.04], [0.48, -0.66, 1.04]])
panel("Rear_windscreen", [[-1.72, -0.64, 1.23], [-1.72, 0.64, 1.23],
                          [-1.92, 0.64, 1.04], [-1.92, -0.64, 1.04]])

# Generalized 1978 M 1.8 family front-end cues; exact geometry remains unverified.
box("Grille_chrome_surround", [0.07, 0.78, 0.27], [2.00, 0, 0.91], "chrome")
box("Grille_dark_insert", [0.04, 0.68, 0.21], [2.045, 0, 0.91], "black")
for i in range(8):
    box(f"Grille_bar_{i}", [0.045, 0.025, 0.20], [2.07, -0.28+i*0.08, 0.91], "chrome")
for side in (-1, 1):
    cylinder(f"Headlamp_round_proxy_{side}", 0.12, 0.05, [2.02, side*0.56, 0.93], "lamp")
    box(f"Front_indicator_{side}", [0.07, 0.17, 0.10], [2.02, side*0.69, 0.75], "lamp")

# Wheelbase from brochure transcription; track and wheel size are placeholders.
for axle, x in [("front", 1.2445), ("rear", -1.2445)]:
    for side in (-1, 1):
        y = side * 0.665
        cylinder(f"{axle}_tyre_{side}", 0.285, 0.15, [x, y, 0.305], "rubber")
        cylinder(f"{axle}_hub_{side}", 0.145, 0.16, [x, y+side*0.008, 0.305], "hub", 16)

scene = trimesh.Scene()
for name, geom in parts:
    scene.add_geometry(geom, node_name=name)
scene.metadata.update({
    "asset_id": "CAR-013-DODGE-1500-M18-RURAL-1978-BLOCKOUT",
    "vehicle": "Dodge 1500 M 1.8 Rural, Argentina, 1978",
    "evidence_status": "DIMENSIONAL_ENVELOPE_SECONDARY_TRANSCRIPTION; BODY_SHAPE_APPROXIMATED",
    "published_envelope_m": [4.267, 1.588, 1.365],
    "wheelbase_m": 2.489,
    "track_m": "PLACEHOLDER_NOT_VERIFIED",
    "geometry_status": "LOW_POLY_BLOCKOUT_NOT_FINAL_REPLICA",
    "source_note": "Chrysler Fevre brochure dimensions transcribed by Archivo de autos; 1978 Corsa test supports variant cues. No source images copied.",
})
scene.export(OUT)
print(f"Exported {len(parts)} separate components to {OUT}")
