#!/usr/bin/env python3
"""Add a simple, original low-poly cabin interior to the Falcon 1978 concept GLB.

Requires Python 3.10+ and trimesh. Run after generate_falcon_1978_standard.py.
This is an interior blockout, not a factory-exact reproduction.
"""
from pathlib import Path
import trimesh

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Build" / "3D" / "Vehicles"
SOURCE = OUT / "CAR-001_Ford_Falcon_1978_Standard_Concept.glb"
TARGET = OUT / "CAR-001_Ford_Falcon_1978_Standard_Interior_Concept.glb"

if not SOURCE.exists():
    raise SystemExit("Generate the exterior concept first: scripts/generate_falcon_1978_standard.py")

scene = trimesh.load(SOURCE, force="scene")
COLORS = {
    "vinyl": [0.16, 0.15, 0.14, 255],
    "seat": [0.24, 0.22, 0.19, 255],
    "dash": [0.10, 0.10, 0.095, 255],
    "metal": [0.52, 0.52, 0.49, 255],
    "glass": [0.13, 0.19, 0.21, 255],
    "rubber": [0.035, 0.035, 0.035, 255],
}

def add_box(name, size, center, material):
    mesh = trimesh.creation.box(extents=size)
    mesh.apply_translation(center)
    mesh.visual.face_colors = COLORS[material]
    scene.add_geometry(mesh, node_name=name)

def add_cylinder(name, radius, depth, center, material, sections=12, axis="z"):
    mesh = trimesh.creation.cylinder(radius=radius, height=depth, sections=sections)
    if axis == "x":
        mesh.apply_transform(trimesh.transformations.rotation_matrix(1.57079632679, [0, 1, 0]))
    elif axis == "y":
        mesh.apply_transform(trimesh.transformations.rotation_matrix(1.57079632679, [1, 0, 0]))
    mesh.apply_translation(center)
    mesh.visual.face_colors = COLORS[material]
    scene.add_geometry(mesh, node_name=name)

def add_torus(name, major, minor, center, material):
    mesh = trimesh.creation.torus(major_radius=major, minor_radius=minor, major_sections=20, minor_sections=6)
    mesh.apply_transform(trimesh.transformations.rotation_matrix(1.57079632679, [0, 1, 0]))
    mesh.apply_translation(center)
    mesh.visual.face_colors = COLORS[material]
    scene.add_geometry(mesh, node_name=name)

# Dashboard and instrument panel; forward is +X.
add_box("Interior_Dashboard_Main", [0.34, 1.48, 0.20], [0.77, 0, 0.98], "dash")
add_box("Interior_Dashboard_Lower", [0.24, 1.34, 0.18], [0.69, 0, 0.82], "vinyl")
add_box("Instrument_Cluster", [0.11, 0.38, 0.15], [0.58, -0.40, 1.06], "metal")
add_box("Glovebox_Front", [0.10, 0.48, 0.11], [0.58, 0.40, 0.91], "vinyl")
add_box("Center_Console", [0.64, 0.20, 0.14], [0.02, 0, 0.68], "vinyl")
add_box("Front_Floor", [1.80, 1.34, 0.08], [-0.02, 0, 0.51], "rubber")

# Front seats: separate cushions and backrests, driver at Y=-.
for side, y in [("Driver", -0.43), ("Passenger", 0.43)]:
    add_box(f"{side}_Seat_Base", [0.64, 0.57, 0.16], [-0.03, y, 0.72], "seat")
    add_box(f"{side}_Seat_Back", [0.18, 0.57, 0.62], [-0.30, y, 1.00], "seat")
    add_box(f"{side}_Seat_Headrest", [0.16, 0.31, 0.16], [-0.31, y, 1.38], "seat")
    for yy in (-0.17, 0.17):
        add_box(f"{side}_Seat_Rail_{yy}", [0.52, 0.045, 0.045], [-0.03, y+yy, 0.59], "metal")

# Rear bench and backrest.
add_box("Rear_Bench_Base", [0.62, 1.34, 0.16], [-1.12, 0, 0.72], "seat")
add_box("Rear_Bench_Back", [0.18, 1.34, 0.48], [-1.36, 0, 0.99], "seat")

# Steering wheel/column and simple gear lever.
add_torus("Steering_Wheel", 0.19, 0.025, [0.57, -0.43, 1.10], "metal")
add_cylinder("Steering_Column", 0.045, 0.34, [0.43, -0.43, 1.04], "vinyl", axis="x")
add_cylinder("Gear_Lever", 0.025, 0.25, [0.04, -0.02, 0.84], "metal")
add_box("Gear_Knob", [0.09, 0.09, 0.08], [0.04, -0.02, 0.98], "vinyl")

# Door cards and basic pedals.
for side, y in [("Left", -0.79), ("Right", 0.79)]:
    add_box(f"{side}_Door_Card_Front", [0.88, 0.08, 0.30], [0.13, y, 0.83], "vinyl")
    add_box(f"{side}_Door_Card_Rear", [0.70, 0.08, 0.30], [-0.83, y, 0.83], "vinyl")
add_box("Brake_Pedal", [0.06, 0.12, 0.035], [0.57, -0.57, 0.65], "metal")
add_box("Accelerator_Pedal", [0.06, 0.07, 0.035], [0.60, -0.39, 0.65], "metal")

scene.metadata.update({
    "asset_id": "CAR-001-FALCON-1978-STANDARD-INTERIOR-CONCEPT",
    "vehicle": "Argentine Ford Falcon Standard 1978",
    "interior_status": "ARTISTIC_BLOCKOUT",
    "historical_claim": "No factory interior trim or dimensions claimed; layout is a gameplay blockout.",
})
scene.export(TARGET)
print(f"Exported interior concept: {TARGET}")
