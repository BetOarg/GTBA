# Descarga y procesamiento GIS de Buenos Aires

El flujo consulta la API pública oficial de BA Data (CKAN), descarga recursos vectoriales concretos y prepara un GeoPackage local para Palermo. No requiere tokens ni servicios pagos.

## Qué descargar para el primer sector

El descargador selecciona cuatro recursos oficiales y vectoriales:
- Callejero de Buenos Aires (GeoJSON): trazas, nombres y atributos viales actuales.
- Manzanas catastrales (GeoJSON): polígonos de manzana para blockout.
- Espacios verdes públicos (GeoJSON): parques y espacios abiertos para orientar el sector.
- Barrios oficiales (GeoJSON): límite administrativo actual de Palermo para recorte reproducible.

Son datos contemporáneos. No acreditan por sí solos el trazado, límites, sentidos, anchos ni usos urbanos de 1978. No descargar toda la ciudad en formatos duplicados ni recursos pagos: para el primer blockout estos cuatro recursos son la base mínima.

## Requisitos

- Clon local del repositorio.
- Windows 10/11 y Python 3.10 o posterior.
- Conexión HTTPS a `data.buenosaires.gob.ar` y `cdn.buenosaires.gob.ar`.
- Espacio libre suficiente.
- Para procesamiento y exportación: instalar `requirements-gis.txt`.
- Para crear el proyecto QGIS: QGIS Desktop 3.34 o posterior instalado.

## Descarga simplificada en Windows

Desde PowerShell, dentro de la carpeta clonada de GTBA:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\download_gtba_data.ps1
```

El ajuste de ExecutionPolicy afecta solo a la sesión actual de PowerShell. Si la política de tu equipo ya permite ejecutar scripts, omití la primera línea.

El lanzador:
1. Comprueba Python 3.
2. Crea `.venv` si no existe.
3. Ejecuta el descargador con el límite predeterminado de 700 MB por archivo.
4. Deja los originales en `GIS/WorkingData/BAData/`.
5. Conserva un manifiesto con IDs, URL, formato, licencias declaradas, fecha de modificación, tamaño y SHA-256.

No sube los datos a GitHub; el directorio de trabajo está excluido de Git. No sobrescribe archivos existentes.

## Descarga manual / consulta previa

Para revisar los recursos sin descargarlos:

```powershell
.\.venv\Scripts\python.exe scripts/fetch_badata_resources.py --dry-run
```

Para descargar directamente:

```powershell
.\.venv\Scripts\python.exe scripts/fetch_badata_resources.py
```

El descargador valida los IDs seleccionados contra los metadatos actuales de CKAN. Si falla un recurso, no considerar completa la descarga: revisar `GIS/WorkingData/BAData/download-manifest.json` y los mensajes de error. No aumentar el límite sin inspeccionar el tamaño y el recurso.

## Procesar el sector Palermo

Instalar dependencias GIS gratuitas:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-gis.txt
```

Ejecutar:

```powershell
.\.venv\Scripts\python.exe scripts/prepare_palermo_gis.py
```

El proceso:
1. Lee los cuatro recursos desde el manifiesto; no adivina nombres ni rutas.
2. Comprueba que los archivos existen y que las capas no están vacías.
3. Lee el CRS declarado. Para GeoJSON sin CRS aplica EPSG:4326 conforme al estándar; para otros formatos sin CRS se detiene.
4. Registra extensiones y geometrías inválidas; repara las inválidas solo en las copias procesadas.
5. Selecciona el polígono oficial del barrio cuyo nombre es Palermo.
6. Reproyecta a EPSG:32721 (WGS 84 / UTM 21S) para mediciones métricas locales.
7. Recorta calles, manzanas y espacios verdes al polígono administrativo actual de Palermo.
8. Genera `gtba_palermo_reference.gpkg` y `validation-report.json` en `GIS/WorkingData/Palermo/`.

**Advertencia histórica:** el polígono administrativo actual delimita un área de trabajo reproducible, no demuestra el perímetro del barrio ni la configuración urbana de 1978. Las capas de calles, manzanas y espacios verdes son contemporáneas.

## Proyecto QGIS

Abrir QGIS Desktop, abrir la Consola Python y ejecutar desde la raíz del repositorio:

```python
import os
os.chdir(r"RUTA/AL/CLON/GTBA")
exec(open("scripts/create_palermo_qgis_project.py", encoding="utf-8").read())
```

El script carga las capas del GeoPackage, aplica simbología básica y guarda `GTBA_Palermo_actual.qgz` en la carpeta de trabajo local. No se versiona el proyecto con rutas locales ni los datos descargados.

## Exportación local para Unreal

El origen no se inventa ni se fija en el centroide del barrio. Primero se debe elegir en QGIS un punto de control físico identificable y medir sus coordenadas Este/Norte en EPSG:32721. Después:

```powershell
.\.venv\Scripts\python.exe scripts/export_unreal_local.py --origin-easting ESTE_UTM_METROS --origin-northing NORTE_UTM_METROS
```

El script comprueba que el origen caiga dentro del AOI y genera `unreal_local_geometry.json`. El esquema usa coordenadas locales en metros relativas al origen:
- Unreal X = Este.
- Unreal Y = Norte.
- Unreal Z = 0 (sin datos de elevación).
- Escala de importación: 1 m = 100 cm.

La exportación es geometría 2D de referencia; no crea calzadas con ancho, edificios 3D, terreno ni una escena Unreal. No importar al juego hasta validar el origen, la alineación y la escala en una prueba de control.

## Validación GIS obligatoria

En QGIS revisar:
- CRS de origen y de destino.
- Número de entidades antes y después del recorte.
- Tipo de geometría y entidades multipartes.
- Geometrías inválidas o vacías.
- Extensión geográfica y superposición visual.
- Coincidencia con referencias oficiales independientes.
- Atribución y permiso de uso comercial del recurso concreto.

No exportar a Unreal hasta revisar estas comprobaciones y fijar un punto de origen real medido en el proyecto.

## Fuentes y licencias

- Portal: https://data.buenosaires.gob.ar/
- Dataset Calles: https://data.buenosaires.gob.ar/dataset/calles
- Recurso Callejero GeoJSON: https://data.buenosaires.gob.ar/dataset/calles/resource/2941f731-0a2e-4391-b8c9-a2912a80c081
- Dataset Manzanas: https://data.buenosaires.gob.ar/dataset/manzanas
- Recurso Manzanas GeoJSON: https://data.buenosaires.gob.ar/dataset/juqdkmgo-138/resource/78a97854-6930-4d1c-b345-deb43168d88d
- API CKAN: https://data.buenosaires.gob.ar/api/3/action/
- Documentación API: https://datosabiertos-apis.buenosaires.gob.ar/BA_Root/Documentacion?schema_name=ba_data
- Contacto: datosabiertos@buenosaires.gob.ar

El portal de BA Data indica licencia CC-BY-2.5-AR para el conjunto Calles. El descargador guarda por separado la licencia declarada a nivel de dataset y de recurso en el manifiesto; la licencia efectiva debe verificarse en el recurso descargado y sus metadatos antes de redistribuir datos o derivados. Mantener atribución, URL de origen, fecha de descarga y SHA-256. No asumir que todos los recursos de un mismo dataset tienen idénticas condiciones.

## Estado de la descarga en este entorno

La conexión de ejecución disponible para esta sesión no pudo resolver DNS de BA Data/CDN. Por eso no puedo afirmar que los archivos originales se hayan descargado aquí. El lanzador de Windows quedó incorporado para ejecutar la descarga desde el PC con conexión; el manifiesto indicará individualmente qué recursos se obtuvieron y cuáles fallaron.
