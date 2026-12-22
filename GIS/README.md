# GIS

Carpeta de trabajo geoespacial de GTBA. La estructura separa fuentes originales, metadatos, proyectos QGIS y datos derivados.

## Estructura

- `Sources/README.md`: registro de fuentes, licencias y estado de validación.
- `Projects/Palermo/README.md`: piloto Planetario–Rosedal–lagos–Libertador–Hipódromo.
- `Processing/README.md`: reglas de procesamiento reproducible.
- `WorkingData/`: carpeta local de datos descargados; excluida de Git.
- `HistoricalMaps/`: solo planos/imágenes cuyo uso esté autorizado.
- `GeoJSON/` y `Roads/`: derivados livianos y documentados.

## Documentación

- [Plan piloto GIS Palermo](../docs/plan-piloto-gis-palermo.md)
- [Descarga reproducible desde BA Data](../docs/descarga-badata-gis.md)
- [Auditoría de repositorios y fuentes gratuitas](../docs/auditoria-recursos-gratuitos.md)
- [Investigación cartográfica 1978](../docs/investigacion-cartografica-1978.md)

## Herramienta de descarga

`scripts/fetch_badata_resources.py` consulta la API CKAN oficial, descubre URLs de recursos vectoriales, descarga en bloques y genera un manifiesto con SHA-256. No requiere dependencias Python externas ni credenciales. La ejecución real debe hacerse desde un equipo con conectividad al portal; no se han descargado capas desde el entorno de esta sesión.

## Reglas

- Registrar fuente, fecha, licencia, CRS, escala/resolución, cobertura y confianza.
- Mantener originales intactos y calcular SHA-256.
- No asumir que datos actuales representan 1978.
- No subir datasets grandes o de licencia incierta.
- No transformar a Unreal hasta fijar CRS métrico, origen local y puntos de control.
- Procesar localmente; no depender de APIs pagas ni servicios remotos.
