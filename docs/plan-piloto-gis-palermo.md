# Plan piloto GIS — Palermo (GTBA)

**Estado:** DISEÑADO / EJECUCIÓN PENDIENTE  
**Presupuesto:** ARS 0 — únicamente herramientas y fuentes gratuitas.  
**Objetivo:** producir una primera zona geográfica verificable para el futuro mapa de Buenos Aires 1978, sin confundir cartografía actual con evidencia histórica.

## 1. Sector piloto

Área conceptual: **Planetario – Rosedal – lagos – Av. del Libertador – Hipódromo**, con conexión hacia la Costanera Norte como siguiente extensión.

La delimitación final debe dibujarse o seleccionarse en QGIS usando referencias geográficas oficiales y quedar guardada como polígono de trabajo. No se fijan coordenadas manuales sin un polígono de referencia validado.

### Por qué Palermo

- Contiene parques, lagos, avenidas, ferrocarril, equipamientos y tejido urbano diverso.
- Permite probar geometría vial, espacios verdes, cuerpos de agua y conexiones.
- Es un sector relevante para la identidad del juego y una buena prueba de importación a Unreal.

## 2. Fuentes iniciales gratuitas

| Capa | Fuente | Licencia/condición | Uso | Estado |
|---|---|---|---|---|
| Ejes de calles | [BA Data — Calles](https://data.buenosaires.gob.ar/dataset/juqdkmgo-30) | CC-BY-2.5-AR declarada en la ficha | Red vial de referencia actual | VERDE para referencia |
| Manzanas | [BA Data — Manzanas](https://data.buenosaires.gob.ar/dataset/manzanas) | CC-BY-2.5-AR declarada | Bloques urbanos actuales | VERDE para referencia |
| Parcelas | [BA Data — Parcelas GeoJSON](https://data.buenosaires.gob.ar/dataset/juqdkmgo-156/resource/8d8ffe66-9eb9-4f12-8f23-e1586a2d888d) | Página institucional; conservar ficha y confirmar metadatos del dataset | Parcelario y volumetría futura | PENDIENTE: descarga falló/503 |
| Espacios verdes | [BA Data — Espacios verdes](https://data.buenosaires.gob.ar/dataset/espacios-verdes) | CC-BY-2.5-AR declarada | Parques y polígonos verdes actuales | VERDE para referencia |
| Plano de Palermo | [GCBA — Mapa de Palermo PDF](https://buenosaires.gob.ar/sites/default/files/2024-01/A3_Palermo_0.pdf) | La cartografía base declara vuelos 1997 y actualización; verificar términos del PDF antes de redistribuir | Orientación, hitos y control visual | AMARILLO |
| Historia aérea | [GCBA — Fotogrametría Digital](https://buenosaires.gob.ar/gcaba_historico/herramientas-para-la-generacion-de-datos-territoriales/fotogrametria-digital) | Condiciones del mosaico 1978 sin confirmar | Corroborar forma y ocupación histórica | PENDIENTE |
| OSM | [OpenStreetMap](https://www.openstreetmap.org/copyright) | ODbL 1.0; atribución y obligaciones sobre bases derivadas | Completar/contrastar geometría actual | AMARILLO |

**Licencia y procedencia:** las páginas de BA Data muestran CC-BY-2.5-AR para los conjuntos citados de calles y manzanas; la página de parcelas indica que el archivo es grande y la vista previa devuelve 503. No se debe extrapolar la licencia de una ficha a datos externos ni a imágenes históricas de otros fondos.

## 3. Descarga y organización

No versionar datasets completos grandes dentro del repositorio Git normal. Mantener:
- manifiestos y metadatos en Git;
- datos de trabajo en carpeta local ignorada por Git;
- archivos pequeños y legalmente redistribuibles en Git LFS solo si hace falta;
- derivados exportables separados de los originales.

Estructura propuesta:

```text
GIS/
  Sources/
    sources.csv
    README.md
  Projects/
    Palermo/
      README.md
      AOI/
      QGIS/
      Exports/
  Processing/
    README.md
  WorkingData/        # local; no versionar por defecto
```

Registrar para cada descarga:
- URL de ficha y URL directa del archivo;
- fecha y hora de descarga;
- licencia y atribución;
- formato y tamaño;
- CRS declarado en metadatos;
- extensión geográfica;
- campos y geometría;
- SHA-256 del archivo original;
- transformaciones realizadas y versión de herramienta.

## 4. Procedimiento QGIS

1. Instalar QGIS desde https://qgis.org/ (software gratuito).
2. Crear proyecto `GTBA_Palermo.qgz`.
3. Configurar idioma y unidades métricas; no asumir el CRS de las fuentes.
4. Cargar primero calles y manzanas desde BA Data. Si un enlace falla, registrar el error y reintentar más tarde; no sustituir silenciosamente por un archivo de procedencia desconocida.
5. Inspeccionar metadatos de cada capa: CRS, extensión, tipo geométrico, cantidad de entidades, campos y geometrías inválidas.
6. Añadir el plano oficial GCBA de Palermo como referencia visual, sin tratarlo como evidencia de 1978: su ficha indica cartografía base elaborada sobre vuelos aerofotogramétricos de 1997 y actualización.
7. Dibujar un polígono de área de interés (AOI) para el piloto. Guardarlo en GeoPackage con identificador y fecha.
8. Recortar calles, manzanas y espacios verdes por el AOI.
9. Corregir geometrías inválidas y documentar cada corrección.
10. Crear capas separadas:
    - `current_roads`: calles actuales;
    - `current_blocks`: manzanas actuales;
    - `current_green_spaces`: espacios verdes actuales;
    - `historical_confirmed`: elementos históricos con evidencia;
    - `historical_hypothesis`: elementos a verificar;
    - `game_design`: decisiones de diseño del mapa.
11. Guardar el proyecto, el AOI y los estilos.
12. Exportar una copia de prueba a GeoPackage/GeoJSON; no exportar a Unreal hasta fijar CRS métrico, origen local y puntos de control.

## 5. Reglas de coordenadas para Unreal

- Conservar el archivo original sin modificar.
- Leer y registrar el CRS de cada fuente; si falta, dejarlo como desconocido hasta determinarlo.
- Transformar las capas a un CRS proyectado métrico adecuado para Buenos Aires.
- Definir un origen local estable mediante un punto de control elegido y documentado.
- Convertir metros GIS a centímetros Unreal con factor 100, una vez definida la convención de ejes.
- Documentar transformación de ejes GIS/Unreal, rotación, escala, origen, puntos de control y error residual.
- No usar latitud/longitud en grados como unidades de geometría 3D.
- No afirmar precisión métrica sin puntos de control y error residual medido.

## 6. Preparación para RoadForge / OpenDRIVE

La primera prueba de Unreal debe limitarse a un bloque o tramo corto:
- importar una red vial local y recortada;
- generar calzadas, veredas y bordillos;
- revisar intersecciones y continuidad;
- inspeccionar elevaciones y cruces;
- comparar el resultado contra QGIS;
- registrar tiempo de importación, cantidad de segmentos y errores.

RoadForge y OpenDRIVE son candidatos, no dependencias aprobadas para el juego hasta compilar y probarlos con una versión de Unreal fijada. No enviar coordenadas ni geometría del proyecto a APIs externas; priorizar procesamiento local.

## 7. Criterios de aceptación del piloto

El piloto solo pasa a VERDE cuando:
- se descargan los archivos originales y se conserva su checksum;
- cada fuente tiene licencia, fecha, CRS y cobertura registrados;
- las geometrías se abren sin errores en QGIS;
- calles, manzanas y espacios verdes quedan recortados al AOI;
- se valida la conectividad de la red vial y se documentan anomalías;
- la separación actual/histórico/hipótesis/diseño está implementada;
- la transformación a coordenadas locales se valida con puntos de control;
- una exportación de prueba llega a Unreal y coincide con QGIS dentro de una tolerancia declarada.

## 8. Bloqueos y pendientes reales

- La descarga directa del callejero no pudo completarse en la sesión de trabajo; la fuente oficial sigue disponible en la ficha de BA Data.
- La vista previa del archivo de parcelas devuelve HTTP 503; no se descargó ni validó su integridad.
- No se ha ejecutado QGIS ni creado un proyecto `.qgz`.
- No se han calculado CRS, AOI, coordenadas de control ni error residual.
- No se ha compilado RoadForge ni OpenDRIVE.
- No existe todavía un proyecto Unreal compilable.

**Estado global: PENDIENTE.** Este documento define el procedimiento y los criterios; no declara la ejecución de los pasos anteriores.

## 9. Fuentes y referencias

- BA Data — Calles: https://data.buenosaires.gob.ar/dataset/juqdkmgo-30
- BA Data — Manzanas: https://data.buenosaires.gob.ar/dataset/manzanas
- BA Data — Parcelas: https://data.buenosaires.gob.ar/dataset/juqdkmgo-156/resource/8d8ffe66-9eb9-4f12-8f23-e1586a2d888d
- BA Data — Espacios verdes: https://data.buenosaires.gob.ar/dataset/espacios-verdes
- GCBA — Plano Palermo: https://buenosaires.gob.ar/sites/default/files/2024-01/A3_Palermo_0.pdf
- GCBA — Fotogrametría: https://buenosaires.gob.ar/gcaba_historico/herramientas-para-la-generacion-de-datos-territoriales/fotogrametria-digital
- QGIS: https://qgis.org/
- OSM Copyright: https://www.openstreetmap.org/copyright
