"""Exportación GLB común para los blockouts de vehículos.

Los generadores trabajan en metros con +X adelante, +Y a la izquierda y +Z arriba.
glTF 2.0 usa +Y arriba y el frente del modelo hacia +Z. Este módulo hace esa
conversión, deja el origen de cada pieza en su centro y comparte materiales.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import trimesh

# (x, y, z) del generador -> (y, z, x) de glTF. Es una rotación pura, sin espejo.
# El frente queda en +Z y la izquierda en +X, como piden glTF 2.0 (sección 3.4)
# y docs/web-vehicle-glb-contract.md. Que las cámaras glTF miren hacia -Z no
# cambia el frente de los modelos.
SOURCE_TO_GLTF = np.array([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0], [0, 0, 0, 1]], dtype=float)


def build_scene(parts, metadata: dict | None = None) -> trimesh.Scene:
    scene = trimesh.Scene()
    materials: dict[tuple[int, ...], trimesh.visual.material.PBRMaterial] = {}
    for name, source in parts:
        color = tuple(int(value) for value in source.visual.face_colors[0])
        if color not in materials:
            materials[color] = trimesh.visual.material.PBRMaterial(
                name="M_Blockout_%02X%02X%02X" % color[:3],
                baseColorFactor=color,
                metallicFactor=0.0,
                roughnessFactor=0.8,
                alphaMode="BLEND" if color[3] < 255 else "OPAQUE",
                doubleSided=not source.is_watertight,
            )
        mesh = trimesh.Trimesh(vertices=source.vertices, faces=source.faces, process=False)
        mesh.apply_transform(SOURCE_TO_GLTF)
        center = mesh.bounds.mean(axis=0)
        mesh.apply_translation(-center)
        mesh.visual = trimesh.visual.TextureVisuals(material=materials[color])
        scene.add_geometry(
            mesh, node_name=name, geom_name=name,
            transform=trimesh.transformations.translation_matrix(center),
        )
    scene.metadata.update(metadata or {})
    return scene


def export_vehicle(parts, path: Path, metadata: dict | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    build_scene(parts, metadata).export(path)
