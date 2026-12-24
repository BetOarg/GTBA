# GIS

Carpeta geoespacial de GTBA. Separa fuentes originales, metadatos, proyectos QGIS y datos derivados.

## Estructura

- `Sources/README.md`: registro de recursos exactos, licencias y estado.
- `Projects/Palermo/README.md`: estado del piloto y salidas locales previstas.
- `Processing/README.md`: reglas de procesamiento reproducible.
- `WorkingData/`: originales descargados, GeoPackage, proyecto QGIS e intercambios locales; excluida de Git.
- `HistoricalMaps/`: planos/imágenes solo cuando el uso esté autorizado.
- `GeoJSON/` y `Roads/`: derivados livianos y documentados, si procede.

## Flujo automatizado

1. `python scripts/fetch_badata_resources.py`: descarga cuatro recursos oficiales seleccionados por resource ID, con manifiesto SHA-256 y licencias separadas.
2. `python -m pip install -r requirements-gis.txt`.
3. `python scripts/prepare_palermo_gis.py`: valida capas, recorta al límite administrativo actual de Palermo y crea GeoPackage.
4. Desde QGIS Desktop, ejecutar `scripts/create_palermo_qgis_project.py` en la Consola Python.
5. Medir un punto de control en EPSG:32721 y ejecutar `scripts/export_unreal_local.py` con Este/Norte explícitos.

## Documentación

- [Plan piloto GIS Palermo](../docs/plan-piloto-gis-palermo.md)
- [Descarga, procesamiento QGIS y exportación local](../docs/descarga-badata-gis.md)
- [Auditoría de recursos gratuitos](../docs/auditoria-recursos-gratuitos.md)
- [Investigación cartográfica 1978](../docs/investigacion-cartografica-1978.md)

## Reglas

- Mantener originales intactos y calcular SHA-256.
- Registrar licencia del dataset y del recurso por separado.
- No asumir que cartografía actual representa 1978.
- No subir datasets grandes ni proyectos QGIS con rutas locales.
- No fijar origen Unreal por intuición; medirlo en QGIS.
- CRS métrico preliminar: EPSG:32721; verificar fuentes antes de reproyectar.
- No enviar datos del proyecto a APIs pagas o servicios remotos.
- El JSON local de Unreal es intercambio geométrico 2D; no es una escena ni una malla importada.

## Estado

Scripts y pruebas incorporados. La ejecución con datos reales está pendiente porque el entorno de esta sesión no pudo resolver DNS de BA Data/CDN. No existe todavía un GeoPackage real ni un proyecto QGIS generado con esas fuentes.
