# Descarga reproducible de BA Data

Este procedimiento consulta la API pública oficial de BA Data (CKAN) para recuperar metadatos y localizar los archivos de calles, manzanas y espacios verdes. La herramienta usa únicamente Python estándar: no necesita paquetes externos, tokens ni servicios pagos.

## Requisitos

- Clon local del repositorio.
- Python 3.10 o posterior.
- Conexión HTTPS a `data.buenosaires.gob.ar`.
- Espacio libre suficiente en disco.

## 1. Consultar sin descargar

Desde la raíz del repositorio:

```bash
python scripts/fetch_badata_resources.py --dry-run
```

El modo de prueba consulta los metadatos CKAN y muestra recursos vectoriales detectados, pero no descarga archivos.

## 2. Descargar capas

```bash
python scripts/fetch_badata_resources.py
```

Por defecto consulta los identificadores CKAN `juqdkmgo-30` (calles), `manzanas` y `espacios-verdes`. Si el portal cambia los identificadores, pasar los IDs vigentes explícitamente:

```bash
python scripts/fetch_badata_resources.py --dataset ID_CALLES --dataset ID_MANZANAS --dataset ID_ESPACIOS_VERDES
```

Los archivos se guardan en `GIS/WorkingData/BAData/`, directorio excluido de Git. Cada descarga nueva se transmite por bloques, se calcula SHA-256 y se registra en `download-manifest.json`. El manifiesto incluye URL, ID del recurso, formato, licencia publicada, fecha de modificación, tamaño y checksum. Los archivos existentes no se sobrescriben.

El límite predeterminado es 700 MB por recurso. Para cambiarlo conscientemente:

```bash
python scripts/fetch_badata_resources.py --max-mb 900
```

No usar límites mayores para parcelas sin revisar antes el tamaño y la licencia. El conjunto de parcelas catastrales de referencia se había reportado como muy voluminoso y no forma parte de la descarga predeterminada.

## 3. Validación posterior obligatoria

Una descarga exitosa solo demuestra que se obtuvo un archivo y que su checksum fue calculado. **No demuestra** que la geometría, el CRS, la cobertura ni la licencia sean adecuados para el juego.

Para cada archivo:

1. Verificar que el formato real coincide con el declarado por el recurso.
2. Abrirlo localmente en QGIS.
3. Registrar CRS declarado, extensión, tipo geométrico, cantidad de entidades y campos.
4. Ejecutar comprobación de geometrías inválidas y documentar el resultado.
5. Confirmar cobertura del piloto Palermo y recortar solo después de definir un AOI sustentado en capas oficiales.
6. Conservar originales sin editar y realizar el procesamiento en copias.
7. Confirmar licencia y atribución del recurso concreto antes de redistribuir derivados.

Si la API, un recurso o el host de descarga devuelve error, conservar el error en el informe de ejecución y reintentar más tarde. No sustituir automáticamente la fuente por OSM, tiles de fotografía aérea 2017 u otro archivo de procedencia distinta.

## 4. Fuente y condiciones

- Portal: https://data.buenosaires.gob.ar/
- API CKAN: https://data.buenosaires.gob.ar/api/3/action/
- Documentación de la API: https://datosabiertos-apis.buenosaires.gob.ar/BA_Root/Documentacion?schema_name=ba_data
- Contacto técnico publicado: datosabiertos@buenosaires.gob.ar

La licencia se registra desde los metadatos de cada conjunto, pero debe revisarse en la ficha oficial y conservarse la atribución requerida. No extrapolar la licencia de calles/manzanas a parcelas, fotografías históricas ni otros datasets.

## Estado

**Herramienta incorporada; ejecución local pendiente.** El entorno de trabajo de esta sesión no pudo resolver el DNS del portal, por lo que no se descargó ni validó ningún dato. La ejecución real deberá realizarse desde una máquina con conectividad al portal.
