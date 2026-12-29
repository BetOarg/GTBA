# Blender Python script — CAR-006 Chevy Serie 2 Opus 78
# Creates a non-destructive measurement scaffold only.
# It does NOT create bodywork, wheels, glass, interior, or a finished blockout.
# Run from Blender's Scripting workspace. Save the .blend manually after inspection.

import bpy

ROOT_NAME = "VEH_CAR006_Chevy_Serie2_Opus78_REFERENCE"
COLLECTION_NAME = "CAR006_REFERENCE_DATUMS"

# Provisional Serie 2 family dimensions in metres.
# Source: Test del Ayer road test, Corsa 398 (Dec 1973), not a 1978 Opus-specific drawing.
# These values establish a measurement datum only; do not infer body panel positions.
WHEELBASE_M = 2.819
FRONT_TRACK_M = 1.5116
REAR_TRACK_M = 1.509
OVERALL_LENGTH_M = 4.860
OVERALL_WIDTH_M = 1.843
OVERALL_HEIGHT_M = 1.398
GROUND_CLEARANCE_M = 0.172

scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.length_unit = "METERS"
scene.unit_settings.scale_length = 1.0

collection = bpy.data.collections.get(COLLECTION_NAME)
if collection is None:
    collection = bpy.data.collections.new(COLLECTION_NAME)
    scene.collection.children.link(collection)

def get_or_create_empty(name, display_type="PLAIN_AXES", size=0.08):
    obj = bpy.data.objects.get(name)
    if obj is None:
        obj = bpy.data.objects.new(name, None)
        collection.objects.link(obj)
    elif collection not in obj.users_collection:
        collection.objects.link(obj)
    obj.empty_display_type = display_type
    obj.empty_display_size = size
    obj.show_in_front = True
    obj["generated_by"] = "setup_chevy_opus78_reference_scene.py"
    return obj

root = get_or_create_empty(ROOT_NAME, "CUBE", 0.12)
root.location = (0.0, 0.0, 0.0)
root["vehicle_id"] = "CAR-006"
root["vehicle"] = "Chevrolet Chevy Coupe Serie 2 — Opus 78"
root["source_status"] = "provisional family dimensions from 1973 Serie 2 road test; not Opus 78-specific; factory drawing not verified"
root["dimension_reference_variant"] = "Chevy 250 Coupe Serie 2 road test, 1973"
root["dimension_reference_url"] = "https://www.testdelayer.com.ar/chevyserie2.htm"
root["dimension_precision_warning"] = "Published precision does not establish Opus 78-specific dimensions"
root["overall_length_m"] = OVERALL_LENGTH_M
root["overall_width_m"] = OVERALL_WIDTH_M
root["overall_height_unloaded_m"] = OVERALL_HEIGHT_M
root["wheelbase_m"] = WHEELBASE_M
root["front_track_m"] = FRONT_TRACK_M
root["rear_track_m"] = REAR_TRACK_M
root["ground_clearance_m"] = GROUND_CLEARANCE_M
root["coordinate_system"] = "+Y up; front +Z; width X (project GLB contract)"
root["datum"] = "rear axle station at X=0; Z position intentionally unresolved"
root["warning"] = "No body envelope placement, wheel radius, overhang, or hub height is inferred."

# Plan-view station markers. Their Y coordinate is deliberately zero as a
# drafting plane, NOT a claim about the real hub height above the ground.
stations = [
    ("REAR", 0.0, REAR_TRACK_M),
    ("FRONT", WHEELBASE_M, FRONT_TRACK_M),
]
for label, x, track in stations:
    half_track = track / 2.0
    for side, y in (("LEFT", half_track), ("RIGHT", -half_track)):
        marker = get_or_create_empty(
            "CAR006_%s_%s_TRACK_MARKER_PLAN_ONLY" % (label, side),
            "SPHERE",
            0.055,
        )
        marker.location = (y, 0.0, x)
        marker["station"] = label
        marker["side"] = side
        marker["track_m"] = track
        marker["meaning"] = "plan-view track coordinate only; hub Z and tyre radius unknown"

def get_or_create_curve(name, points):
    obj = bpy.data.objects.get(name)
    if obj is not None and obj.type == "CURVE":
        data = obj.data
    else:
        data = bpy.data.curves.new(name + "_DATA", "CURVE")
        data.dimensions = "3D"
        data.resolution_u = 1
        obj = bpy.data.objects.new(name, data)
        collection.objects.link(obj)
    if collection not in obj.users_collection:
        collection.objects.link(obj)
    while len(data.splines):
        data.splines.remove(data.splines[0])
    spline = data.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, co in zip(spline.points, points):
        point.co = (co[0], co[1], co[2], 1.0)
    obj["generated_by"] = "setup_chevy_opus78_reference_scene.py"
    return obj

get_or_create_curve(
    "CAR006_CENTRELINE_PLAN_ONLY",
    [(-0.25, 0.0, 0.0), (WHEELBASE_M + 0.25, 0.0, 0.0)],
)
get_or_create_curve(
    "CAR006_REAR_AXLE_STATION_PLAN_ONLY",
    [(-REAR_TRACK_M / 2.0, 0.0, 0.0), (REAR_TRACK_M / 2.0, 0.0, 0.0)],
)
get_or_create_curve(
    "CAR006_FRONT_AXLE_STATION_PLAN_ONLY",
    [(-FRONT_TRACK_M / 2.0, 0.0, WHEELBASE_M), (FRONT_TRACK_M / 2.0, 0.0, WHEELBASE_M)],
)

scene["CAR006_reference_setup"] = "measurement scaffold only; no 3D vehicle geometry"
scene["CAR006_plan_view_only"] = True
scene["CAR006_dimension_scope"] = "1973 Serie 2 family reference; provisional for 1978 Opus"
scene["CAR006_body_geometry_approved"] = False

print("CAR-006 reference scaffold created/updated.")
print("Wheelbase and track markers are plan-view coordinates only.")
print("Do not interpret marker Z=0 as actual hub height.")
print("No bodywork or tyre geometry has been generated.")
