# GTBA CAR-006 — Chevy Serie 2 Opus '78 complete low-poly blockout
# Run from repository root:
# blender --background --python scripts/blender/build_car006_chevy_opus78_blockout.py
# Generates editable .blend and review GLB. Not a production-ready historical reconstruction.
# Coordinates (glTF): +Y up, front +Z, vehicle LEFT = +X, right = -X; origin at rear axle on ground plane.
# 1973 Serie 2 dimensions below are provisional family references, NOT Opus '78 factory dimensions.
# Wheel sizes, body stations, glass, cabin and all detail proportions are authoring estimates.
import bpy, math, os
from mathutils import Vector

ID = "CAR-006"
ROOT = "CAR006_Chevy_Serie2_Opus78_BLOCKOUT"
BLEND = os.path.abspath("Blender/CAR-006_Chevy_Serie2_Opus78_Blockout.blend")
GLB = os.path.abspath("Web/public/assets/vehicles/CAR-006_Chevy_Serie2_Opus78_BLOCKOUT.glb")

# Provisional dimensions transcribed from an Argentine 1973 Serie 2 road test.
LENGTH, WIDTH, HEIGHT = 4.860, 1.843, 1.398
WHEELBASE, FRONT_TRACK, REAR_TRACK = 2.819, 1.5116, 1.509
# Explicit modelling estimates, not sourced factory measurements.
WHEEL_R, WHEEL_W = 0.335, 0.205
FRONT_OVERHANG = REAR_OVERHANG = (LENGTH - WHEELBASE) / 2
Z_REAR, Z_FRONT = 0.0, WHEELBASE
Z_REAR_END, Z_FRONT_END = -REAR_OVERHANG, WHEELBASE + FRONT_OVERHANG
# LENGTH is overall, bumpers included, so the body faces sit inside it.
Z_REAR_FACE, Z_FRONT_FACE = Z_REAR_END + .14, Z_FRONT_END - .15

scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.length_unit = "METERS"
scene.unit_settings.scale_length = 1.0

# Remove only an earlier generated CAR006 collection/object set.
for obj in list(bpy.data.objects):
    if obj.name.startswith("CAR006_") or obj.name == ROOT:
        bpy.data.objects.remove(obj, do_unlink=True)
for col in list(bpy.data.collections):
    if col.name.startswith("CAR006_"):
        bpy.data.collections.remove(col)

root = bpy.data.objects.new(ROOT, None)
scene.collection.objects.link(root)
root.empty_display_type = "PLAIN_AXES"
root.empty_display_size = 0.24
root["vehicle_id"] = ID
root["asset_state"] = "BLOCKOUT_NOT_APPROVED"
root["coordinate_contract"] = "+Y up; front +Z; left +X; origin rear axle on ground"
root["dimension_source"] = "Test del Ayer Argentine Serie 2 road test, 1973; provisional family datum only"
root["dimension_warning"] = "Not verified as Opus '78 factory dimensions"
root["documented_opus_equipment"] = "iodine auxiliary lamps; 220 km/h speedometer; Norman cassette stereo; rear speakers; red Chevrolet 250 Plus engine description; optional power steering, air conditioning, automatic transmission and electric antenna"
root["estimated_geometry"] = "wheel radius/width, overhangs, body stations, cabin/glass, lamps, wheels, interior, powertrain and optional accessories"
root["reference_policy"] = "Argentine sources only; no reference photos, logos or protected decals embedded"

collections = {}
for n in ("01_BODY","02_GLASS","03_FASCIA","04_WHEELS","05_INTERIOR","06_STRIPE_GUIDES","07_UNDERBODY","08_POWERTRAIN","09_OPTIONAL_EQUIPMENT"):
    c = bpy.data.collections.new("CAR006_" + n)
    scene.collection.children.link(c)
    collections[n] = c

def mat(name, color, metallic=0.0, rough=0.55):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    if p:
        p.inputs["Base Color"].default_value = (*color, 1)
        p.inputs["Metallic"].default_value = metallic
        p.inputs["Roughness"].default_value = rough
    return m

PAINT=mat("CAR006_Unspecified_Blockout_Paint",(0.42,0.12,0.07),0.2,0.34)
GLASS=mat("CAR006_Tinted_Glass",(0.12,0.22,0.27),0.25,0.25)
RUBBER=mat("CAR006_Rubber",(0.025,0.025,0.028),0,0.85)
CHROME=mat("CAR006_Chrome",(0.55,0.57,0.60),0.75,0.25)
DARK=mat("CAR006_Dark_Grille",(0.025,0.03,0.035),0.05,0.7)
LAMP=mat("CAR006_Lamp",(0.85,0.80,0.64),0.1,0.22)
RED=mat("CAR006_Red_Lamp",(0.55,0.025,0.02),0.05,0.3)
TRIM=mat("CAR006_Interior",(0.13,0.11,0.095),0,0.72)
ENGINE_RED=mat("CAR006_Engine_Red",(0.48,0.035,0.025),0.12,0.5)
STRIPE=mat("CAR006_Opus_Stripe_GUIDE_ONLY",(0.8,0.68,0.25),0,0.6)

def link(obj, group, material=None):
    for c in list(obj.users_collection): c.objects.unlink(obj)
    collections[group].objects.link(obj)
    obj.parent=root
    obj["vehicle_id"]=ID
    obj["asset_state"]="BLOCKOUT_ESTIMATE"
    if material:
        obj.data.materials.clear()
        obj.data.materials.append(material)
    return obj

def soften(obj, amount=0.025):
    b=obj.modifiers.new("Blockout_soft_edges","BEVEL"); b.width=amount; b.segments=2
    obj.modifiers.new("Weighted_normals","WEIGHTED_NORMAL")
    return obj

def box(name, loc, size, group, material, edge=0.02, rotation=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rotation is not None: o.rotation_euler=rotation
    link(o,group,material)
    if edge: soften(o,edge)
    return o

def sphere(name, loc, scale, group, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link(o,group,material)
    for p in o.data.polygons: p.use_smooth=True
    return o

def cyl_x(name, loc, radius, depth, group, material, vertices=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                        location=loc, rotation=(0,math.pi/2,0))
    o=bpy.context.object; o.name=name; link(o,group,material); soften(o,0.006)
    return o

def cyl_z(name, loc, radius, depth, group, material, vertices=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    o=bpy.context.object; o.name=name; link(o,group,material); soften(o,0.006)
    return o

def torus_z(name, loc, major, minor, group, material):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=minor,
        major_segments=36,minor_segments=10,location=loc)
    o=bpy.context.object; o.name=name; link(o,group,material)
    for p in o.data.polygons: p.use_smooth=True
    return o

def cyl_y(name, loc, radius, depth, group, material, vertices=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
        location=loc, rotation=(math.pi/2,0,0))
    o=bpy.context.object; o.name=name; link(o,group,material); soften(o,0.006)
    return o

def torus_x(name, loc, major, minor, group, material):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=minor,
        major_segments=36,minor_segments=10,location=loc,rotation=(0,math.pi/2,0))
    o=bpy.context.object; o.name=name; link(o,group,material)
    for p in o.data.polygons: p.use_smooth=True
    return o

def mesh(name, verts, faces, group, material):
    me=bpy.data.meshes.new(name+"_mesh"); me.from_pydata(verts,[],faces); me.materials.append(material); me.update()
    o=bpy.data.objects.new(name,me); collections[group].objects.link(o); o.parent=root
    o["vehicle_id"]=ID; o["asset_state"]="BLOCKOUT_ESTIMATE"
    return o

def extrude_yz(name, profile, half_width, group, material, x=0):
    n=len(profile)
    verts=[(x-half_width,y,z) for y,z in profile]+[(x+half_width,y,z) for y,z in profile]
    faces=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    for i in range(n):
        j=(i+1)%n; faces.append((i,j,n+j,n+i))
    return mesh(name,verts,faces,group,material)

# Main body loft; hand-authored visual stations, not scan-derived dimensions.
stations=[
 (Z_REAR_FACE,0.73,0.43,0.78,0.82),(-0.72,0.86,0.35,0.91,0.96),
 (0.25,0.91,0.32,0.94,0.99),(1.25,0.91,0.32,0.94,0.99),
 (2.55,0.90,0.33,0.92,0.97),(Z_FRONT_FACE,0.76,0.43,0.80,0.84)]
verts=[]
for z,w,low,belt,shoulder in stations:
    sec=[(-w*.91,low),(w*.91,low),(w,low+.11),(w,belt-.07),
         (w*.94,shoulder),(-w*.94,shoulder),(-w,belt-.07),(-w,low+.11)]
    verts.extend([(x,y,z) for x,y in sec])
faces=[tuple(range(7,-1,-1))]
for r in range(len(stations)-1):
    for i in range(8):
        a=r*8+i; b=r*8+(i+1)%8
        faces.append((a,b,(r+1)*8+(i+1)%8,(r+1)*8+i))
faces.append(tuple((len(stations)-1)*8+i for i in range(8)))
body=mesh("CAR006_Body_Main",verts,faces,"01_BODY",PAINT)
body["note"]="Estimated coupe body envelope for silhouette review; not dimensionally approved."
# Boolean wheel-arch openings keep the four tyres visible under the fenders.
for axle_z in (Z_REAR,Z_FRONT):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=WHEEL_R+0.075, depth=2.2,
        location=(0,WHEEL_R,axle_z), rotation=(0,math.pi/2,0))
    cutter=bpy.context.object
    cutter.name="CAR006_TEMP_WheelArchCutter"
    mod=body.modifiers.new("CAR006_WheelArchCut","BOOLEAN")
    mod.operation="DIFFERENCE"
    mod.solver="EXACT"
    mod.object=cutter
    bpy.context.view_layer.objects.active=body
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter,do_unlink=True)
# Open the cabin: the body loft is a closed solid and would hide the interior.
bpy.ops.mesh.primitive_cube_add(size=1, location=(0,.90,1.15))
cutter=bpy.context.object
cutter.dimensions=(1.36,.90,2.10)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
mod=body.modifiers.new("CAR006_CabinCut","BOOLEAN")
mod.operation="DIFFERENCE"; mod.solver="EXACT"; mod.object=cutter
bpy.context.view_layer.objects.active=body
bpy.ops.object.modifier_apply(modifier=mod.name)
bpy.data.objects.remove(cutter,do_unlink=True)
soften(body,0.018)

# Hood, rear deck, sill and hardtop greenhouse.
# Front is +Z: place the hood between the windscreen/cabin and front fascia.
box("CAR006_Hood",(0,0.91,3.12),(1.60,.13,1.06),"01_BODY",PAINT,.07)
# Rear deck spans from the backlight base toward the rear body end.
box("CAR006_Rear_Deck",(0,.89,-.54),(1.52,.12,.64),"01_BODY",PAINT,.06)
for side,x in (("L",.89),("R",-.89)):
    box("CAR006_Rocker_"+side,(x,.43,1.35),(.08,.22,1.48),"01_BODY",PAINT,.02)
# Greenhouse outline, all (y,z) estimates: it must enclose both seat rows.
# Pillarless hardtop: only windscreen (A) and rear quarter (C) pillars.
BELT, RAIL = .96, 1.31
A_BASE, A_TOP, C_TOP, C_BASE = 2.30, 1.80, .55, -.20
box("CAR006_Roof",(0,HEIGHT-.05,(A_TOP+C_TOP)/2),(1.43,.10,A_TOP-C_TOP+.10),"01_BODY",PAINT,.04)
for side,x in (("L",.69),("R",-.69)):
    pillar=extrude_yz("CAR006_Pillar_A_"+side,[(BELT,A_BASE),(RAIL,A_TOP),(RAIL,A_TOP-.07),(BELT,A_BASE-.07)],.03,"01_BODY",PAINT,x)
    pillar["note"]="Estimated pillar slope; check against Argentine Opus imagery."
    pillar=extrude_yz("CAR006_Pillar_C_"+side,[(BELT,C_BASE),(BELT,.30),(RAIL,C_TOP+.12),(RAIL,C_TOP)],.03,"01_BODY",PAINT,x)
    pillar["note"]="Estimated rear quarter pillar; check against Argentine Opus imagery."

# Windshield and rear window lean inwards towards the roof; side glass and door/window guides.
extrude_yz("CAR006_Windshield",[(BELT,A_BASE-.01),(RAIL,A_TOP-.01),(RAIL,A_TOP-.03),(BELT,A_BASE-.03)],.66,"02_GLASS",GLASS)
extrude_yz("CAR006_Rear_Window",[(BELT,C_BASE+.01),(RAIL,C_TOP+.01),(RAIL,C_TOP+.03),(BELT,C_BASE+.03)],.66,"02_GLASS",GLASS)
for side,x in (("L",.70),("R",-.70)):
    mesh("CAR006_Side_Glass_"+side,[(x,BELT,.30),(x,BELT,A_BASE-.07),(x,RAIL,A_TOP-.07),(x,RAIL,C_TOP+.12)],[(0,1,2,3)],"02_GLASS",GLASS)
    box("CAR006_Window_Divider_"+side,(x,1.13,.98),(.02,.34,.02),"02_GLASS",CHROME,.004)
    for z in (.62,1.70):
        box("CAR006_Door_Seam_"+side+"_"+str(z),(x*1.312,.69,z),(.012,.34,.012),"01_BODY",DARK,.002)
    box("CAR006_Door_Handle_"+side,(x*1.303,.82,.85),(.025,.035,.16),"03_FASCIA",CHROME,.008)
    sphere("CAR006_Mirror_"+side,(x*1.31,1.00,2.05),(.11,.07,.13),"03_FASCIA",CHROME)

# Four wheel assemblies; dimensions explicitly estimated.
for axle,z,track in (("Rear",Z_REAR,REAR_TRACK),("Front",Z_FRONT,FRONT_TRACK)):
    for side,sgn in (("L",1),("R",-1)):
        x=sgn*track/2; label=axle+"_"+side
        cyl_x("CAR006_Tyre_"+label,(x,WHEEL_R,z),WHEEL_R,WHEEL_W,"04_WHEELS",RUBBER,48)
        torus_x("CAR006_Tire_Sidewall_"+label,(x+sgn*WHEEL_W*.48,WHEEL_R,z),WHEEL_R*.78,.045,"04_WHEELS",RUBBER)
        cyl_x("CAR006_Rim_"+label,(x+sgn*WHEEL_W*.54,WHEEL_R,z),WHEEL_R*.63,.035,"04_WHEELS",CHROME)
        cyl_x("CAR006_Hub_"+label,(x+sgn*WHEEL_W*.57,WHEEL_R,z),WHEEL_R*.18,.045,"04_WHEELS",DARK)
        for k in range(8):
            a=2*math.pi*k/8
            yy=WHEEL_R+math.sin(a)*WHEEL_R*.42
            zz=z+math.cos(a)*WHEEL_R*.42
            box("CAR006_Spoke_"+label+"_"+str(k),(x+sgn*WHEEL_W*.59,yy,zz),(.025,.025,WHEEL_R*.78),"04_WHEELS",CHROME,.003,(-a,0,0))

# Front/rear fascia. ACA period note identifies inset iodine auxiliaries for Serie 2.
box("CAR006_Grille",(0,.79,Z_FRONT_FACE+.015),(1.05,.22,.045),"03_FASCIA",DARK,.02)
box("CAR006_Front_Bumper",(0,.48,Z_FRONT_FACE+.09),(1.76,.13,.12),"03_FASCIA",CHROME,.03)
box("CAR006_Rear_Bumper",(0,.48,Z_REAR_FACE-.08),(1.76,.13,.12),"03_FASCIA",CHROME,.03)
for side,sgn in (("L",1),("R",-1)):
    cyl_z("CAR006_Headlamp_"+side,(sgn*.59,.78,Z_FRONT_FACE+.045),.105,.035,"03_FASCIA",LAMP)
    cyl_z("CAR006_Iodine_Aux_Lamp_"+side,(sgn*.23,.78,Z_FRONT_FACE+.05),.075,.04,"03_FASCIA",LAMP)
    box("CAR006_Tail_Lamp_"+side,(sgn*.64,.77,Z_REAR_FACE-.025),(.24,.16,.045),"03_FASCIA",RED,.02)

# Separate guide only: Opus lower stripe is documented as wider, exact art/width still pending.
for side,sgn in (("L",1),("R",-1)):
    box("CAR006_Opus_Stripe_GUIDE_"+side,(sgn*.916,.56,.98),(.012,.09,2.35),"06_STRIPE_GUIDES",STRIPE,.002)

# Simplified underbody and visible interior masses.
box("CAR006_Underbody",(0,.31,1.30),(1.42,.16,2.72),"07_UNDERBODY",DARK,.035)
box("CAR006_Front_Axle_Guide",(0,.34,Z_FRONT),(1.48,.08,.10),"07_UNDERBODY",CHROME,.012)
box("CAR006_Rear_Axle_Guide",(0,.34,Z_REAR),(1.48,.08,.10),"07_UNDERBODY",CHROME,.012)

# Simplified Chevrolet 250 inline-six powertrain, based on Argentine Opus descriptions.
# Mechanical dimensions and exact accessory placement are schematic estimates.
box("CAR006_Engine_Block",(0,.56,2.48),(.60,.34,.98),"08_POWERTRAIN",ENGINE_RED,.055)
box("CAR006_Engine_Cylinder_Head",(0,.755,2.48),(.62,.12,1.02),"08_POWERTRAIN",ENGINE_RED,.035)
box("CAR006_Valve_Cover",(0,.825,2.48),(.32,.045,.88),"08_POWERTRAIN",CHROME,.025)
for i in range(6):
    zc=2.08+i*.16
    cyl_y("CAR006_Spark_Plug_Guide_"+str(i),(-.22,.80,zc),.018,.09,"08_POWERTRAIN",CHROME,16)
box("CAR006_Intake_Manifold",(-.22,.68,2.48),(.18,.12,.78),"08_POWERTRAIN",CHROME,.025)
box("CAR006_Exhaust_Manifold",(.27,.55,2.48),(.13,.13,.82),"08_POWERTRAIN",DARK,.02)
air_cleaner=cyl_y("CAR006_Air_Cleaner_Canister",(0,.835,2.48),.16,.055,"08_POWERTRAIN",ENGINE_RED,40)
air_cleaner["historical_inscription"]="250 Plus"
air_cleaner["note"]="Inscription reported in Argentine Opus descriptions; lettering mesh not generated."
# Optional comfort/accessory equipment: schematic, not asserted on every car.
box("CAR006_AC_Compressor_Optional",(-.36,.48,2.72),(.18,.16,.22),"09_OPTIONAL_EQUIPMENT",CHROME,.025)
box("CAR006_Power_Steering_Pump_Optional",(.36,.49,2.70),(.16,.16,.18),"09_OPTIONAL_EQUIPMENT",CHROME,.025)
# Electrically operated rear-left antenna, shown retracted/short for blockout.
box("CAR006_Electric_Antenna_Base_Optional",(.76,.84,-.76),(.07,.07,.10),"09_OPTIONAL_EQUIPMENT",CHROME,.018)
box("CAR006_Electric_Antenna_Optional",(.76,1.02,-.76),(.018,.32,.018),"09_OPTIONAL_EQUIPMENT",CHROME,.008)
box("CAR006_Radiator",(0,.56,3.55),(.94,.48,.12),"08_POWERTRAIN",DARK,.025)
box("CAR006_Fan_Shroud",(0,.58,3.43),(.58,.46,.045),"08_POWERTRAIN",CHROME,.025)
transmission=box("CAR006_Transmission",(0,.48,1.55),(.42,.30,.62),"08_POWERTRAIN",DARK,.04)
transmission["documented_variants"]="manual standard; automatic optional"
box("CAR006_Rear_Differential",(0,.30,0.0),(.42,.34,.30),"08_POWERTRAIN",CHROME,.045)
cyl_z("CAR006_Drive_Shaft",(0,.34,.78),.055,1.20,"08_POWERTRAIN",CHROME,20)
# Exhaust route and muffler are visual guides only; routing/diameter await underbody references.
cyl_z("CAR006_Exhaust_Pipe_L",(.48,.25,.55),.035,2.0,"08_POWERTRAIN",CHROME,16)
cyl_z("CAR006_Exhaust_Muffler_L",(.48,.25,-.55),.09,.48,"08_POWERTRAIN",DARK,24)
cyl_z("CAR006_Exhaust_Tailpipe_L",(.48,.25,-.885),.035,.21,"08_POWERTRAIN",CHROME,16)
# Interior layout follows Argentine descriptions of the Opus '78 redesign.
# Dashboard, centre console and cassette aperture are separate reviewable pieces.
box("CAR006_Dashboard",(0,.96,2.03),(1.30,.17,.20),"05_INTERIOR",TRIM,.035)
box("CAR006_Dashboard_Fascia",(0,.91,1.94),(1.22,.12,.055),"05_INTERIOR",DARK,.012)
box("CAR006_Instrument_Binnacle",(.39,1.00,1.90),(.42,.19,.12),"05_INTERIOR",TRIM,.025)
for i,xg in enumerate((.52,.39,.26)):
    gauge=cyl_z("CAR006_Gauge_"+str(i),(xg,.98,1.855),.045,.018,"05_INTERIOR",CHROME,24)
    if i == 1: gauge["documented_speedometer_scale_kmh"] = 220
box("CAR006_Cassette_Opening",(0,.91,1.895),(.34,.055,.035),"05_INTERIOR",CHROME,.006)
box("CAR006_Centre_Console",(0,.67,1.43),(.30,.24,.78),"05_INTERIOR",TRIM,.035)
box("CAR006_Console_Face",(0,.80,1.63),(.24,.025,.30),"05_INTERIOR",DARK,.012)
box("CAR006_Console_Cassette",(0,.817,1.70),(.16,.018,.045),"05_INTERIOR",CHROME,.004)
stereo=box("CAR006_Norman_Cassette_Stereo",(0,.823,1.64),(.17,.025,.065),"05_INTERIOR",DARK,.006)
stereo["documented_brand"]="Norman"
for side,sgn in (("L",1),("R",-1)):
    speaker= cyl_y("CAR006_Rear_Speaker_"+side,(sgn*.42,.99,.03),.085,.025,"05_INTERIOR",DARK,24)
    speaker["location_note"]="rear parcel shelf, upward-facing schematic"
box("CAR006_Floor_Carpet",(0,.43,1.23),(1.30,.06,1.85),"05_INTERIOR",DARK,.025)
for side,sgn in (("L",1),("R",-1)):
    x=sgn*.40
    box("CAR006_Seat_Cushion_Front_"+side,(x,.66,1.48),(.58,.20,.62),"05_INTERIOR",TRIM,.09)
    box("CAR006_Seat_Back_Front_"+side,(x,.91,1.20),(.58,.48,.18),"05_INTERIOR",TRIM,.09)
    box("CAR006_Door_Panel_"+side,(sgn*.82,.66,1.16),(.07,.38,.98),"05_INTERIOR",TRIM,.025)
    box("CAR006_Door_Armrest_"+side,(sgn*.78,.80,1.16),(.12,.07,.55),"05_INTERIOR",CHROME,.025)
# Redesigned, wider rear bench and backrest; upholstery pattern remains unassigned.
box("CAR006_Rear_Seat_Cushion",(0,.61,.45),(1.12,.18,.52),"05_INTERIOR",TRIM,.075)
box("CAR006_Rear_Seat_Back",(0,.80,.22),(1.12,.42,.20),"05_INTERIOR",TRIM,.075)
# Left-hand drive: wheel faces the driver, column runs forward and down to the dashboard.
wheel=torus_z("CAR006_Steering_Wheel",(.39,1.02,1.70),.19,.014,"05_INTERIOR",DARK)
wheel.rotation_euler=(math.radians(20),0,0)
column=cyl_z("CAR006_Steering_Column",(.39,.965,1.85),.03,.32,"05_INTERIOR",CHROME)
column.rotation_euler=(math.radians(20),0,0)

# Non-final stripe guide and optional equipment stay out of the default GLB.
for o in collections["06_STRIPE_GUIDES"].objects: o["export"]=False
for o in collections["09_OPTIONAL_EQUIPMENT"].objects: o["export"]=False
scene["CAR006_status"]="BLOCKOUT_NOT_APPROVED"
scene["CAR006_dimensions"]="1973 Argentine Serie 2 provisional family datum; Opus 78-specific dimensions unverified"
scene["CAR006_estimates"]="wheel dimensions, overhangs, body loft, cabin, glass, trim, lamps, interior, powertrain and accessory placement"
scene["CAR006_features"]="Argentine Serie 2 coupe; hardtop; inset iodine lamps; Opus interior; red Chevrolet 250 inline-six schematic; wider lower stripe guide; no false hood scoops"
scene["CAR006_source_policy"]="Argentine pages/publications only"

# Validate required semantic parts before writing any deliverable.
required_objects = (
    "CAR006_Body_Main", "CAR006_Hood", "CAR006_Rear_Deck", "CAR006_Roof",
    "CAR006_Windshield", "CAR006_Rear_Window",
    "CAR006_Grille", "CAR006_Front_Bumper", "CAR006_Rear_Bumper",
    "CAR006_Dashboard", "CAR006_Centre_Console", "CAR006_Norman_Cassette_Stereo", "CAR006_Rear_Speaker_L", "CAR006_Rear_Speaker_R",
    "CAR006_Rear_Seat_Back", "CAR006_Steering_Wheel",
    "CAR006_Engine_Block", "CAR006_Engine_Cylinder_Head",
    "CAR006_Air_Cleaner_Canister", "CAR006_Radiator",
    "CAR006_Transmission", "CAR006_Rear_Differential",
    "CAR006_Drive_Shaft", "CAR006_Exhaust_Muffler_L",
)
missing_objects = [name for name in required_objects if bpy.data.objects.get(name) is None]
tyre_objects = [o for o in bpy.data.objects if o.name.startswith("CAR006_Tyre_")]
if missing_objects:
    raise RuntimeError("CAR-006 missing required objects: " + ", ".join(missing_objects))
if len(tyre_objects) != 4:
    raise RuntimeError("CAR-006 expected four tyres, found " + str(len(tyre_objects)))
if any(o.get("export", True) for o in collections["06_STRIPE_GUIDES"].objects):
    raise RuntimeError("CAR-006 stripe guides must remain excluded from GLB")
if any(o.get("export", True) for o in collections["09_OPTIONAL_EQUIPMENT"].objects):
    raise RuntimeError("CAR-006 optional equipment must remain outside the default GLB")
if root.get("asset_state") != "BLOCKOUT_NOT_APPROVED":
    raise RuntimeError("CAR-006 approval state must remain BLOCKOUT_NOT_APPROVED")
# Measure the evaluated geometry: names alone do not catch swapped axes or sides.
bpy.context.view_layer.update()
depsgraph=bpy.context.evaluated_depsgraph_get()
def bounds(objects):
    points=[]
    for o in objects:
        e=o.evaluated_get(depsgraph); m=e.to_mesh()
        points.extend(e.matrix_world @ v.co for v in m.vertices); e.to_mesh_clear()
    return [(min(p[i] for p in points),max(p[i] for p in points)) for i in range(3)]
exported=[o for key in ("01_BODY","02_GLASS","03_FASCIA","04_WHEELS","05_INTERIOR","07_UNDERBODY","08_POWERTRAIN")
          for o in collections[key].objects]
envelope=bounds(o for o in exported if "Mirror" not in o.name)
for label,(low,high),expected in zip(("width","height","length"),envelope,(WIDTH,HEIGHT,LENGTH)):
    if abs((high-low)-expected)>.03:
        raise RuntimeError(f"CAR-006 {label} is {high-low:.3f} m, expected {expected:.3f} m")
if abs(envelope[1][0])>.01:
    raise RuntimeError("CAR-006 does not rest on the ground plane")
def centre(name, axis): return sum(bounds([bpy.data.objects[name]])[axis])/2
for o in exported:
    if o.name.endswith(("_L","_R")) and (centre(o.name,0)>0)!=o.name.endswith("_L"):
        raise RuntimeError("CAR-006 left is +X; wrong side: "+o.name)
if centre("CAR006_Steering_Wheel",0)<=0:
    raise RuntimeError("CAR-006 must be left-hand drive (+X)")
if not centre("CAR006_Rear_Bumper",2)<centre("CAR006_Seat_Back_Front_L",2)<centre("CAR006_Seat_Cushion_Front_L",2)<centre("CAR006_Steering_Wheel",2)<centre("CAR006_Front_Bumper",2):
    raise RuntimeError("CAR-006 longitudinal order is wrong; front is +Z")
print("CAR-006 measured W x H x L (without mirrors):"," x ".join(f"{b-a:.3f}" for a,b in envelope))
print("CAR-006 semantic validation passed:", len(required_objects), "required parts;", len(tyre_objects), "tyres.")

# Save editable Blender master.
os.makedirs(os.path.dirname(BLEND),exist_ok=True)
os.makedirs(os.path.dirname(GLB),exist_ok=True)
bpy.ops.object.select_all(action="DESELECT")
root.select_set(True)
bpy.context.view_layer.objects.active=root
bpy.ops.wm.save_as_mainfile(filepath=BLEND)

# Export body, glass, fascia, wheels, interior and underbody; stripe guides excluded.
export=[]
for key in ("01_BODY","02_GLASS","03_FASCIA","04_WHEELS","05_INTERIOR","07_UNDERBODY","08_POWERTRAIN"):
    export.extend(list(collections[key].objects))
bpy.ops.object.select_all(action="DESELECT")
for o in export: o.select_set(True)
if export:
    bpy.context.view_layer.objects.active=export[0]
    bpy.ops.export_scene.gltf(filepath=GLB,export_format="GLB",use_selection=True,export_apply=True,export_yup=False)
print("CAR-006 complete low-poly blockout generated.")
print("BLEND:",BLEND)
print("GLB:",GLB)
print("WARNING: dimensions and geometry remain provisional; review in Blender before use.")
