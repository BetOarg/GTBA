"""Create a QGIS project from the processed Palermo GeoPackage.

Run inside the QGIS Python Console after changing the working directory to the
root of the GTBA repository:
    exec(open("scripts/create_palermo_qgis_project.py", encoding="utf-8").read())
"""
from pathlib import Path

from qgis.core import (
    QgsCoordinateReferenceSystem,
    QgsProject,
    QgsVectorLayer,
    QgsFillSymbol,
    QgsLineSymbol,
    QgsSingleSymbolRenderer,
    QgsReferencedRectangle,
)

ROOT = Path.cwd()
GPKG = ROOT / "GIS/WorkingData/Palermo/gtba_palermo_reference.gpkg"
PROJECT_PATH = ROOT / "GIS/WorkingData/Palermo/GTBA_Palermo_actual.qgz"
CRS = QgsCoordinateReferenceSystem("EPSG:32721")

if not GPKG.is_file():
    raise FileNotFoundError(f"No existe {GPKG}. Ejecutar primero scripts/prepare_palermo_gis.py")

project = QgsProject.instance()
project.clear()
project.setCrs(CRS)
project.setTitle("GTBA — Palermo — Base cartográfica actual (no histórica)")

layer_specs = [
    ("manzanas_palermo_actual", "Manzanas actuales", "polygon", {"color": "210,210,210,255", "outline_color": "130,130,130,255", "outline_width": "0.18"}),
    ("espacios_verdes_palermo_actual", "Espacios verdes actuales", "polygon", {"color": "120,170,110,180", "outline_color": "65,110,60,255", "outline_width": "0.22"}),
    ("calles_palermo_actual", "Calles actuales", "line", {"line_color": "180,75,55,255", "line_width": "0.45"}),
    ("aoi_palermo_actual", "Límite administrativo actual de Palermo", "polygon", {"style": "no", "outline_color": "30,90,170,255", "outline_width": "0.8"}),
]

loaded = []
for layer_name, title, geometry_type, symbol_props in layer_specs:
    uri = f"{GPKG}|layername={layer_name}"
    layer = QgsVectorLayer(uri, title, "ogr")
    if not layer.isValid():
        print(f"OMITIDA: no se encontró o no se pudo abrir {layer_name}")
        continue
    if geometry_type == "line":
        symbol = QgsLineSymbol.createSimple(symbol_props)
    else:
        symbol = QgsFillSymbol.createSimple(symbol_props)
    layer.setRenderer(QgsSingleSymbolRenderer(symbol))
    project.addMapLayer(layer)
    loaded.append(layer)

if not loaded:
    raise RuntimeError("No se pudo cargar ninguna capa del GeoPackage.")

extent = loaded[0].extent()
for layer in loaded[1:]:
    extent.combineExtentWith(layer.extent())
project.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(extent, CRS))

PROJECT_PATH.parent.mkdir(parents=True, exist_ok=True)
if not project.write(str(PROJECT_PATH)):
    raise RuntimeError(f"QGIS no pudo guardar el proyecto: {PROJECT_PATH}")

print(f"Proyecto QGIS guardado: {PROJECT_PATH}")
print(f"Capas cargadas: {len(loaded)}")
print("ADVERTENCIA: las capas describen cartografía contemporánea, no Buenos Aires de 1978.")
