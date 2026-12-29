# Plan piloto GIS — Palermo (GTBA)

**Estado:** pipeline automatizado incorporado; ejecución con datos reales pendiente.  
**Presupuesto:** ARS 0; fuentes y herramientas gratuitas.  
**Objetivo:** preparar una base geográfica actual, verificable y trazable como soporte de una futura reconstrucción de Buenos Aires durante la década de 1970, sin confundir fechas ni épocas.

## 1. Alcance

El área de trabajo inicial es el barrio administrativo actual de Palermo, usado como AOI reproducible. La zona jugable prioritaria dentro del barrio será Planetario – Rosedal – lagos – Av. del Libertador – Hipódromo; la extensión posterior contempla Costanera Norte.

El polígono administrativo actual no demuestra los límites históricos del barrio durante la década de 1970. La delimitación fina del sector jugable deberá ajustarse con aerofotografía, planos y puntos de control.

## 2. Recursos oficiales identificados

| Capa | Recurso | Licencia publicada | Función | Estado |
|---|---|---|---|---|
| Calles | [Callejero GeoJSON](https://data.buenosaires.gob.ar/dataset/calles/resource/2941f731-0a2e-4391-b8c9-a2912a80c081) | CC-BY-4.0 a nivel de recurso | Red vial actual | Descarga pendiente |
| Manzanas | [Manzanas Catastrales GeoJSON](https://data.buenosaires.gob.ar/dataset/juqdkmgo-138/resource/78a97854-6930-4d1c-b345-deb43168d88d) | CC-BY-4.0 a nivel de recurso | Tejido urbano actual | Descarga pendiente |
| Espacios verdes públicos | [GeoJSON](https://data.buenosaires.gob.ar/dataset/espacios-verdes/resource/2a9af960-02a3-44bb-b57e-0a8295f6e0e2) | Dataset CC-BY-2.5-AR; recurso `cc-by`, versión exacta a confirmar | Parques, plazas y espacios verdes | Descarga/licencia pendiente |
| Barrios | [Barrios GeoJSON](https://data.buenosaires.gob.ar/dataset/barrios/resource/1c3d185b-fdc9-474b-b41b-9bd960a3806e) | CC-BY-2.5-AR a nivel de dataset | AOI administrativo actual | Descarga pendiente |
| Fotogrametría 1978 | [GCBA Fotogrametría Digital](https://buenosaires.gob.ar/gcaba_historico/herramientas-para-la-generacion-de-datos-territoriales/fotogrametria-digital) | Derechos del producto 1978 por confirmar | Evidencia histórica | Pendiente |
| OSM | [OpenStreetMap](https://www.openstreetmap.org/copyright) | ODbL 1.0 | Contraste actual complementario | Opcional |

Las licencias se registran por dataset y por recurso. No se presume que la licencia de la ficha general cubra de la misma manera a todos los recursos o derivados.

## 3. Automatización incorporada

- `scripts/fetch_badata_resources.py`: descarga solo los cuatro resource IDs seleccionados; conserva URL, tamaño, SHA-256 y licencias de dataset/recurso.
- `scripts/prepare_palermo_gis.py`: valida presencia de archivos, CRS y geometrías; selecciona el polígono Palermo; reproyecta a EPSG:32721 y recorta calles, manzanas y espacios verdes.
- `scripts/create_palermo_qgis_project.py`: crea un proyecto QGIS con simbología básica desde el GeoPackage.
- `scripts/export_unreal_local.py`: genera coordenadas locales en metros, pero exige coordenadas de origen medidas explícitamente en QGIS.
- `requirements-gis.txt`: dependencias libres para procesamiento local.
- `tests/`: pruebas offline de utilidades y procesamiento sintético.

Los resultados se guardan en `GIS/WorkingData/`, ignorado por Git. No se suben datos voluminosos al repositorio.

## 4. Ejecución local

Desde la raíz del repositorio:

```bash
python scripts/fetch_badata_resources.py --dry-run
python scripts/fetch_badata_resources.py
python -m pip install -r requirements-gis.txt
python scripts/prepare_palermo_gis.py
```

Después abrir QGIS y ejecutar `scripts/create_palermo_qgis_project.py` desde su Consola Python. Las instrucciones completas están en [Descarga, procesamiento y exportación](descarga-badata-gis.md).

## 5. CRS y exportación

CRS métrico preliminar: EPSG:32721 (WGS 84 / UTM 21S), apropiado para mediciones locales en CABA. Se debe verificar que cada fuente se interprete correctamente antes de transformar.

El origen Unreal no está fijado. Se seleccionará un punto físico identificable y se medirán coordenadas Este/Norte en QGIS. El exportador:
- comprueba que el origen esté dentro del AOI;
- produce metros relativos al origen;
- usa X=Este, Y=Norte, Z=0;
- documenta la conversión de 1 metro GIS a 100 centímetros Unreal.

El JSON resultante es un formato intermedio; no constituye por sí solo una malla ni una importación nativa terminada en Unreal. Se requiere una prueba de integración posterior.

## 6. Separación temporal

Mantener categorías distintas:
- `current_*`: cartografía actual.
- `historical_confirmed`: elementos corroborados por fuentes de época.
- `historical_hypothesis`: elementos plausibles aún no verificados.
- `game_design`: decisiones artísticas o de jugabilidad.

No proyectar calles, manzanas, lagos, costas, edificios o infraestructura actual sobre la década de 1970 sin contrastar fuentes fechadas para cada sector.

## 7. Criterios de aceptación

El piloto GIS solo será VERDE cuando:
1. Los cuatro archivos originales se descarguen y sus checksums queden registrados.
2. Licencias y atribuciones de cada recurso estén verificadas para el uso previsto.
3. CRS, extensión, campos, geometrías y cantidad de entidades estén documentados.
4. El GeoPackage se abra correctamente en QGIS.
5. El recorte de Palermo se revise visualmente y no tenga errores topológicos relevantes.
6. Se establezcan puntos de control independientes y se mida error residual.
7. La geometría local se importe mediante un flujo reproducible en Unreal y coincida con QGIS dentro de una tolerancia definida.
8. Las capas históricas estén separadas de las actuales y sustentadas por fuentes de época.

## 8. Bloqueos actuales

- La sesión de ejecución no pudo resolver DNS de BA Data ni de su CDN; no se descargaron datos reales.
- No existe todavía GeoPackage ni proyecto QGIS generado con datos reales.
- No se midió origen Unreal ni error residual.
- No se ha comprobado el uso comercial/redistribución del recurso de espacios verdes.
- La cobertura y licencia de los mosaicos aerofotográficos históricos siguen pendientes.
- No hay proyecto Unreal compilable.

**Estado global: PENDIENTE.** Los scripts y procedimientos están versionados, pero no equivalen a una ejecución con datos reales.
