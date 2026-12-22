# Investigación cartográfica y aerofotográfica — Buenos Aires 1978

**Proyecto:** GTBA  
**Fecha de consulta:** 22-12-2026  
**Estado:** investigación preliminar; no habilita todavía la incorporación de imágenes al juego.

## Resultado ejecutivo

La fuente prioritaria es la **Subsecretaría de Planeamiento / área de información territorial del GCBA**. La Ciudad declara conservar mosaicos aerofotográficos georreferenciados de 1978, además de otros vuelos históricos. El material puede solicitarse en soporte digital mediante el trámite de Información Territorial Georreferenciada.

Hay dos límites importantes:

1. La disponibilidad del mosaico no implica que exista un servicio público de tiles históricos ni que el archivo pueda descargarse libremente.
2. Las condiciones específicas publicadas por la USIG para la información geográfica indican uso personal e intransferible y prohíben el aprovechamiento o explotación comercial. Esto entra en conflicto con la necesidad de distribuir un videojuego; por prudencia, no se copiará, transformará ni empaquetará ese material sin autorización escrita que cubra expresamente el uso comercial y la redistribución dentro de un videojuego.

No se encontró en la documentación pública consultada un endpoint XYZ/TMS para el mosaico de 1978. La API del GCBA enumera tiles del mapa y fotografía aérea de 2017, no un servicio histórico de 1978.

## 1. Localizar mosaicos/fotografías aéreas de 1978 y comprobar cobertura

**Resultado: PARCIALMENTE CONFIRMADO.**

- El GCBA informa que conserva mosaicos georreferenciados de vuelos de 1929, 1937, 1940, 1965, **1978**, 1989, 1997 y 2002.
- El trámite oficial indica que se suministran fotos y mosaicos históricos desde 1929 hasta 2017.
- La documentación tarifaria consultada advierte que algunos años históricos —incluido 1978— tienen imágenes faltantes en ciertos sectores. Por lo tanto, no se puede afirmar cobertura completa del corredor San Telmo–Núñez.
- El trámite ofrece suministro digital o papel. No es una descarga abierta inmediata.

**Pendiente para cerrar:** solicitar al GCBA un índice de fotogramas/mosaicos del vuelo 1978 que cubra los sectores del juego, con límites, huecos, escala, resolución, sistema de referencia y presupuesto.

## 2. Verificar servicios de mapas, formatos y esquemas XYZ/TMS

**Resultado: PARCIALMENTE CONFIRMADO.**

- La USIG publica capas geográficas descargables y una API de mapa.
- La página de APIs del GCBA identifica tiles del Mapa Interactivo y tiles de fotografía aérea de **2017**.
- No se encontró documentación pública que identifique un endpoint XYZ o TMS para el mosaico histórico de 1978.
- No se debe construir una URL de tiles por conjetura ni usar un endpoint de visualización como fuente de assets para Unreal.

**Decisión técnica:** tratar el mosaico de 1978 como un posible insumo de referencia sujeto a solicitud y autorización. Para producción, preferir vectores y geometrías reconstruidas a partir de fuentes reutilizables, con exportación GIS controlada a Unreal.

## 3. Registrar institución, URL, fecha, CRS, resolución y licencia

**Resultado: PARCIALMENTE DOCUMENTADO.**

| Fuente | Fecha / cobertura declarada | CRS y resolución | Uso y limitaciones |
|---|---|---|---|
| GCBA — Fotogrametría digital | Mosaicos históricos, incluido 1978 | La página consultada no publica resolución ni CRS específicos del mosaico 1978 | Solicitar ficha técnica y condiciones aplicables al producto |
| GCBA — Información Territorial Georreferenciada | Fotografías y mosaicos históricos 1929–2017 | No detalla en la página el CRS/resolución del producto 1978 | Suministro por trámite; puede tener costo |
| GCBA / USIG — Acceso a información geográfica | Capas actuales de barrios, calles, catastro, espacios verdes y otras | Sistema Gauss-Krüger Buenos Aires; también ofrece CSV con coordenadas WGS84 | Condiciones específicas publicadas: uso personal e intransferible; prohibición de explotación comercial |
| GCBA — APIs | Mapa interactivo y fotografía aérea 2017 | La documentación consultada no acredita un servicio histórico 1978 | No usar como sustituto del vuelo 1978 |
| Archivo General de la Nación — Cartografía histórica | Colección cartográfica desde mediados del siglo XVIII hasta últimas décadas del siglo XX | Cada mapa requiere inspección individual | Útil para contexto histórico; verificar derechos del documento concreto |
| DiFilm — filmación aérea de Buenos Aires | Material audiovisual identificado como 1978 | No es ortofoto ni cartografía georreferenciada | Archivo con copyright declarado; solo referencia visual, no reutilizar metraje o fotogramas sin licencia |

**Regla de licencia:** el pie general de un portal no reemplaza las condiciones específicas del dataset o producto. Ante una contradicción o ambigüedad, aplicar el criterio más restrictivo hasta recibir aclaración escrita del titular.

**Metadatos obligatorios antes de importar cualquier raster:** institución y custodio; identificador de vuelo/fotograma; fecha exacta o rango; escala; tamaño de píxel/GSD; CRS y datum; método de georreferenciación/ortorrectificación; cobertura y huecos; formato; licencia; permiso de modificación; permiso de uso comercial; permiso de redistribución en el juego; atribución exigida.

## 4. Identificar cambios históricos de costa, trazado vial, parques y edificios

**Resultado: PENDIENTE DE COMPARACIÓN CARTOGRÁFICA.**

Fuentes y método:

- Usar el mosaico 1978 —solo si se obtiene con derechos suficientes— como referencia primaria para la morfología visible.
- Usar cartografía histórica del AGN para contexto y evolución territorial, verificando cada plano y su fecha.
- Usar las capas actuales de USIG/GCBA únicamente como comparación contemporánea, nunca como evidencia de que una calle, parque, costa o edificio ya existía en 1978.
- El material audiovisual de DiFilm identificado como filmación aérea de 1978 aporta referencias visuales de sectores como Avenida del Libertador, Bosques de Palermo, Planetario, Plaza de Mayo y Retiro; es material protegido y no sustituye una fuente métrica.

La comparación debe registrar por separado: línea de ribera/rellenos; apertura, cierre o modificación de calles; trazado de parques y lagos; huella de edificios; infraestructura ferroviaria y vial; y cambios de Aeroparque/Costanera Norte. No se completará esta sección con supuestos basados en el mapa actual.

## 5. Comparar fuentes con cartografía actual sin tratarla como evidencia histórica

**Resultado: CRITERIO DEFINIDO; SUPERPOSICIÓN PENDIENTE.**

- Fuente contemporánea: capas USIG/GCBA y OSM, con fecha de descarga y licencia registradas.
- Fuente histórica: mosaico 1978 y planos/fuentes fechadas, una vez obtenidos y verificados.
- La comparación se hará en GIS, manteniendo cada fuente en su CRS original y registrando las transformaciones.
- El proyecto conservará geometría histórica reconstruida como dataset propio, con procedencia por entidad y nivel de confianza.
- No se derivará geometría histórica de OSM actual sin corroboración independiente.

## 6. Proponer un sector piloto y puntos de control geográficos

**Resultado: PROPUESTA PRELIMINAR.**

**Sector piloto propuesto:** Palermo — eje Planetario Galileo Galilei, Rosedal, lagos de Palermo y Avenida del Libertador. Motivos: ofrece una zona acotada con espacios abiertos, elementos urbanos reconocibles y referencias visuales en la filmación aérea de 1978. La elección queda condicionada a que el índice del vuelo confirme cobertura y calidad suficiente.

**Puntos de control candidatos (no son todavía puntos topográficos validados):**

1. Centro del Planetario Galileo Galilei.
2. Intersección del eje de Avenida del Libertador con una avenida transversal identificable en la cartografía de época.
3. Puente o cruce estable del sistema de lagos de Palermo.
4. Punto identificable del Rosedal (preferentemente un elemento estructural persistente).
5. Esquina o edificio histórico cuya permanencia entre 1978 y la actualidad pueda demostrarse.

Para cada punto se deberá registrar coordenada de origen, CRS, coordenada transformada, método de identificación, error residual y fuente. No fijar coordenadas definitivas hasta comprobar la correspondencia entre el elemento de 1978 y el actual.

## Arquitectura GIS → Unreal

- Conservar los datos fuente sin alterarlos y registrar checksums.
- Trabajar en QGIS u otra herramienta GIS libre; documentar versión y operaciones.
- Conservar CRS de origen. La USIG informa uso de Gauss-Krüger Buenos Aires para sus capas y exportación CSV WGS84; no asumir un EPSG concreto para el mosaico histórico sin metadatos.
- Transformar a un sistema métrico local adecuado para el área de trabajo antes de llevar geometría a Unreal. No usar grados de latitud/longitud como unidades del mundo 3D.
- Documentar origen local, orientación, escala, unidades y puntos de control del mundo Unreal.
- Separar datos de referencia no redistribuibles de geometría propia reconstruida y assets con licencia compatible.

## Registro de fuentes consultadas

1. GCBA, Fotogrametría digital: https://buenosaires.gob.ar/gcaba_historico/herramientas-para-la-generacion-de-datos-territoriales/fotogrametria-digital
2. GCBA, Acceso a la Información Geográfica BA: https://buenosaires.gob.ar/gcaba_historico/innovacion/ciudadinteligente/gestiondigital/mapas/acceso-a-la-informacion-geografica
3. GCBA, APIs de datos abiertos: https://buenosaires.gob.ar/gcaba_historico/innovacionytransformaciondigital/datos-abiertos-de-buenos-aires/apis
4. GCBA, Información Territorial Georreferenciada: https://buenosaires.gob.ar/tramites/informacion-territorial-georreferenciada
5. AGN, Cartografía histórica argentina: https://www.argentina.gob.ar/interior/archivo-general/cartografia-historica
6. DiFilm, “Tomas aéreas de la ciudad de Buenos Aires 1978” (referencia audiovisual protegida): https://www.youtube.com/watch?v=cvUIdehOLqI

## Próximas acciones para cerrar la investigación

1. Consultar formalmente al GCBA (DGAUR: dgaur@buenosaires.gob.ar; teléfono 5030-9100/9400) por cobertura exacta del vuelo 1978 en el corredor y condiciones de licencia para uso comercial y redistribución dentro de un videojuego.
2. Solicitar ficha técnica y muestra de metadatos antes de comprar o pedir el mosaico completo.
3. Consultar si existe un índice descargable de fotogramas o un servicio histórico no publicado en la documentación de APIs.
4. Inspeccionar los mapas individuales del AGN que resulten pertinentes y registrar derechos de cada pieza.
5. No cerrar el issue hasta contar con cobertura, metadatos y autorización de uso o hasta documentar una alternativa libre verificable.

## Referencias de consulta

- GCBA, Fotogrametría digital y mosaicos históricos.
- GCBA, Acceso a la Información Geográfica y condiciones de uso.
- GCBA, APIs de datos abiertos.
- GCBA, trámite de Información Territorial Georreferenciada.
- Archivo General de la Nación, Cartografía histórica argentina.
- DiFilm, filmación aérea identificada como 1978.
