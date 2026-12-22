# Proyecto GIS — Palermo

**Estado:** pipeline implementado; ejecución con datos reales pendiente. Este directorio contiene documentación y scripts, no capas descargadas ni un proyecto QGIS generado.

## Alcance inicial

Se usa el polígono administrativo contemporáneo oficial del barrio Palermo como AOI reproducible. Esto no implica que su límite ni las capas actuales representen el año 1978. El recorte se realiza sobre el barrio completo; el piloto específico Planetario–Rosedal–lagos–Av. del Libertador–Hipódromo se delimitará con puntos de control y evidencia cartográfica, sin inventar un rectángulo arbitrario.

## Flujo

1. Descargar recursos oficiales con `scripts/fetch_badata_resources.py`.
2. Generar `gtba_palermo_reference.gpkg` y `validation-report.json` mediante `scripts/prepare_palermo_gis.py`.
3. Crear `GTBA_Palermo_actual.qgz` desde QGIS con `scripts/create_palermo_qgis_project.py`.
4. Revisar visualmente las capas y documentar CRS, atributos, geometrías y cobertura.
5. Seleccionar un punto físico reconocible, medir coordenadas EPSG:32721 y exportar geometría local mediante `scripts/export_unreal_local.py`.

## Salidas locales previstas

Los artefactos se guardan en `GIS/WorkingData/Palermo/`, directorio excluido de Git:
- `gtba_palermo_reference.gpkg`
- `validation-report.json`
- `GTBA_Palermo_actual.qgz`
- `unreal_local_geometry.json` (solo tras indicar origen explícito)

## CRS y origen

CRS métrico preliminar: EPSG:32721 (WGS 84 / UTM 21S). El origen Unreal no está fijado. Se exige medirlo en QGIS y comprobar que cae dentro del AOI. El exportador genera metros relativos con X=Este, Y=Norte, Z=0; la conversión a centímetros se aplica al importar en Unreal.

## Validación histórica

Las capas de calles, manzanas, espacios verdes y barrios son actuales. No se usarán como reconstrucción final de 1978. La comparación con vuelos 1978 y la confirmación de licencias siguen pendientes.

Consultar [Plan piloto GIS Palermo](../../../docs/plan-piloto-gis-palermo.md) y [procedimiento GIS completo](../../../docs/descarga-badata-gis.md).
