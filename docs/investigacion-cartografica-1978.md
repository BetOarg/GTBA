# Investigación cartográfica y aerofotográfica histórica — Buenos Aires, década de 1970

**Proyecto:** GTBA  
**Última verificación:** 22-12-2026  
**Estado:** investigación documental avanzada; la validación geométrica y los permisos de uso del material de 1978 siguen pendientes.

## Conclusión ejecutiva

El GCBA confirma que conserva mosaicos aerofotográficos históricos, incluido **1978**, elaborados mediante georreferenciación de fotogramas. También ofrece fotos y mosaicos georreferenciados históricos en soporte digital o papel mediante un trámite oficial.

Esto confirma que la fuente existe, pero no demuestra por sí solo que cada sector del corredor esté cubierto por el mosaico 1978 ni que el archivo pueda redistribuirse comercialmente dentro de un videojuego. La cobertura por año, los metadatos técnicos y los derechos específicos del producto 1978 deben ser confirmados por escrito.

Se identificó además un dataset público de **tiles de fotografía aérea de 2017** cuya ficha indica licencia **CC-BY-2.5-AR**. Es útil como referencia contemporánea y para probar el pipeline GIS, pero no representa la ciudad de 1978 y no debe confundirse con el mosaico histórico.

## 1. Existencia y cobertura de fotografías aéreas de 1978

**Resultado: EXISTENCIA CONFIRMADA; COBERTURA POR SECTOR PENDIENTE.**

- La página oficial de Fotogrametría Digital del GCBA enumera mosaicos elaborados con fotogramas de vuelos de 1929, 1937, 1940, 1965, **1978**, 1989, 1997 y 2002. En otro apartado enumera años históricos adicionales; se debe solicitar el índice del producto concreto para resolver las diferencias de inventario.
- El trámite oficial indica que se suministran fotos y mosaicos georreferenciados históricos con cobertura de toda la Ciudad, desde 1929 hasta 2017. Esa descripción general no acredita que cada año tenga cobertura completa en todos los sectores.
- No se obtuvo el índice de fotogramas ni una hoja de cobertura del vuelo de 1978 para San Telmo, Microcentro, Retiro, Recoleta, Palermo, Costanera Norte, Belgrano y Núñez.
- El producto puede solicitarse en soporte digital o papel mediante Información Territorial Georreferenciada.

**Acción necesaria:** pedir al área responsable el índice de mosaicos/fotogramas de 1978, cobertura por polígono, sectores sin datos y muestra de metadatos antes de contratar el material.

## 2. Servicios de mapas y esquemas XYZ/TMS

**Resultado: SERVICIO PÚBLICO 2017 IDENTIFICADO; SERVICIO 1978 NO VERIFICADO.**

- El catálogo de APIs del GCBA enumera tiles del Mapa BA y tiles de fotografía aérea tomada en 2017.
- El dataset “Tiles Fotografía Aérea” de Buenos Aires Data identifica un servicio de tiles de 2017 y declara licencia CC-BY-2.5-AR.
- La ficha pública consultada no acredita un servicio XYZ/TMS del mosaico histórico 1978.
- No se debe construir una URL de tiles por conjetura ni extraer tiles de una interfaz visual sin verificar condiciones técnicas y de licencia.

**Decisión técnica:** el servicio de 2017 puede servir para pruebas de visualización, georreferenciación comparativa y control del pipeline. Para reconstruir la década se necesitan productos históricos fechados de distintos años o fuentes argentinas independientes; el producto de 1978 es solo una de esas referencias.

## 3. Institución, URL, fecha, CRS, resolución, precio y licencia

**Resultado: METADATOS PARCIALES; LICENCIA DEL MOSAICO 1978 PENDIENTE.**

| Fuente | Cobertura/fecha | CRS y resolución | Licencia, precio y límites |
|---|---|---|---|
| GCBA — Fotogrametría Digital | Mosaicos históricos, incluido 1978 | La página pública no detalla CRS, GSD, escala ni precisión del mosaico 1978 | Solicitar ficha técnica y condiciones del producto concreto |
| GCBA — Información Territorial Georreferenciada | Fotos y mosaicos históricos ofrecidos para la Ciudad, 1929–2017 | No publica en la ficha del trámite el CRS ni resolución del producto 1978 | Trámite con costo; al 22-12-2026 la página mostraba $70 por m² de mosaico y $41.360 por fotograma. Verificar tarifa al iniciar el expediente |
| Buenos Aires Data — Tiles Fotografía Aérea | Fotografía aérea 2017 | La ficha de dataset no especifica aquí el CRS/GSD; consultar documentación del recurso | Licencia declarada CC-BY-2.5-AR. Atribuir fuente y modificaciones conforme a la licencia |
| GCBA — APIs | Tiles del mapa y fotografía aérea 2017 | La documentación de APIs no acredita un servicio 1978 | No sustituye el producto histórico |
| AGN — Cartografía Histórica Argentina | Selección de mapas desde mediados del siglo XVIII hasta 1979; incluye piezas de Buenos Aires de otros años | Cada mapa requiere inspección individual | La colección es un recurso documental; verificar derechos y condiciones de reproducción de cada pieza |
| DiFilm — filmación aérea 1978 | Referencia audiovisual de sectores de Buenos Aires | No es ortofoto ni cartografía georreferenciada | Material protegido; no reutilizar fotogramas, metraje ni audio sin autorización |

**Aclaración importante sobre licencias:** la licencia CC-BY-2.5-AR corresponde al dataset público de tiles de fotografía aérea 2017; no se debe extender automáticamente al mosaico histórico 1978 solicitado por trámite. Tampoco se afirma aquí que todos los datos de USIG tengan una prohibición comercial uniforme: cada dataset y producto debe revisarse por separado. Hasta recibir condiciones escritas del mosaico 1978, su reutilización comercial y redistribución dentro del juego se consideran **no autorizadas/no verificadas**.

**Metadatos obligatorios para aceptar el mosaico 1978:**
- Institución, custodio e identificador del vuelo/fotograma.
- Fecha de captura, escala y tamaño de píxel/GSD.
- CRS, datum, unidades y parámetros de georreferenciación.
- Método de ortorrectificación y precisión/residuales.
- Cobertura geográfica, huecos y solapes.
- Formato, dimensiones y checksum del archivo.
- Licencia y permisos explícitos para modificación, uso comercial y redistribución dentro de un videojuego, además de atribución requerida.

## 4. Cambios históricos de costa, calles, parques y edificios

**Resultado: MÉTODO Y FUENTES DEFINIDOS; ANÁLISIS COMPARATIVO PENDIENTE.**

Fuentes a cruzar:
- Mosaico 1978 del GCBA, sujeto a obtención y permiso.
- Planos y mapas fechados del AGN y otros archivos públicos.
- Fotografías fechadas y documentos institucionales.
- Capas actuales de GCBA/USIG y OSM solo como referencia contemporánea.

La comparación debe separar:
1. Línea de ribera, rellenos y modificaciones de Costanera Norte.
2. Apertura, cierre o modificación de calles y avenidas.
3. Trazado de parques, lagos, Rosedal y espacios verdes.
4. Huella y altura aproximada de edificios.
5. Ferrocarriles, estaciones, pasos y grandes infraestructuras.
6. Aeroparque, Ciudad Universitaria y relación con la costa.

No se atribuirán cambios concretos a 1978 sin una fuente fechada que los respalde. La página del AGN confirma que su selección de cartografía incluye documentos desde mediados del siglo XVIII hasta 1979 y que los mapas son construcciones históricas con contexto y limitaciones propios.

## 5. Comparación con cartografía actual

**Resultado: PROTOCOLO DEFINIDO; SUPERPOSICIÓN AÚN NO EJECUTADA.**

- Registrar fecha de descarga, fuente, licencia y CRS de cada capa actual.
- Mantener cada dataset en su CRS original y documentar las transformaciones.
- Usar la cartografía actual para identificar referencias persistentes y contrastar geometría, nunca para inferir automáticamente el estado de 1978.
- Crear capas históricas propias, con procedencia y nivel de confianza por entidad.
- Separar evidencia confirmada, probable, hipótesis y decisiones artísticas.

## 6. Sector piloto y puntos de control

**Resultado: PROPUESTA PRELIMINAR; COORDENADAS Y ERROR PENDIENTES.**

**Sector propuesto:** Palermo — Planetario, Rosedal, lagos y Avenida del Libertador. Es un piloto acotado con espacios abiertos y referencias urbanas reconocibles. Su selección definitiva depende de confirmar cobertura del vuelo 1978 y disponibilidad de controles estables.

**Candidatos a puntos de control (todavía no validados):**
1. Centro o punto estructural estable del Planetario Galileo Galilei.
2. Intersección de Avenida del Libertador con una avenida transversal identificable en el plano de 1978.
3. Puente o cruce estable de los lagos de Palermo.
4. Elemento estructural persistente del Rosedal.
5. Esquina o edificio cuya permanencia entre 1978 y la actualidad pueda demostrarse.

Para cada control se registrará: coordenada observada, CRS y datum, fuente histórica, fuente actual, método de correspondencia, error residual y precisión estimada. No asignar coordenadas definitivas antes de inspeccionar los datos fuente.

## Pipeline GIS → Unreal

1. Descargar solo datos cuya licencia permita el uso previsto.
2. Preservar originales, checksums y metadatos.
3. Procesar en QGIS u otra herramienta libre, guardando proyectos y operaciones reproducibles.
4. Mantener CRS original y documentar transformaciones.
5. Transformar a coordenadas métricas locales antes de importar a Unreal; nunca usar grados como unidades del mundo 3D.
6. Definir origen local, orientación, escala, unidades y puntos de control del mundo.
7. Exportar geometría propia y assets derivados únicamente cuando los derechos de las fuentes lo permitan.
8. Mantener separados los insumos de referencia que no puedan redistribuirse.

## Fuentes verificadas

1. **GCBA — Fotogrametría Digital:** https://buenosaires.gob.ar/gcaba_historico/herramientas-para-la-generacion-de-datos-territoriales/fotogrametria-digital  
   Confirma mosaicos históricos, incluido 1978, y explica productos fotogramétricos.
2. **GCBA — Información Territorial Georreferenciada:** https://buenosaires.gob.ar/tramites/informacion-territorial-georreferenciada  
   Describe el trámite, formatos de suministro, cobertura histórica general, costos publicados y contacto responsable.
3. **GCBA — APIs:** https://buenosaires.gob.ar/innovacionytransformaciondigital/datos-abiertos-de-buenos-aires/apis  
   Enumera tiles de Mapa BA y fotografía aérea 2017.
4. **Buenos Aires Data — Tiles Fotografía Aérea:** https://data.buenosaires.gob.ar/ne/dataset/tiles-fotografia-aerea  
   Dataset de tiles 2017, licencia declarada CC-BY-2.5-AR.
5. **AGN — Cartografía Histórica Argentina:** https://www.argentina.gob.ar/interior/archivo-general/cartografia-historica  
   Selección documental histórica; incluye mapas de Buenos Aires y piezas hasta 1979.
6. **AGN — Consulta de documentación en sala:** https://www.argentina.gob.ar/interior/archivo-general/consulta-de-documentacion-en-sala  
   Procedimiento de consulta de documentos públicos y audiovisuales.
7. **DiFilm — Tomas aéreas de Buenos Aires 1978:** https://www.youtube.com/watch?v=cvUIdehOLqI  
   Referencia audiovisual; no es insumo geoespacial ni recurso reutilizable sin licencia.

## Solicitud pendiente al GCBA

Organismo: Dirección General de Antropología Urbana (DGAUR).  
Correo: dgaur@buenosaires.gob.ar  
Teléfono: 5030-9100/9400.

Solicitar:
- Índice de fotogramas y mosaicos de 1978.
- Cobertura exacta para el corredor San Telmo–Núñez y los sectores de interés.
- Sectores faltantes, escala, resolución/GSD, CRS/datum, precisión y formato.
- Precio final, procedimiento y muestra de archivo/metadatos.
- Existencia de servicio de tiles o descarga pública para 1978.
- Texto de licencia y autorización explícita para modificar, usar comercialmente e incluir/redistribuir datos o derivados dentro de un videojuego para PC.
- Requisitos de atribución y restricciones de publicación.

No se solicitará ni comprará el mosaico completo hasta recibir respuesta técnica y de derechos.



## Muestras aéreas históricas reutilizables localizadas

Se identificaron imágenes individuales procedentes del sitio del GCBA y publicadas en Wikimedia Commons bajo **CC BY 2.5 Argentina**, según las fichas individuales. Son referencias puntuales, no sustituyen el mosaico georreferenciado completo y no permiten inferir cobertura del corredor.

| Imagen | Sector/objeto | Dimensiones publicadas | Licencia declarada en Commons | Uso en GTBA |
|---|---|---:|---|---|
| [Pasaje Seaver y Plaza Tedín vistos desde el aire (1978)](https://commons.wikimedia.org/wiki/File:Pasaje_Seaver_y_Plaza_Ted%C3%ADn_vistos_desde_el_aire_(1978).png) | Retiro | 2164 × 2025 px | CC BY 2.5 AR | Referencia visual y morfológica local; verificar correspondencia y escala antes de georreferenciar |
| [Empalme Norte (1978)](https://commons.wikimedia.org/wiki/File:Empalme_Norte_(1978).png) | Infraestructura ferroviaria/portuaria en Retiro | 287 × 594 px | CC BY 2.5 AR | Referencia de infraestructura ferroviaria; resolución limitada |
| [Estación Villa Luro (1978)](https://commons.wikimedia.org/wiki/File:Estaci%C3%B3n_Villa_Luro_(1978).png) | Villa Luro, fuera del corredor piloto | 904 × 540 px | CC BY 2.5 AR | Evidencia de que hay otras vistas aéreas puntuales; no aporta cobertura al piloto Palermo |

**Atribución recomendada para las dos primeras:** “Gobierno de la Ciudad Autónoma de Buenos Aires, imagen aérea de 1978, vía Wikimedia Commons, CC BY 2.5 AR”, con enlace a la ficha y a la licencia; indicar toda modificación o georreferenciación derivada. La licencia indicada por Commons debe conservarse junto con una copia de la ficha y fecha de consulta. No asumir que una imagen individual equivale a licencia de todo el mosaico de origen.

La imagen de Pasaje Seaver/Plaza Tedín documenta una zona concreta de Retiro y ofrece un recurso reutilizable con atribución. No cubre Palermo, San Telmo ni el corredor completo. Por eso no cambia el estado de cobertura general del mosaico 1978.

## Evidencia complementaria para comparación temporal

- El catálogo de AGN publica una selección de mapas históricos que llega hasta 1979 e incluye piezas de Buenos Aires de otras fechas; es útil como contexto, no como plano completo de 1978.
- Un estudio del Instituto de Estadística y Censos de la Ciudad documenta el hallazgo de planos de distritos escolares y fracciones censales de Capital Federal para el Censo 1970, con nombres de calles y numeración de manzanas. Es un posible insumo para reconstrucción del tejido urbano previo a 1978, sujeto a obtener el documento y verificar su uso.
- El Mapa Oficial de CABA de 2009 informa que la versión anterior databa de 1970; es una pista de búsqueda para obtener y comparar la cartografía oficial de 1970, pero no se ha localizado aún un archivo digital verificable de esa edición anterior.

## Estado final de la investigación

| Punto | Estado |
|---|---|
| 1. Existencia de mosaicos 1978 | **VERDE** — existencia documentada; cobertura detallada pendiente |
| 2. Servicios XYZ/TMS | **PARCIAL** — tiles 2017 identificados; endpoint 1978 no verificado |
| 3. Metadatos y licencias | **PARCIAL** — licencia 2017 identificada; derechos/metadatos 1978 pendientes |
| 4. Cambios históricos | **PENDIENTE** — requiere fuentes 1978 y comparación |
| 5. Comparación con cartografía actual | **PENDIENTE DE EJECUCIÓN** — protocolo definido |
| 6. Sector piloto y controles | **PARCIAL** — sector propuesto; controles sin coordenadas validadas |

La investigación comparativa no debe cerrarse mientras los puntos 4 y 5 no tengan evidencia cartográfica suficiente y los permisos de cada mosaico o fotografía histórica utilizada no estén claros. Si la autorización no se obtiene, se deberá construir la geometría con fuentes alternativas de licencia compatible y documentar las incertidumbres.
