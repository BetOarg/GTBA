# Levantamiento de la red vial del sector piloto Palermo–Libertador

**Estado:** especificación de captura y control. No contiene geometría vial real ni afirma que se haya medido el sector.

## Objetivo

Convertir el blockout urbano del primer vertical slice en una red de carriles dirigidos que pueda recorrer el Falcon y, posteriormente, el colectivo LO 1114. El sector se construirá como una aproximación jugable reconocible, no como una reproducción catastral exacta.

## Principio de separación de datos

Cada dato debe pertenecer a una de estas clases:

- **VERIFICADO:** respaldado por una fuente identificable (cartografía, fotografía fechada, relevamiento visual o documento técnico).
- **APROXIMADO:** estimación de blockout que conserva una relación espacial reconocible; debe incluir método y responsable de validación.
- **ARTÍSTICO:** decisión de diseño para jugabilidad, como ancho de carril simplificado, radios de giro o duración de semáforo.
- **PENDIENTE:** no hay evidencia suficiente para fijarlo.

No convertir un dato aproximado o artístico en histórico por el solo hecho de almacenarlo en el grafo.

## Alcance del primer sector

La primera escena debe ser compacta y permitir completar un circuito de conducción sin cargar toda la zona de Palermo. Se priorizan:

1. Un tramo representativo de Av. del Libertador.
2. Una calle transversal que permita probar cruces y giros.
3. Una segunda conexión para cerrar un recorrido corto.
4. Veredas y esquinas simplificadas para peatones.
5. Una parada de colectivo y un semáforo.
6. Espacio suficiente para que un LO 1114 pueda girar sin colisionar artificialmente.

La incorporación de Bosques, lagos, Rosedal, Hipódromo y Costanera queda para expansiones posteriores del sector; no deben bloquear el primer circuito.

## Fuentes cartográficas gratuitas identificadas

### BA Data — Callejero (GeoJSON)

- Ficha del conjunto: https://data.buenosaires.gob.ar/dataset/calles
- Recurso GeoJSON: https://data.buenosaires.gob.ar/dataset/calles/resource/2941f731-0a2e-4391-b8c9-a2912a80c081
- La ficha del recurso informa geometría WKT, nombre oficial, tipo de calle, longitud, barrio, jerarquía vial y atributo de sentido de circulación.
- La ficha del conjunto declara licencia CC-BY-2.5-AR.
- **Uso previsto:** base contemporánea para orientar el blockout, contrastar nombres, trazas y sentidos actuales. No demuestra la configuración de 1978 ni se debe importar directamente como carriles jugables.
- Antes de descargar e integrar, conservar el archivo original, fecha de descarga, metadatos y atribución exigida por la licencia.

### BA Data — Manzanas catastrales

- Ficha: https://data.buenosaires.gob.ar/dataset/manzanas
- Recurso GeoJSON: https://data.buenosaires.gob.ar/dataset/juqdkmgo-138/resource/78a97854-6930-4d1c-b345-deb43168d88d
- Proporciona límites y ubicación de manzanas; la ficha consultada declara CC-BY-2.5-AR.
- **Uso previsto:** proporciones de manzanas y blockout de parcelas, no geometría histórica de edificios ni líneas de carril.

### OpenStreetMap — alternativa abierta

- Licencia y atribución: https://www.openstreetmap.org/copyright
- Los datos están bajo ODbL. Requiere atribución; una base de datos derivada distribuida debe cumplir las condiciones share-alike de ODbL.
- **Uso previsto:** fuente complementaria si BA Data no cubre algún atributo o tramo. No depender de los tiles del servidor público como servicio gratuito de producción; obtener los datos mediante una fuente/proceso permitido y respetar sus políticas.

## Procedimiento de levantamiento

### A. Identificar la geometría base

- Seleccionar un único bloque urbano acotado.
- Registrar la fuente consultada, URL, fecha de consulta, licencia y fecha histórica que representa.
- Si se usa cartografía actual para orientar el blockout, etiquetarla como referencia contemporánea, no como evidencia de 1978.
- No importar automáticamente ejes de calle como carriles.
- No copiar coordenadas geográficas a position_m.

### B. Definir un sistema local

- Fijar un origen local explícito en una esquina o punto de control identificable.
- Definir orientación de ejes y unidades en metros.
- Registrar cómo se obtuvo la escala: medición de fuente, medición aproximada o decisión artística.
- Si no existe escala fiable, usar una base artística declarada y no presentar distancias como medidas reales.
- Mantener la transformación entre fuente y espacio local fuera del grafo hasta que se conozcan CRS, unidades y origen.

### C. Relevar por calzada y sentido

Para cada tramo, registrar por separado:
- calle y extremos;
- sentido de circulación;
- cantidad de carriles propuesta;
- ancho y estado de evidencia;
- restricciones por tipo de vehículo;
- giros permitidos y prohibidos;
- cruces peatonales, semáforos y paradas;
- observaciones sobre medianas, estacionamiento y separación física.

Si una fuente no permite confirmar sentidos o carriles de 1978, registrar el dato como pendiente y usar una decisión artística temporal para el prototipo.

### D. Construir el grafo

- Crear nodos en extremos de tramos e intersecciones.
- Crear una entidad de carril por cada trayectoria dirigida.
- Dibujar polilíneas en coordenadas locales.
- Crear conexiones explícitas entre carriles compatibles.
- Asociar señales a los carriles entrantes correctos.
- Asociar paradas a un carril y a una posición relativa.
- Revisar rutas continuas para Falcon, taxi y colectivo.

### E. Validación de conducción

Recorridos mínimos:
1. Avance recto con Falcon.
2. Frenado y detención ante semáforo.
3. Giro de 90 grados del Falcon.
4. Giro del LO 1114 en la intersección.
5. Aproximación y detención del colectivo en parada.
6. Cruce de peatón sin bloquear indefinidamente el tráfico.
7. Recuperación de un vehículo detenido o desviado.

Los radios de giro, anchos y distancias de frenado se ajustarán en Unreal como parámetros de jugabilidad; no se deben etiquetar como datos históricos sin fuentes.

## Registro de fuentes y decisiones

La plantilla Data/Templates/palermo-lane-survey.csv acompaña este procedimiento. Una fila representa un tramo dirigido propuesto. No se debe completar con valores inventados para aparentar un relevamiento.

Cada decisión debe permitir responder:
- ¿Qué se sabe?
- ¿De qué fuente procede?
- ¿Qué se estimó?
- ¿Qué se decidió por jugabilidad?
- ¿Qué falta verificar?

## Criterios para pasar a implementación

El sector puede convertirse en fixture de red vial cuando:
- existe un origen local y una escala documentados;
- los nodos y tramos tienen identificadores estables;
- sentidos, conexiones y giros fueron revisados;
- las medidas aproximadas están marcadas como tales;
- cada elemento externo tiene licencia y procedencia;
- el validador de lane-network.schema.json pasa;
- se documentan las maniobras que aún requieren prueba dentro de Unreal.

## Límites actuales

- No se ha creado una red real de Palermo.
- No se han medido calles ni carriles.
- Las fuentes BA Data identificadas son contemporáneas, no históricas.
- No se ha confirmado una fuente abierta histórica con cobertura suficiente para este sector.
- El fixture sintético existente sigue siendo exclusivamente de pruebas.
- La integración con Unreal y las pruebas de conducción quedan pendientes hasta disponer del motor y equipo.
