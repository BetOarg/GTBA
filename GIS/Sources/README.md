# Registro de fuentes GIS

Registro de fuentes gratuitas revisadas el 22-12-2026. Los datos binarios se descargan localmente y no se agregan al repositorio sin revisar tamaño, licencia y necesidad.

| ID | Recurso exacto | Ficha/recurso | Formato | Licencia publicada | Uso en el piloto | Estado |
|---|---|---|---|---|---|---|
| BA-CALLES | Callejero (GeoJSON), resource `2941f731-0a2e-4391-b8c9-a2912a80c081` | https://data.buenosaires.gob.ar/dataset/calles/resource/2941f731-0a2e-4391-b8c9-a2912a80c081 | GeoJSON | Recurso: CC-BY-4.0 | Ejes viales actuales; no representa 1978 | Ficha y metadatos revisados; descarga pendiente |
| BA-MANZANAS | Manzanas Catastrales (GeoJSON), resource `78a97854-6930-4d1c-b345-deb43168d88d` | https://data.buenosaires.gob.ar/dataset/juqdkmgo-138/resource/78a97854-6930-4d1c-b345-deb43168d88d | GeoJSON | Recurso: CC-BY-4.0; revisar ficha vigente | Geometría de manzanas actual | Ficha y metadatos revisados; descarga pendiente |
| BA-VERDES-PUB | Espacios Verdes Públicos (GeoJSON), resource `2a9af960-02a3-44bb-b57e-0a8295f6e0e2` | https://data.buenosaires.gob.ar/dataset/espacios-verdes/resource/2a9af960-02a3-44bb-b57e-0a8295f6e0e2 | GeoJSON | Dataset: CC-BY-2.5-AR; resource metadata reporta `cc-by`, confirmar versión | Parques, plazas, lagos y espacios verdes actuales | Ficha y recurso identificados; descarga/licencia específica pendiente |
| BA-BARRIOS | Barrios (GeoJSON), resource `1c3d185b-fdc9-474b-b41b-9bd960a3806e` | https://data.buenosaires.gob.ar/dataset/barrios/resource/1c3d185b-fdc9-474b-b41b-9bd960a3806e | GeoJSON | Dataset: CC-BY-2.5-AR | Límite administrativo actual de Palermo para AOI inicial | Ficha y recurso revisados; descarga pendiente |
| BA-PARCELAS | Parcelas catastrales | https://data.buenosaires.gob.ar/dataset/juqdkmgo-156/resource/8d8ffe66-9eb9-4f12-8f23-e1586a2d888d | GeoJSON | Revisar licencia del recurso | No requerido para el primer piloto | Vista previa HTTP 503; descarga pendiente; no incluir |
| GCBA-PALERMO-MAPA | Mapa oficial Palermo | https://buenosaires.gob.ar/sites/default/files/2024-01/A3_Palermo_0.pdf | PDF | Verificar condiciones del documento | Referencia visual, base cartográfica 1997 y actualización | No es cartografía de 1978 |
| GCBA-AERO-1978 | Fotogrametría histórica | https://buenosaires.gob.ar/gcaba_historico/herramientas-para-la-generacion-de-datos-territoriales/fotogrametria-digital | Mosaicos/imagen | Derechos por producto no confirmados | Referencia histórica futura | Existencia de mosaicos 1978 confirmada; cobertura/licencia pendientes |
| OSM-CABA | OpenStreetMap | https://www.openstreetmap.org/copyright | Datos vectoriales | ODbL 1.0 | Fuente alternativa/contraste, no fuente principal del estado histórico | Usar con atribución y obligaciones ODbL |

## Descarga predeterminada

`scripts/fetch_badata_resources.py` descarga solo los cuatro recursos identificados por ID, no todos los archivos de cada dataset. El manifiesto conserva licencia del dataset y licencia declarada en el recurso por separado. Si una licencia del recurso no es explícita o contradice la ficha general, no asumir permisos: revisar antes de distribuir.

## Metadatos obligatorios por descarga

- ID de dataset y resource ID.
- Nombre original del recurso.
- URL de ficha y URL final de descarga.
- Fecha/hora de descarga.
- Licencia del dataset y del recurso por separado.
- Tamaño, formato y SHA-256.
- CRS declarado y método de verificación.
- Cobertura geográfica, escala/resolución si aplica.
- Transformaciones, recortes, correcciones y versión de software.
- Uso permitido: consulta, modificación, distribución y uso comercial.
- Responsable de validación y estado.

No completar valores por inferencia. Si el portal no informa CRS o licencia del archivo, registrar "no informado / por confirmar".
