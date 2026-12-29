# CAR-006 — Chevrolet Chevy Coupé Serie 2 Opus '78

## Entregable de esta etapa

Se incorpora un generador procedural de blockout completo en Blender:
scripts/blender/build_car006_chevy_opus78_blockout.py

Ejecutar desde la raíz del repositorio:

```bash
blender --background --python scripts/blender/build_car006_chevy_opus78_blockout.py
```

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
- Tablero, consola, butacas y volante como volúmenes de blockout.
- Guías de franja inferior Opus separadas, excluidas del GLB preliminar.
- Volúmenes inferiores simplificados.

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
