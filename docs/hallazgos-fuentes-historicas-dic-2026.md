# Hallazgos adicionales — fuentes históricas y cartográficas para GTBA

**Verificación:** 22-12-2026  
**Alcance:** fuentes gratuitas o de consulta pública; no implica permiso general para redistribuir archivos dentro del videojuego.

## Conclusiones nuevas

1. **La cobertura aérea de 1978 tiene faltantes oficiales.** El manual de procedimiento de Fotogrametría del GCBA indica expresamente que los vuelos/fotogramas históricos de 1978 tienen imágenes faltantes en algunos sectores de la Ciudad. Por lo tanto, no debe planificarse el mapa completo suponiendo que existe un mosaico continuo de 1978.
2. **El vuelo de 2009 está documentado como completo.** El mismo manual identifica 1937 y 2009 como coberturas completas. El mosaico 2009 puede ser una referencia geométrica alternativa, pero no representa el estado urbano de 1978.
3. **Existe una fotografía aérea publicada en 1978 de ATC/Canal 7**, en Commons, tomada de la revista *Summa* n.º 127 (agosto de 1978). La ficha declara dominio público en Argentina por vencimiento del plazo fotográfico; la propia ficha advierte una situación distinta para Estados Unidos. Se conserva como referencia visual/documental, no se integra automáticamente al juego global hasta revisar jurisdicciones y derechos.
4. **Hay cartografía oficial mural de 1968** documentada por un repositorio académico de FADU-UBA. Es una fuente cercana al período que merece inspección para calles, trazado y nomenclatura, pero la página no acredita por sí sola una licencia de reutilización comercial.
5. **Los datasets contemporáneos de calles y manzanas siguen siendo útiles** como andamiaje espacial. BA Data muestra licencia CC-BY-2.5-AR y recursos GeoJSON/SHP. No deben etiquetarse como cartografía de 1978.

## Evidencia cartográfica

### GCBA — manual de Fotogrametría

El manual institucional FG-0001, revisión 01, vigente desde 1-10-2023, describe los productos y el procedimiento del área de Fotogrametría.

- El apartado de imágenes históricas enumera vuelos de distintos años.
- La Ley Tarifaria detalla que los archivos de 1978 tienen imágenes faltantes para algunos sectores; los vuelos de 1937 y 2009 se encuentran completos.
- El GCBA genera mosaicos a partir de fotos georreferenciadas y puede generar recortes según el área solicitada.
- La documentación explica que el área de Fotogrametría entrega productos mediante un circuito formal y tarifa aplicable. No es una fuente gratuita garantizada.

Fuente primaria: https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-DIS-MJGGC-DGANU-6-25-ANX-1.pdf

Trámite de información territorial georreferenciada: https://buenosaires.gob.ar/tramites/informacion-territorial-georreferenciada

La ficha del trámite consultada informa un valor de referencia de $60 por m² para mosaicos aéreos. El monto está sujeto a la Ley Tarifaria vigente y puede cambiar; no presupuestar ni contratar. La tarifa y el circuito de pago confirman que no es una descarga gratuita para particulares.

### Fotografía aérea 1978 — ATC / Canal 7

- Ficha: https://commons.wikimedia.org/wiki/File:ATC_Vista_A%C3%A9rea_(1978).jpg
- Original: 1.525 × 578 píxeles.
- Fecha indicada: 1978.
- Fuente indicada: revista *Summa*, n.º 127, agosto de 1978.
- Descripción: vista aérea de Argentina '78 Televisora / ATC, actual TV Pública.
- La ficha de Commons declara dominio público en Argentina por vencimiento del plazo de protección de fotografías; también señala que la situación puede ser distinta en Estados Unidos.

**Uso recomendado:** referencia de arquitectura, volumetría y entorno inmediato del edificio en 1978. No es ortofoto, no tiene georreferenciación acreditada y no cubre el corredor completo. Antes de redistribuirla dentro de una versión internacional del juego, verificar el alcance territorial de los derechos y conservar la ficha, autoría/fuente y fecha de consulta.

### Cartografía de 1968 — plano mural oficial

Repositorio académico FADU-UBA:
https://sites.google.com/fadu.uba.ar/atvp/inicio/sudoeste-de-la-ciudad-de-buenos-aires/cartograf%C3%ADas

La página documenta un “Plano mural oficial. 1968”, atribuido a la Dirección General de Catastro y Vía Pública / Dirección del Catastro y Topografía de la Municipalidad de Buenos Aires.

**Valor para GTBA:** fuente próxima al período para contrastar el trazado vial, nomenclatura y estructura urbana previa a 1978. No reemplaza la fotografía aérea ni acredita por sí sola que todas las calles o configuraciones siguieran iguales diez años después.

**Pendiente:** localizar un archivo digital de resolución suficiente, registrar procedencia completa, inspeccionar el mapa y verificar derechos de reproducción/derivación antes de incorporarlo a los assets.

### Mapa oficial anterior a 2009

La publicación del GCBA sobre el Mapa Oficial 2009 indica que la versión anterior databa de 1970. Es una pista documental importante para localizar la cartografía municipal de 1970, aunque el archivo descargable de esa edición anterior no quedó localizado en esta búsqueda.

Fuente: https://buenosaires.gob.ar/gcaba_historico/archivo-de-publicaciones-2010-al-2016/actualizacion-del-mapa-oficial-1-2-y-3

## Datos GIS actuales — usos y límites

| Recurso | Formato identificado | Licencia publicada | Uso en el proyecto |
|---|---|---|---|
| BA Data — Calles | SHP, GeoJSON, XLSX, CSV | CC-BY-2.5-AR | Ejes y sentidos contemporáneos como base de blockout |
| BA Data — Manzanas | SHP, GeoJSON, XLSX, CSV | Verificar licencia vigente en ficha/recurso antes de redistribuir | Huellas de manzanas actuales como aproximación inicial |
| BA Data — Espacios verdes | GeoJSON, SHP, XLSX y otros | CC-BY-2.5-AR en ficha del dataset | Delimitación actual de parques y plazas, a contrastar históricamente |
| BA Data — Arbolado de espacios verdes | SHP, CSV, XLSX | CC-BY-2.5-AR en ficha | Referencia contemporánea de vegetación; no reconstrucción de arbolado 1978 |

Fuentes:
- Calles: https://data.buenosaires.gob.ar/dataset/calles
- Manzanas: https://data.buenosaires.gob.ar/dataset/manzanas
- Espacios verdes: https://data.buenosaires.gob.ar/dataset/espacios-verdes
- Arbolado en espacios verdes: https://data.buenosaires.gob.ar/dataset/arbolado-espacios-verdes
- USIG / acceso a información geográfica: https://buenosaires.gob.ar/gcaba_historico/innovacion/ciudadinteligente/gestiondigital/mapas/acceso-a-la-informacion-geografica

La licencia se debe confirmar para cada recurso y versión descargada. Una licencia de dataset no debe extenderse automáticamente a fotografías, mosaicos o productos de otra área.

## Datos de producción automotriz — ADEFA 1978

El anuario histórico de ADEFA presenta para 1978:
- Automóviles: **133.416 unidades**.
- Comerciales: **45.744 unidades**.
- Total de ambos grupos: **179.160 unidades**.

Fuente: anuario ADEFA, serie histórica reproducida en el anuario 2024:
https://www.adefa.org.ar/upload/anuarios/anuario2024/04.pdf

Estos valores son producción nacional anual, no parque circulante de Buenos Aires, ventas locales, proporciones por marca ni composición del tránsito porteño. Sirven como contexto industrial y no autorizan a convertir la cifra en porcentajes de spawn.

## Consecuencias para el plan de producción

1. Mantener el corredor completo como objetivo de diseño, pero producir el escenario por sectores.
2. Para Palermo/Libertador, usar calles/manzanas actuales únicamente como estructura aproximada y corregir con mapas/fotos históricas disponibles.
3. No bloquear el proyecto esperando el mosaico 1978: tiene faltantes y el trámite no es gratuito.
4. Buscar primero la cartografía mural 1968 y el mapa oficial 1970, además de fotos fechadas de Palermo, Recoleta, Retiro y Costanera.
5. Guardar cada referencia con año, ubicación, autor/institución, URL, licencia, jurisdicción, resolución, fecha de consulta y uso permitido.
6. En el juego, clasificar cada elemento como **VERIFICADO**, **APROXIMADO**, **ARTÍSTICO** o **PENDIENTE**.
7. No incorporar al build imágenes con derechos territoriales inciertos. La ficha de ATC 1978 es una fuente de investigación, no una aprobación automática de uso internacional.

## Estado de estos hallazgos

- Existencia de vuelos/mosaicos 1978: **VERDE**.
- Cobertura completa 1978: **ROJO** — la documentación oficial confirma faltantes en algunos sectores.
- Mosaico 2009 completo: **VERDE** como referencia temporal alternativa, no histórica para 1978.
- Fotografía aérea ATC 1978: **VERDE** como referencia localizada; **PENDIENTE** para uso en distribución internacional.
- Plano mural oficial 1968: **VERDE** como pista documental; archivo y derechos **PENDIENTES**.
- Plano municipal 1970: existencia histórica indicada; archivo digital **PENDIENTE**.
- Producción automotriz ADEFA 1978: **VERDE** para cifras nacionales agregadas; composición del parque porteño **PENDIENTE**.


## Datos de parque y producción por modelo — ADEFA 1982

Se localizó una fuente más útil que la tabla agregada: el anuario oficial **Industria Automotriz Argentina 1982**, que reproduce series históricas por año, empresa y modelo, y además incluye parque automotor por jurisdicción. Fuente:
https://adefa.org.ar/upload/anuarios/anuarios_old/1982.pdf

### Producción nacional de modelos prioritarios en 1978

Las columnas del cuadro de ADEFA separan 1959–1977, 1978 y años siguientes. Para el año 1978, el anuario informa:

| Modelo / configuración | Producción nacional 1978 |
|---|---:|
| Ford Falcon Sedan/Standard | 5.025 |
| Ford Falcon Taxi | 192 |
| Ford Falcon De Lujo | 7.190 |
| Ford Falcon Ghia | 4.042 |
| Ford Falcon Rural Standard | 725 |
| Ford Falcon Rural De Lujo | 1.241 |
| Peugeot 504 | 15.187 |
| Fiat 128 C | 3.729 |
| Fiat 128 CL | 3.247 |
| Fiat 128 CLF | 1.083 |
| Dodge 1500 | 14.130 |
| Dodge 1500 Rural | 2.335 |
| Mercedes-Benz LO 1114, chasis colectivo | 3.195 |

**Interpretación:** esto respalda que Falcon, Peugeot 504, Fiat 128, Dodge 1500 y LO 1114 son candidatos coherentes para el parque de 1978. También confirma que el Falcon Taxi fue una configuración de producción diferenciada. No demuestra cuántos de esos vehículos circulaban en CABA, qué proporción de los taxis usaba cada modelo, ni el acabado exacto de cada variante. La cifra de producción no se debe convertir directamente en densidad de tráfico.

### Parque registrado en Capital Federal

El mismo anuario, en la sección de parque automotor por jurisdicción, informa para 1978:

- **Automóviles de alquiler — Capital Federal: 28.938 unidades.** La nota del cuadro aclara que estos vehículos están incluidos en la categoría de automóviles; el valor no debe sumarse nuevamente al total de autos.
- **Transporte de pasajeros — Capital Federal: 15.339 unidades.** Es una categoría estadística agregada del parque registrado; no equivale a colectivos urbanos exclusivamente ni permite inferir líneas o carrocerías.
- **Motocicletas y motonetas — Capital Federal: 45.900 unidades.** La cifra contextualiza que las motos también formaban parte del paisaje vial.

Estas series se atribuyen a fuentes estadísticas indicadas por el anuario (INDEC y organismos públicos). Son datos de parque/registro de la jurisdicción, no conteos de tránsito simultáneo en la calle. Antes de usarlos para fijar tasas de aparición, se debe revisar la definición metodológica de cada categoría y su comparabilidad temporal.

### Carrocerías producidas en 1978

La tabla de producción de carrocerías, con fuente INDEC, informa a escala nacional:

- Transporte de carga: 7.318 carrocerías para camiones/acoplados, 476 para camionetas, 880 para furgones y 6.483 de otros tipos; total 15.157.
- Transporte de pasajeros: 613 ómnibus, 1.321 micro-ómnibus/colectivos, 508 rurales y 214 de otros tipos; total 2.656.

Estas cifras no identifican por sí solas fabricante, chasis compatible, ciudad de destino ni librea. Para elegir carrocería del LO 1114 siguen siendo necesarias fotografías fechadas y documentación de carrocera/unidad.

### Lo que no se debe inferir

- No usar la producción nacional para calcular porcentajes de spawn de Palermo.
- No asumir que todos los taxis eran Falcon: 28.938 es el parque de automóviles de alquiler de Capital Federal, mientras que 192 es la producción nacional del Falcon Taxi en 1978.
- No interpretar las 15.339 unidades de transporte de pasajeros como número de colectivos porteños sin desagregación metodológica.
- No elegir una carrocería LO 1114 solo por las estadísticas de chasis.
- No usar estas cifras como distribución exacta de modelos por barrio.

**Aplicación recomendada:** utilizar estas series para priorizar el catálogo, validar que los modelos seleccionados pertenecen al contexto productivo de 1978 y construir hipótesis iniciales claramente etiquetadas. La composición visual definitiva del tráfico requiere registros de flota, fotografías porteñas fechadas y documentación de líneas.


## Archivos visuales históricos complementarios

### Atlas/Archivo — repositorio de imágenes urbanas

https://atlasarchivo.com.ar/?page=archivo

El archivo declara un catálogo de aproximadamente **4.808 contenidos** y permite filtrar por zonas, décadas, temas y medios. La cobertura temática incluye el corredor norte: Núñez, Costanera Norte, Palermo y Bajo Belgrano; también Puerto Nuevo, Retiro, Puerto Madero y otras zonas.

Ejemplos localizados durante la búsqueda:
- **Ciudad Universitaria**, fotografía publicada en *Summa* n.º 19, octubre de 1969: https://atlasarchivo.com.ar/?id=2084&page=archivo
- **Construcción de la Avenida Costanera Norte**, crédito al Archivo General de la Nación: https://atlasarchivo.com.ar/?id=3580&page=archivo
- **Vista aérea de Aeroparque Jorge Newbery**, con referencias al Club de Pescadores, Costanera Norte y Retiro: https://atlasarchivo.com.ar/?id=3682&page=archivo
- **Pista de aterrizaje del Aeroparque**, con crédito al Archivo General de la Nación: https://atlasarchivo.com.ar/?id=3686&page=archivo
- **Palermo**, fotografía con crédito al Archivo General de la Nación, sin fecha identificada en la ficha: https://atlasarchivo.com.ar/?id=2794&page=archivo

El proyecto explica que sus materiales proceden de archivos/bibliotecas públicas, colecciones privadas, anticuarios, álbumes familiares y producción propia. **No se encontró una licencia abierta general que habilite descargar y redistribuir todas las imágenes.** Es una herramienta de localización y documentación visual; cada ficha requiere verificar autoría, archivo custodio y permiso antes de incorporarse a assets.

### Biblioteca FADU-UBA — planchetas catastrales

El Atlas/Archivo cartográfico enlaza la plataforma de visualización y descarga de planchetas del plano catastral de Buenos Aires de 1940, cuyo relevamiento aerofotográfico se realizó en 1938:
https://biblioteca.fadu.uba.ar/

La colección puede servir para estudiar la morfología anterior a 1978 y localizar cambios de manzanas, trazados y edificios. No es sustituto de una fuente 1978 y sus derechos/condiciones de descarga deben verificarse en la propia biblioteca.

### Valor para el proyecto

- Priorizar las fichas con fecha entre 1965 y 1980 y ubicación identificable dentro del corredor San Telmo–Núñez.
- Usar imágenes sin fecha solo como contexto visual, nunca para declarar un elemento como verificado en 1978.
- Registrar crédito y archivo custodio de cada fotografía.
- No descargar masivamente ni incluir material protegido en el videojuego sin autorización explícita.
