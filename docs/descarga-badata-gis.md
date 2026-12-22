# Descarga y procesamiento GIS de Buenos Aires

El flujo consulta la API pública oficial de BA Data (CKAN), descarga recursos vectoriales concretos y prepara un GeoPackage local para el barrio Palermo. No requiere tokens ni servicios pagos.

## Requisitos

- Clon local del repositorio.
- Python 3.10 o posterior.
- Conexión HTTPS a `data.buenosaires.gob.ar` y `cdn.buenosaires.gob.ar`.
- Espacio libre suficiente.
- Para procesamiento y exportación: instalar `requirements-gis.txt`.
- Para crear el proyecto QGIS: QGIS Desktop 3.34 o posterior instalado.

## Preparación recomendada en Windows 10/11 (PowerShell)

Desde PowerShell, entrar a la carpeta donde se clonó GTBA:

```powershell
cd C:\RUTA\A\GTBA
py -3 --version
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

No hace falta activar el entorno virtual; llamar directamente a su intérprete evita problemas con las políticas de ejecución de PowerShell. Las dependencias GIS se instalan en el paso 3.

Comprobar conectividad HTTPS antes de iniciar descargas:

```powershell
Test-NetConnection data.buenosaires.gob.ar -Port 443
Test-NetConnection cdn.buenosaires.gob.ar -Port 443
```

Si alguno falla, no cambiar DNS ni desactivar el firewall como solución automática: probar otra conexión de confianza o revisar proxy/firewall de la red.

## 1. Consultar recursos sin descargar

```powershell
.\.venv\Scripts\python.exe scripts/fetch_badata_resources.py --dry-run
```

Por defecto se consultan cuatro recursos específicos:
- Calles, GeoJSON, ID `2941f731-0a2e-4391-b8c9-a2912a80c081`.
- Manzanas catastrales, GeoJSON, ID `78a97854-6930-4d1c-b345-deb43168d88d`.
- Espacios verdes públicos, GeoJSON, ID `2a9af960-02a3-44bb-b57e-0a8295f6e0e2`.
- Barrios oficiales, GeoJSON, ID `1c3d185b-fdc9-474b-b41b-9bd960a3806e`.

La selección evita descargar indiscriminadamente versiones SHP, XLSX, datos privados o recursos históricos no necesarios. Los IDs se contrastan con los metadatos actuales de CKAN en cada ejecución.

## 2. Descargar

```powershell
.\.venv\Scripts\python.exe scripts/fetch_badata_resources.py
```

Los originales se guardan en `GIS/WorkingData/BAData/`, excluida de Git. Cada descarga genera un manifiesto con dataset/resource IDs, URL, formato, licencia de dataset y recurso por separado, fecha de modificación, tamaño y SHA-256. Los archivos existentes no se sobrescriben.

El límite predeterminado es 700 MB por archivo. No aumentarlo sin revisar tamaño y licencia. Las parcelas catastrales grandes no forman parte del piloto inicial.

Para consultar datasets adicionales, pasar el slug/ID con `--dataset` y `--all-resources` solo si se revisaron previamente los recursos que se descargarán.

## 3. Preparar Palermo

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

## 4. Crear el proyecto QGIS

Abrir QGIS Desktop, abrir la Consola Python y ejecutar desde la raíz del repositorio:

```python
import os
os.chdir(r"RUTA/AL/CLON/GTBA")
exec(open("scripts/create_palermo_qgis_project.py", encoding="utf-8").read())
```

El script carga las capas del GeoPackage, aplica simbología básica y guarda `GTBA_Palermo_actual.qgz` en la carpeta de trabajo local. No se versiona el proyecto con rutas locales ni los datos descargados.

## 5. Exportar geometría local para Unreal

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

## 6. Validación GIS obligatoria

La salida del proceso es una preparación técnica, no una validación histórica ni una aprobación automática. En QGIS revisar:
- CRS de origen y de destino.
- Número de entidades antes y después del recorte.
- Tipo de geometría y entidades multipartes.
- Geometrías inválidas o vacías.
- Extensión geográfica y superposición visual.
- Coincidencia con referencias oficiales independientes.
- Atribución y permiso de uso comercial del recurso concreto.

No exportar a Unreal hasta revisar estas comprobaciones y fijar un punto de origen real medido en el proyecto.

## 7. Fuentes y licencias

- Portal: https://data.buenosaires.gob.ar/
- API CKAN: https://data.buenosaires.gob.ar/api/3/action/
- Documentación API: https://datosabiertos-apis.buenosaires.gob.ar/BA_Root/Documentacion?schema_name=ba_data
- Contacto: datosabiertos@buenosaires.gob.ar

Los recursos de calles y manzanas consultados declaran CC-BY-4.0 a nivel de recurso. Barrios publica CC-BY-2.5-AR a nivel de conjunto. Espacios verdes públicos muestra CC-BY-2.5-AR en el conjunto y `cc-by` en metadatos del recurso; confirmar la versión exacta con el responsable antes de redistribuir derivados. Mantener atribución y URL de fuente.

## Estado de esta sesión

El entorno de ejecución no pudo resolver DNS de BA Data ni del CDN. Por ello no se descargaron datos reales ni se generó un GeoPackage/QGIS real en esta sesión. Los scripts, dependencias y pruebas se incorporan al repositorio; la ejecución local con conexión queda pendiente.
