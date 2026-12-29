# CAR-006 — Chevrolet Chevy Coupé Serie 2 Opus '78

## Entregable de esta etapa

Se incorpora un generador procedural de blockout completo en Blender:
scripts/blender/build_car006_chevy_opus78_blockout.py

Ejecutar desde la raíz del repositorio:

```bash
blender --background --python scripts/blender/build_car006_chevy_opus78_blockout.py
```

Antes de guardar/exportar, el generador comprueba la presencia de 23 componentes semánticos, cuatro neumáticos, exclusión de guías de franja y accesorios opcionales, y estado `BLOCKOUT_NOT_APPROVED`. Esta comprobación se ejecuta dentro de Blender; todavía no sustituye la inspección visual.

Genera el maestro editable:
Blender/CAR-006_Chevy_Serie2_Opus78_Blockout.blend

Y la exportación preliminar:
Web/public/assets/vehicles/CAR-006_Chevy_Serie2_Opus78_BLOCKOUT.glb

## Componentes incluidos

- Carrocería cupé, capó, baúl y laterales.
- Habitáculo hardtop, techo, pilares y cristales.
- Puertas, manijas y espejos.
- Cuatro ruedas con neumáticos, llantas, centros y pasos de rueda abiertos por booleano.
- Parrilla, faros principales y faros auxiliares de iodo.
- Paragolpes y ópticas traseras provisionales.
- Tablero y frente de instrumentos esquemáticos (velocímetro documentado hasta 220 km/h), apertura para pasacasete, estéreo Norman esquemático, parlantes traseros, consola central, butacas delanteras, asiento trasero, paneles de puerta, apoyabrazos y volante como volúmenes de blockout.
- Guías de franja inferior Opus separadas, excluidas del GLB preliminar.
- Volúmenes inferiores simplificados.
- Motor longitudinal Chevrolet 250 de seis cilindros en línea, bloque y tapa rojos esquemáticos, filtro de aire con propiedad documental 250 Plus, radiador, transmisión, diferencial, árbol y escape esquemáticos.
- Accesorios opcionales separados en la colección `09_OPTIONAL_EQUIPMENT`: compresor de aire acondicionado, bomba de dirección asistida y antena eléctrica trasera izquierda. Se conservan en el .blend, pero no se exportan en el GLB estándar.

## Precisión

Este entregable es un blockout de proporciones completo, no una reconstrucción histórica aprobada. Longitud, ancho, altura, batalla y trochas son referencias familiares provisionales de una prueba argentina de Serie 2 de 1973; no están verificadas como cotas de fábrica de Opus '78. Radio y ancho de neumáticos, voladizos, secciones de carrocería, cristales, habitáculo y detalles son estimaciones de modelado etiquetadas en el script.

La publicidad argentina Opus '78 distingue la cupé Serie 2 de los sedanes Super y Malibú. La revista Autoclub del ACA documenta faros auxiliares de iodo embutidos para la cupé Serie 2. Fuentes argentinas describen la franja inferior más ancha de la versión Opus y la eliminación de las falsas tomas de aire del capó en el rediseño previo. El script representa esos rasgos de forma esquemática, no dimensionalmente certificada.

Fuentes argentinas:
- Archivo de autos, publicidad Opus '78: https://archivodeautos.blogspot.com/2014/08/el-opus-78-de-chevrolet.html
- Archivo de autos, presentación y carrocerías: https://archivodeautos.blogspot.com/2021/05/la-linea-chevrolet-chevy-de-general.html
- Test del Ayer, prueba Serie 2 1973 (datum provisional): https://www.testdelayer.com.ar/chevyserie2.htm
- Test del Ayer, transcripción Corsa 595: https://testdelayer.blogspot.com/2025/04/noticias-de-ayer-presentacion-de-la.html
- ACA, Autoclub 94, diciembre de 1977: https://www.autoclub.org.ar/digital/autoclub/AutoClub_094_Dic77.pdf#page=57
- Carburando, evolución de la Serie 2 y Opus: https://www.carburando.com/notas/chevy-ss-coupe-serie-2-el-emblema-del-mono

No se incorporan fotografías, calcos, emblemas ni texturas de terceros.

## Revisión obligatoria

1. Ejecutar el script en Blender y confirmar que se generen ambos archivos.
2. Abrir el BLEND e inspeccionar frente, lateral, cola y tres cuartos.
3. Comparar con material argentino Opus '78.
4. Corregir greenhouse, voladizos, ruedas, parrilla, cola y franja.
5. Resolver cotas específicas con documentación argentina de 1978.
6. Validar GLB en Babylon.js: orientación, origen, escala y materiales.
7. Mantener el manifiesto en placeholder hasta aprobación.

No cambiar CAR-006 a ready en esta etapa.


## Corrección de revisión geométrica

En la revisión estática del generador se corrigió la ubicación longitudinal del capó: el frente del vehículo es +Z y el capó debe quedar delante del parabrisas, entre el habitáculo y la parrilla. También se retiraron los reflectores laterales genéricos que no estaban respaldados por una referencia visual inequívoca de esta versión. Esto no reemplaza la inspección en Blender.


## Interior Opus: alcance de esta iteración

Se ampliaron los volúmenes interiores para representar los cambios documentados en publicaciones argentinas: butacas anatómicas, tapizados nuevos, asiento trasero rediseñado, apoyabrazos laterales, tablero y consola revisados con espacio para pasacasete. El frente de instrumentos, la posición de mandos y los tapizados son esquemáticos: la fuente textual no permite deducir su geometría exacta ni el patrón de costuras. No asignar color de tapizado o disposición exacta de instrumentos sin evidencia fotográfica directa.

Fuentes:
- Archivo de autos, presentación de la gama y equipamiento: https://archivodeautos.wordpress.com/2025/09/22/presentacion-de-la-gama-chevy-1978-en-argentina/
- Test del Ayer, transcripción de Revista Corsa 595: https://testdelayer.blogspot.com/2025/04/noticias-de-ayer-presentacion-de-la.html
- Leiva G1991 Vehicles, recopilación de datos e imágenes de la Opus 78: https://leivag1991vehicles.blogspot.com/2023/08/1390-chevrolet-chevy-opus-78-coupe.html

La última referencia es una composición editorial con imágenes de varios autores y montajes; no tomar sus fotomontajes como una vista fotográfica integral ni como evidencia de ensamblaje original.


## Auditoría de procedencia visual

Se agregó `docs/vehicles/CAR-006-reference-audit.md`. La auditoría diferencia el recorte contemporáneo de Clarín reproducido por Archivo de autos, una unidad Opus conservada publicada por Test del Ayer y composiciones digitales secundarias. En particular, la publicación de Leiva G1991 Vehicles declara que su imagen compuesta parte de una Nova III norteamericana y usa un rodado de Oldsmobile 442; no usar ese montaje como fotografía de una Chevy argentina ni como plantilla de carrocería o llantas.

Las llantas del blockout siguen genéricas. Los avisos actuales de venta describen unidades particulares y modificaciones; no se usan para certificar el equipamiento de fábrica.


El estéreo Norman y los dos parlantes traseros se representan como volúmenes esquemáticos; el velocímetro tiene el dato de escala 220 km/h asociado como metadato, no como gráfica final. La ubicación y forma exactas deben contrastarse con fotos argentinas del interior.


## Validación Blender automatizada

Se añadió `.github/workflows/car006-blender-blockout.yml`. En pushes a la rama de trabajo y en PR contra `main`, instala Blender desde los repositorios de Ubuntu, ejecuta el generador, comprueba que los archivos .blend y .glb no estén vacíos y publica ambos como artefactos de revisión durante 14 días. El workflow no modifica ni commitea los binarios al repositorio.

La existencia del workflow no implica por sí sola que se hayan generado artefactos. El run #8 de la rama base terminó correctamente y publicó el .blend y el GLB del generador anterior. Ese resultado no valida los cambios geométricos posteriores de la PR #46.


### Ajuste detectado en la primera ejecución de CI

La primera ejecución con Blender 5.0.1 pasó la validación semántica (23 componentes y cuatro neumáticos), pero falló la exportación GLB por falta de NumPy. Se añadió `python3-numpy` y la comprobación de importación. El run #8 posterior terminó correctamente y verificó ambos archivos. La PR #46 incorpora correcciones geométricas adicionales; se amplió el trigger de push para que su rama también ejecute este workflow. La validación de esa revisión queda pendiente hasta ver un run nuevo.


## Corrección de lados, techo y habitáculo — 29-12-2026

Al ejecutar el generador, medir el resultado y mirarlo en imágenes aparecieron estos errores, ya corregidos:

- **Volante a la derecha.** En glTF, con el frente en +Z, la izquierda del auto es +X. El script usaba −X. Se invirtieron todas las piezas con lado (L/R, volante, instrumentos, escape, antena y accesorios).
- **Techo parado.** El perfil del habitáculo tenía cruzados alto y largo: llegaba a 2,46 m de altura. Se reemplazó por techo, pilares A y C y vidrios inclinados.
- **Interior.** Las butacas delanteras miraban hacia atrás, el volante estaba acostado dentro del tablero y la carrocería maciza tapaba todo. El asiento trasero quedaba fuera de la cabina.
- **Largo.** Los paragolpes se sumaban a los 4,86 m. Ahora están incluidos.

El generador ahora mide ancho, alto y largo (sin espejos, tolerancia de 3 cm), apoyo en el suelo, lados y orden de las piezas. Si algo no cierra, se detiene antes de guardar.

Las nuevas posiciones de pilares, vidrios y asientos son **estimaciones**, no cotas. Sigue siendo `BLOCKOUT_NOT_APPROVED`.

Pendiente:

- Comprobar con fotos argentinas del motor 250 de qué lado va cada múltiple. Hoy están en lados opuestos.
- Agregar el torpedo: hoy la parte trasera del motor se ve debajo del tablero.
- Dar a cada rueda un único nodo con pivote: neumático, llanta, centro y rayos están sueltos.
- Contrastar la silueta con material de la Opus '78.
