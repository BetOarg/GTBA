#!/usr/bin/env python3
"""Parametric low-poly concept of the Argentine 1978 Ford Falcon Standard.

Original geometry, not a scan or final replica. Requires Python 3.10+ and trimesh.
Forward is +X, left/right are +/-Y, up is +Z.
Published nominal envelope: 4.730 x 1.790 x 1.400 m; wheelbase 2.780 m.
The exterior geometry is an evidence-informed artistic reconstruction.
"""
from pathlib import Path
import trimesh

OUT = Path(__file__).resolve().parent.parent / "Build" / "3D" / "Vehicles"
OUT.mkdir(parents=True, exist_ok=True)
C = {
    "paint":[0.62,0.18,0.12,255], "glass":[0.12,0.19,0.23,255],
    "rubber":[0.035,0.035,0.035,255], "chrome":[0.68,0.69,0.66,255],
    "lamp":[0.88,0.82,0.62,255], "tail":[0.55,0.06,0.035,255],
    "black":[0.025,0.025,0.025,255], "hub":[0.58,0.58,0.55,255]
}
parts=[]
def box(name, ext, pos, color):
    m=trimesh.creation.box(extents=ext); m.apply_translation(pos); m.visual.face_colors=C[color]; parts.append((name,m))
def cylinder(name, radius, depth, pos, color, sections=16):
    m=trimesh.creation.cylinder(radius=radius,height=depth,sections=sections)
    m.apply_transform(trimesh.transformations.rotation_matrix(1.57079632679,[1,0,0]))
    m.apply_translation(pos); m.visual.face_colors=C[color]; parts.append((name,m))
def mesh(name, vertices, faces, color):
    m=trimesh.Trimesh(vertices=vertices,faces=faces,process=True); m.visual.face_colors=C[color]; parts.append((name,m))

# Factory envelope dimensions are kept separate from mirror/tire-inclusive visual bounds.
box('Body_shell',[4.55,1.79,0.48],[0,0,0.73],'paint')
box('Lower_sill',[3.70,1.82,0.16],[-0.02,0,0.48],'paint')
box('Bonnet',[1.18,1.77,0.10],[1.70,0,0.99],'paint')
box('Boot_lid',[0.93,1.77,0.10],[-1.86,0,0.99],'paint')
box('Roof',[1.66,1.42,0.12],[-0.12,0,1.34],'paint')

for y in (-0.70,0.70):
    for name,x in [('A',0.78),('B',-0.20),('C',-1.12)]:
        box(f'{name}_pillar_{y}',[0.075,0.075,0.34],[x,y,1.19],'paint')
    mesh(f'Side_window_front_{y}',[[0.69,y*1.02,1.28],[0.60,y*1.02,1.04],[-0.12,y*1.02,1.04],[-0.12,y*1.02,1.28]],[[0,1,2],[0,2,3]],'glass')
    mesh(f'Side_window_rear_{y}',[[-0.28,y*1.02,1.28],[-0.28,y*1.02,1.04],[-1.00,y*1.02,1.04],[-1.05,y*1.02,1.28]],[[0,1,2],[0,2,3]],'glass')
    box(f'Door_handle_front_{y}',[0.16,0.035,0.035],[0.20,y*1.02,0.88],'chrome')
    box(f'Door_handle_rear_{y}',[0.16,0.035,0.035],[-0.72,y*1.02,0.88],'chrome')
    box(f'Square_mirror_{y}',[0.13,0.12,0.11],[0.76,y*1.03,1.12],'chrome')
    for i in range(5):
        box(f'Rear_pillar_vent_{y}_{i}',[0.025,0.025,0.19],[-1.03+i*0.045,y*1.08,1.15],'black')

mesh('Front_windscreen',[[0.78,-0.68,1.27],[0.78,0.68,1.27],[0.48,0.68,1.04],[0.48,-0.68,1.04]],[[0,1,2],[0,2,3]],'glass')
mesh('Rear_screen',[[-1.04,-0.68,1.27],[-1.04,0.68,1.27],[-1.38,0.68,1.04],[-1.38,-0.68,1.04]],[[0,1,2],[0,2,3]],'glass')

# Standard-specific 1978 face: vertical plastic grille and round headlamps.
box('Front_grille_surround',[0.06,0.82,0.28],[2.285,0,0.91],'chrome')
box('Front_grille_dark',[0.035,0.72,0.23],[2.322,0,0.91],'black')
for i in range(9):
    box(f'Vertical_grille_bar_{i}',[0.045,0.025,0.22],[2.335,-0.32+i*0.08,0.91],'chrome')
for y in (-0.59,0.59):
    cylinder(f'Round_headlamp_{y}',0.145,0.045,[2.215,y,0.94],'lamp',20)
    box(f'Wrap_indicator_{y}',[0.10,0.20,0.13],[2.24,y*1.15,0.77],'lamp')
box('Front_bumper',[0.13,1.86,0.13],[2.30,0,0.53],'chrome')
box('Rear_bumper',[0.13,1.86,0.13],[-2.30,0,0.53],'chrome')
for y in (-0.62,0.62):
    box(f'Rear_tail_lamp_{y}',[0.07,0.24,0.28],[-2.22,y,0.83],'tail')
    box(f'Reverse_lamp_{y}',[0.075,0.10,0.11],[-2.25,y,0.72],'lamp')

# Wheelbase and tracks from the published Standard 1978 technical sheet.
for axle,x,track in [('front',1.39,1.410),('rear',-1.39,1.380)]:
    for side in (-1,1):
        y=side*(track/2+0.035)
        cylinder(f'{axle}_tyre_{side}',0.325,0.16,[x,y,0.335],'rubber',20)
        cylinder(f'{axle}_hub_{side}',0.17,0.17,[x,y+side*0.008,0.335],'hub',16)

scene=trimesh.Scene()
for name,m in parts: scene.add_geometry(m,node_name=name)
scene.metadata.update({
    'asset_id':'CAR-001-FALCON-1978-STANDARD-CONCEPT',
    'vehicle':'Argentine Ford Falcon Standard, model year 1978',
    'evidence_status':'APPROXIMATED',
    'nominal_body_dimensions_m':[4.73,1.79,1.40],
    'wheelbase_m':2.78,'front_track_m':1.41,'rear_track_m':1.38,
    'geometry_status':'LOW_POLY_CONCEPT_NOT_FINAL_REPLICA',
    'historical_claim':'Major trim cues are source-informed; exact surface geometry is an artistic reconstruction.'
})
scene.export(OUT/'CAR-001_Ford_Falcon_1978_Standard_Concept.glb')
print(f'Exported {len(parts)} components to {OUT}')
