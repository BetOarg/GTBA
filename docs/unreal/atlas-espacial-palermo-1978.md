# Atlas espacial de GTBA — Palermo y corredor norte (base de diseño)

**Versión:** 0.1  
**Período objetivo:** Buenos Aires, circa 1978  
**Motor:** Unreal Engine 5  
**Estado:** diseño espacial y jerarquía de sectores. No es cartografía GIS ni geometría vial validada.

## 1. Principio de representación

GTBA no busca reproducir cada parcela ni una cartografía exacta. El objetivo es que el jugador reconozca Buenos Aires por sus ejes viales, relaciones entre barrios, parques, edificios y hitos urbanos.

Cada elemento del mundo se clasifica por evidencia:
- VERIFICADO: fuente histórica directa, con fecha y procedencia identificadas.
- APROXIMADO: relación espacial o forma general apoyada por varias fuentes, sin precisión métrica validada.
- ARTISTICO: solución de diseño para continuidad, jugabilidad o rendimiento.
- PENDIENTE: requiere fuente, medición, licencia o contraste.

No se deben mezclar estas categorías ni presentar geometría artística como levantamiento histórico.

## 2. Estructura territorial general

El corredor maestro es continuo y se organiza de sur a norte:

1. San Telmo y borde del centro histórico.
2. Microcentro, Plaza de Mayo y entorno portuario.
3. Retiro y Plaza San Martín.
4. Recoleta.
5. Palermo Chico y eje de Avenida del Libertador.
6. Parque 3 de Febrero: Bosques, lagos, Rosedal, Planetario y Monumento a los Españoles.
7. Hipódromo y borde norte de Palermo.
8. Costanera Norte, Aeroparque y Ciudad Universitaria.
9. Belgrano / Bajo Belgrano y Núñez como extensión norte; el Monumental está administrativamente en Belgrano, junto al límite con Núñez.

La conexión entre estos sectores se conserva en el mapa maestro aunque cada etapa jugable se construya por bloques.

## 3. Jerarquía de construcción

### Nivel A — corredor reconocible

Se construye primero la continuidad de los ejes principales y la silueta urbana. Las distancias pueden comprimirse moderadamente, siempre que las relaciones y el orden de los hitos sigan siendo reconocibles.

### Nivel B — sectores explorables

Cada barrio o parque recibe calles secundarias, manzanas simplificadas, fachadas modulares, vegetación y mobiliario. La densidad visual se ajusta por distancia a la ruta del jugador.

### Nivel C — interiores y detalle

Solo se desarrollan interiores o edificios singulares cuando aporten navegación, misión o identidad visual. El resto usa fachadas y volúmenes de bajo costo.

## 4. Sector piloto Palermo

El primer piloto debe demostrar conducción y tráfico, no intentar construir todo Palermo con detalle.

**Ejes y referencias de orientación:**
- Avenida del Libertador: espina vial principal del piloto.
- Avenida Sarmiento: conexión transversal y referencia del Monumento a los Españoles.
- Avenida Figueroa Alcorta: eje paralelo y acceso al sistema de parques.
- Avenida Dorrego: referencia del borde norte del primer bloque.
- Parque 3 de Febrero, lagos y Rosedal: masa verde y paisaje central.
- Planetario Galileo Galilei: hito visual reconocible.
- Hipódromo: gran volumen urbano al norte del conjunto.
- Aeroparque y Costanera Norte: extensión hacia el borde del río.

**Importante:** estos ejes son referencias de diseño y orientación. Sus sentidos de circulación, carriles, giros permitidos, radios, anchos y semáforos en 1978 no quedan validados por esta lista. Se completarán con evidencia histórica y un relevamiento vial separado.

### Subsectores

| ID | Subsector | Papel en el juego | Estado inicial |
|---|---|---|---|
| PAL-00 | Libertador / Sarmiento | Primer circuito de conducción y tráfico | APROXIMADO |
| PAL-01 | Bosques y lagos | Conducción paisajística y navegación | VERIFICADO como hito; geometría PENDIENTE |
| PAL-02 | Rosedal | Landmark y zona verde explorable | VERIFICADO como parte del conjunto; detalle PENDIENTE |
| PAL-03 | Planetario | Hito visual y orientación | VERIFICADO como ubicación histórica general; estado exacto 1978 PENDIENTE |
| PAL-04 | Hipódromo | Masa urbana y borde norte | VERIFICADO como hito en fuente 1970; geometría PENDIENTE |
| PAL-05 | Palermo Chico | Tejido residencial y transición al corredor | APROXIMADO |
| PAL-06 | Costanera Norte / Aeroparque | Borde costero y expansión | VERIFICADO como hito en fuente 1970; configuración 1978 PENDIENTE |

La hoja Distrito Escolar IX del INDEC (1970) confirma la relación general entre Parque 3 de Febrero, lagos, Hipódromo y Aeroparque. Sin embargo, el documento contiene una prohibición de reproducción parcial o total. Se conserva como fuente de consulta, no como base para copiar, vectorizar ni redistribuir geometría sin autorización escrita.

## 5. Loop jugable inicial

El primer circuito de pruebas será compacto y deberá permitir:
- circular por un tramo de Avenida del Libertador;
- atravesar al menos una intersección;
- entrar y salir de una calle transversal;
- detenerse en una parada de colectivo;
- interactuar con un semáforo;
- compartir la vía con el LO 1114 y autos NPC;
- disponer de una zona de reinicio segura.

El circuito podrá utilizar el entorno de referencia Libertador–Sarmiento–Figueroa Alcorta–Dorrego como marco de orientación. No se fija aún un recorrido de calles con sentidos concretos: eso requiere comprobar la red vial y la señalización histórica.

### Criterio de escala

- Mantener dimensiones métricas coherentes dentro del bloque jugable.
- No comprimir intersecciones de manera que el colectivo LO 1114 no pueda girar.
- Si se comprimen distancias entre hitos en el mapa maestro, documentar el factor artístico por sector.
- Mantener un origen local y un sistema de coordenadas único cuando se disponga de geometría GIS compatible.

## 6. Fuentes disponibles y límites

### Cartografía censal INDEC 1970

La hoja del Distrito Escolar IX permite confirmar hitos y relaciones espaciales generales. No debe utilizarse como asset distribuido ni vectorizarse para el juego sin permiso escrito. Tampoco define carriles ni circulación de 1978.

### Fotografías aéreas GCBA 1978

La documentación oficial confirma que existen mosaicos y fotografías aéreas georreferenciadas de 1978, pero indica que:
- algunos años/sectores tienen imágenes faltantes;
- las imágenes históricas se ofrecen como productos en escala requerida;
- no hay garantía de cobertura gratuita ni de licencia para redistribución comercial.

Decisión: no comprar ni depender de ellas mientras rija el presupuesto cero. Se puede consultar a GCBA por una eventual capa abierta o permiso gratuito, pero no bloquear el desarrollo esperando esa respuesta.

Fuente institucional: https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-DIS-MJGGC-DGANU-6-25-ANX-1.pdf

### DiFilm 1977–1978

Se identificaron filmaciones con vistas de Bosques de Palermo, lagos, Libertador y otras zonas. Son referencias audiovisuales útiles para estudiar ambiente, tránsito y movimiento, pero el Archivo DiFilm conserva derechos. No descargar, extraer fotogramas para assets ni redistribuir sin autorización.

- 1978, código C-00243: https://www.youtube.com/watch?v=cvUIdehOLqI
- 1977, código F-00341: https://www.youtube.com/watch?v=euWE6aWAl4Y

### Datos vectoriales abiertos

BA Data/USIG puede ayudar con calles, manzanas, espacios verdes y nomenclatura contemporánea. La licencia se debe comprobar por recurso concreto. No asumir que una capa actual reproduce la situación de 1978 ni que todas las capas permiten uso comercial.

## 7. Método para construir la red vial

1. Elegir un bloque pequeño y establecer su límite.
2. Obtener una fuente de calles abierta y registrar versión, licencia, CRS y fecha.
3. Usar la cartografía actual solo para generar una primera topología de referencia.
4. Contrastar cada tramo con fotografías históricas reutilizables y documentos de época.
5. Completar el CSV de relevamiento vial: calle, intersecciones, sentido, carriles, ancho, giros, semáforos, paradas y evidencia.
6. Marcar cada dato como verificado, aproximado, artístico o pendiente.
7. Convertir el relevamiento en nodos, carriles dirigidos y conexiones JSON.
8. Ejecutar el validador de red vial.
9. Revisar el grafo con el Falcon y el LO 1114 blockout.
10. Exportar geometría simplificada a Unreal cuando el origen, escala y CRS estén documentados.

No generar coordenadas ni anchos ficticios para llenar el grafo. Un dato pendiente es preferible a una falsa precisión.

## 8. Distribución de detalle y rendimiento

- Ruta cercana al jugador: geometría y colisión completas.
- Sector visible medio: fachadas simplificadas, árboles agrupados y tráfico reducido.
- Fondo lejano: skyline, masas de vegetación y siluetas sin colisión.
- Tráfico cercano: vehículos con lógica de carril y colisión.
- Tráfico medio: movimiento simplificado y menor frecuencia de actualización.
- Tráfico lejano: instancias visuales o flujo simplificado, sin física completa.
- Parques: vegetación modular y repetible, sin simular cada hoja.
- Día/noche: una misma geometría con presets de iluminación.

No se fijan FPS ni consumo de memoria sin mediciones sobre el equipo objetivo.

## 9. Próximos entregables

1. Resolver la fuente vial abierta y licencia para el bloque Palermo.
2. Completar el relevamiento de intersecciones y tramos principales.
3. Crear un grafo real mínimo, separado del fixture sintético.
4. Definir el Falcon blockout y dimensiones de prueba.
5. Definir maniobras de validación para el LO 1114.
6. Preparar el primer mapa Unreal al confirmar la versión instalada.
7. Extender el corredor hacia Recoleta/Retiro y, luego, hacia Costanera, Belgrano y Núñez.

## 10. Criterio de aceptación del atlas

- Todos los hitos del corredor están inventariados.
- Cada sector tiene límites de diseño y propósito jugable.
- Las conexiones se describen sin inventar sentidos ni coordenadas.
- Las fuentes y restricciones de derechos están registradas.
- Las capas contemporáneas no se etiquetan como históricas.
- El piloto es compacto y ampliable sin rehacer el mapa maestro.


## 11. Marco temporal y evidencia 1970–1979

La referencia histórica del proyecto abarca toda la década de 1970. Cada entidad urbana debe tener una fecha o intervalo de vigencia; no se debe asumir que una imagen de 1970 representa 1978 ni que una imagen de 1978 representa todo el período. La cartografía contemporánea abierta puede servir como base auxiliar, nunca como evidencia histórica automática.

Se adopta el protocolo de [investigación geográfica e histórica 1970–1979](../investigacion-geografica-historica-1970-1979.md), que establece jerarquía de fuentes, revisión individual de licencias, niveles de confianza, registro por entidad y criterios para aprobar un sector. Hasta completar ese procedimiento, la geometría histórica del atlas permanece PENDIENTE y el blockout se considera exclusivamente conceptual.


## Extensión territorial del corredor

El corredor de GTBA se extiende hacia el sur hasta **La Boca**. El recorrido territorial completo queda: La Boca → San Telmo → Centro/Microcentro → Retiro → Recoleta → Palermo → Costanera Norte/Aeroparque/Ciudad Universitaria → Belgrano → Núñez. Este atlas sigue siendo una referencia sectorial de Palermo; el sector La Boca se documenta en el marco histórico general y en el inventario de sectores. La inclusión territorial no significa que su geometría esté validada: fachadas, trazas históricas, accesos, circulación y estado de infraestructura siguen PENDIENTES hasta obtener evidencia 1970–1979.


## Extremos del mapa jugable

La extensión total del escenario queda fijada entre el **Estadio Monumental de River Plate (Belgrano / Bajo Belgrano, límite con Núñez)** y **La Bombonera de Boca Juniors (La Boca)**. Caminito y Vuelta de Rocha son hitos obligatorios del extremo sur. El atlas de Palermo es una sección del corredor, no el límite del mundo. La conexión entre ambos extremos debe conservar continuidad urbana a través de Belgrano, Palermo, Recoleta, Retiro, Centro y San Telmo. No se define todavía una ruta única ni se fijan calles/sentidos históricos sin evidencia.


### Precisión administrativa del extremo norte

El nombre coloquial «Monumental de Núñez» no debe confundirse con el barrio administrativo: el sitio oficial de Turismo de Buenos Aires indica que el estadio se ubica entre Belgrano y Núñez y que técnicamente está en Belgrano. El sector de referencia se denomina Belgrano / Bajo Belgrano, límite con Núñez.
