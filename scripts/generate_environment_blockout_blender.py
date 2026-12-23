"""Generate the first GTBA modular environment blockout kit in Blender.

All dimensions are ART-DIRECTION PLACEHOLDERS in metres, not measured 1978 data.
Run:
  blender --background --python scripts/generate_environment_blockout_blender.py -- --output-dir Build/3D/Environment

Outputs a master .blend, one GLB per catalog asset, and a CSV manifest.
Requires Blender 3.6+ with the glTF 2.0 exporter enabled.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ASSETS = [
    ("ENV-001", "SM_Street_Straight_A", "street", (20.0, 8.0, 0.18)),
    ("ENV-002", "SM_Sidewalk_Straight_A", "sidewalk", (20.0, 2.0, 0.16)),
    ("ENV-003", "SM_Corner_90_A", "intersection", (12.0, 12.0, 0.18)),
    ("ENV-004", "SM_Crosswalk_A", "crosswalk", (4.0, 3.6, 0.06)),
    ("ENV-005", "SM_Building_Blockout_Corner_A", "building", (8.0, 8.0, 12.0)),
    ("ENV-006", "SM_Building_Background_A", "building", (12.0, 10.0, 20.0)),
    ("ENV-007", "SM_Tree_Street_A", "vegetation", (3.0, 3.0, 5.0)),
    ("ENV-008", "SM_Street_Lamp_A", "lighting", (0.25, 0.25, 4.8)),
    ("ENV-009", "SM_Traffic_Signal_A", "signage", (0.45, 0.45, 3.8)),
    ("ENV-010", "SM_Bus_Stop_Shelter_A", "street_furniture", (4.0, 1.6, 2.5)),
]


def arguments() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="Build/3D/Environment")
    return parser.parse_args(argv)


def material(name: str, color: tuple[float, float, float], roughness: float = 0.85):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    principled = mat.node_tree.nodes.get("Principled BSDF")
    if principled:
        principled.inputs["Base Color"].default_value = (*color, 1.0)
        principled.inputs["Roughness"].default_value = roughness
    return mat


def cube(name: str, location, dimensions, mat):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dimensions
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    return obj


def cylinder(name: str, location, radius: float, depth: float, mat, vertices: int = 12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    return obj


def sphere(name: str, location, scale, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=1.0, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    return obj


def begin_asset(asset_id: str, asset_name: str):
    collection = bpy.data.collections.new(f"{asset_id}_{asset_name}")
    bpy.context.scene.collection.children.link(collection)
    before = set(bpy.context.scene.objects)
    return collection, before


def finish_asset(collection, before, asset_id: str, asset_name: str, dimensions):
    created = [obj for obj in bpy.context.scene.objects if obj not in before]
    for obj in created:
        for old in list(obj.users_collection):
            old.objects.unlink(obj)
        collection.objects.link(obj)
        obj["gtba_asset_id"] = asset_id
        obj["gtba_evidence_status"] = "ARTISTICO"
        obj["gtba_dimensions_status"] = "ARTISTIC_PENDING"
        obj["gtba_historical_claim"] = "NONE - generic blockout placeholder"
    # Place origin at the asset's local ground-plane centre. Geometry is authored
    # around the origin; no historical location or road width is implied.
    bpy.ops.object.select_all(action="DESELECT")
    for obj in created:
        obj.select_set(True)
    if created:
        bpy.context.view_layer.objects.active = created[0]
    return created


def build_asset(asset_id, name, family, dims, mats):
    road, concrete, building, foliage, metal, paint, glass = mats
    collection, before = begin_asset(asset_id, name)

    if asset_id == "ENV-001":
        cube("Road_Surface", (0, 0, 0), dims, road)
    elif asset_id == "ENV-002":
        cube("Sidewalk_Slab", (0, 0, 0), dims, concrete)
    elif asset_id == "ENV-003":
        # Cross-shaped intersection proxy. No lane markings or historic geometry.
        cube("Intersection_East_West", (0, 0, 0), (12, 6, 0.18), road)
        cube("Intersection_North_South", (0, 0, 0), (6, 12, 0.18), road)
    elif asset_id == "ENV-004":
        # Seven neutral white stripes; placement is a gameplay placeholder only.
        for index in range(7):
            y = -1.5 + index * 0.5
            cube(f"Crosswalk_Stripe_{index + 1:02d}", (0, y, 0), (4.0, 0.24, 0.06), paint)
    elif asset_id == "ENV-005":
        cube("Building_Massing_Corner", (0, 0, 6), dims, building)
    elif asset_id == "ENV-006":
        cube("Building_Massing_Background", (0, 0, 10), dims, building)
    elif asset_id == "ENV-007":
        cylinder("Tree_Trunk", (0, 0, 1.25), 0.18, 2.5, metal, 10)
        sphere("Tree_Crown_Lower", (0, 0, 3.0), (1.5, 1.35, 1.2), foliage)
        sphere("Tree_Crown_Upper", (0.15, 0, 3.9), (1.05, 1.0, 1.0), foliage)
    elif asset_id == "ENV-008":
        cylinder("Lamp_Pole", (0, 0, 2.25), 0.07, 4.5, metal)
        cube("Lamp_Arm", (0.42, 0, 4.35), (0.9, 0.08, 0.08), metal)
        cube("Lamp_Head", (0.82, 0, 4.28), (0.38, 0.22, 0.12), paint)
    elif asset_id == "ENV-009":
        cylinder("Signal_Pole", (0, 0, 1.8), 0.06, 3.6, metal)
        cube("Signal_Housing", (0.18, 0, 3.25), (0.34, 0.3, 0.9), metal)
        # Lenses remain dark; signal phase and period are not historically inferred.
        for index in range(3):
            sphere(f"Signal_Lens_{index + 1}", (0.36, 0, 3.53 - index * 0.28), (0.07, 0.035, 0.07), glass)
    elif asset_id == "ENV-010":
        # Generic shelter placeholder, not a verified 1978 Buenos Aires design.
        for x in (-1.8, 1.8):
            for y in (-0.65, 0.65):
                cube(f"Shelter_Post_{x}_{y}", (x, y, 1.2), (0.08, 0.08, 2.4), metal)
        cube("Shelter_Roof", (0, 0, 2.42), (4.0, 1.6, 0.16), metal)
        cube("Shelter_Back_Panel", (0, 0.65, 1.2), (3.6, 0.06, 2.0), glass)

    created = finish_asset(collection, before, asset_id, name, dims)
    return collection, created


def export_collection(collection, objects, filepath: Path):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)
    if objects:
        bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.export_scene.gltf(
        filepath=str(filepath),
        export_format="GLB",
        use_selection=True,
    )


def main():
    args = arguments()
    output = Path(args.output_dir).resolve()
    glb_dir = output / "GLB"
    glb_dir.mkdir(parents=True, exist_ok=True)

    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for collection in list(bpy.data.collections):
        if collection.users == 0:
            bpy.data.collections.remove(collection)

    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else "BLENDER_EEVEE"

    mats = (
        material("M_Blockout_Road", (0.16, 0.17, 0.18)),
        material("M_Blockout_Concrete", (0.48, 0.48, 0.45)),
        material("M_Blockout_Building", (0.58, 0.55, 0.49)),
        material("M_Blockout_Foliage", (0.22, 0.34, 0.20)),
        material("M_Blockout_Metal", (0.28, 0.30, 0.31)),
        material("M_Blockout_Marking", (0.82, 0.81, 0.72)),
        material("M_Blockout_Glass", (0.22, 0.31, 0.34)),
    )

    manifest_path = output / "environment_blockout_manifest.csv"
    with manifest_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["asset_id", "asset_name", "family", "dimensions_m_placeholder", "evidence_status", "production_status", "notes"])
        for asset_id, name, family, dims in ASSETS:
            collection, objects = build_asset(asset_id, name, family, dims, mats)
            export_collection(collection, objects, glb_dir / f"{asset_id}_{name}.glb")
            writer.writerow([
                asset_id, name, family, "x".join(f"{value:.2f}" for value in dims),
                "ARTISTICO", "BLOCKOUT_GENERATED",
                "Provisional gameplay dimensions; not measured 1978 geometry.",
            ])

    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "GTBA_Environment_Blockout.blend"))
    print(f"GTBA blockout generated: {len(ASSETS)} assets; output={output}")


if __name__ == "__main__":
    main()
