# CAR-006 — Especificación de blockout 3D

**Estado:** especificación de trabajo; no es un modelo 3D ni certifica cotas.
**Activo:** Chevrolet Chevy Coupé Serie 2, línea Opus ’78.
**Destino:** maestro editable Blender y posterior exportación glTF 2.0 binaria.

## 1. Objetivo y límites

Construir un blockout original de la variante argentina Opus ’78 que permita validar silueta, proporciones, ubicación de componentes y encastre en el prototipo web. No modelar emblemas, texturas publicitarias ni detalles finos en esta etapa.

No usar un Chevrolet Nova extranjero como sustituto visual de la variante argentina. No trasladar cotas de la ficha de prueba de 1973 al Opus ’78. No completar zonas ocultas o no documentadas como si fueran datos históricos confirmados.

## 2. Sistema de coordenadas y escala

Respetar el contrato de `Web/src/vehicle-asset-manifest.json`:

- glTF: eje vertical +Y.
- Frente del vehículo: +Z.
- Origen: centro del eje trasero sobre el plano del suelo.
- Escala de exportación: metros.
- `unitScale`: 1 salvo evidencia y corrección documentada.
- El archivo maestro Blender debe conservar unidades métricas y transformaciones aplicadas de forma consistente.

**Cotas longitudinal, transversal, altura total, batalla, trochas y diámetros de rueda: PENDIENTES.** No ingresar números supuestos en el maestro como si fueran medidas de fábrica. Antes de fijarlas, localizar una fuente argentina de 1978 o documentación de fábrica reproducida por un archivo argentino. Si se necesita una maqueta preliminar para estudiar silueta, las medidas temporales deben etiquetarse como estimaciones internas, mantenerse en un objeto de referencia separado y no pasar a la ficha técnica ni al GLB final.

## 3. Referencias históricas aceptadas

1. Automóvil Club Argentino, revista *Autoclub*, año XVII, n.º 94, diciembre de 1977, p. 56: la nota “Novedades en la línea Chevy” identifica faros auxiliares de iodo embutidos en la parrilla para el Malibú y la cupé Serie 2, además de dirección de potencia. Fuente contemporánea: https://www.autoclub.org.ar/digital/autoclub/AutoClub_094_Dic77.pdf#page=57
2. Archivo de autos, “La línea Chevrolet Chevy de General Motors Argentina para el año 1978”: lanzamiento de la gama en octubre de 1977 y distinción entre sedanes Super/Malibú y cupé Serie 2. https://archivodeautos.blogspot.com/2021/05/la-linea-chevrolet-chevy-de-general.html
3. Archivo de autos, “El Opus ’78 de Chevrolet”: publicidad de doble página publicada en la revista *Gente* el 27 de octubre de 1977. https://archivodeautos.blogspot.com/2014/08/el-opus-78-de-chevrolet.html
4. Carburando, “Chevy SS Coupé Serie 2 el emblema del Moño”: cronología argentina de los rediseños de franjas y llantas, con descripción de la franja inferior más ancha de la variante Opus. https://www.carburando.com/notas/chevy-ss-coupe-serie-2-el-emblema-del-mono
5. Autohistoria, entrevista a Jorge Ferreyra Basso: testimonio del origen de la identificación Serie 2 y de las llantas deportivas del diseño inicial. Es contexto de origen, no prueba suficiente de todos los detalles Opus ’78. https://autohistoria.com.ar/entrevistas/entrevista-a-jorge-ferreyra-basso/

Las fotografías y publicidad se consultan como referencia; no se incorporan como texturas ni se copian al activo. Registrar la URL, fecha de consulta, autor/editor y el rasgo que respalda en el registro interno de referencias.

## 4. Rasgos que sí deben estar en el blockout

- Carrocería cupé argentina Chevy Serie 2, dos puertas.
- Volumen principal de capó, habitáculo, parabrisas, luneta, baúl y guardabarros.
- Posición de ejes y cuatro ruedas como componentes separados.
- Parrilla frontal con huecos/volúmenes previstos para los faros auxiliares embutidos; su geometría fina queda para la fase de detalle.
- Zona de franja inferior lateral diferenciada como superficie o guía separada, sin fijar todavía el arte final, color o anchura exacta.
- Ausencia de falsas tomas de aire sobre el capó, de acuerdo con la cronología del rediseño argentino previo a Opus.
- Espacios de faros, paragolpes, cristales y molduras representados en volúmenes simples.

## 5. Rasgos que quedan fuera hasta tener evidencia suficiente

- Medidas de fábrica específicas de 1978.
- Dibujo exacto, ancho medido, color y terminación de las franjas Opus.
- Diseño final de llantas de la unidad de referencia elegida y dimensiones de neumáticos.
- Detalles de parrilla, ópticas principales, faros auxiliares, paragolpes y molduras que no se vean con claridad en fuentes argentinas.
- Instrumental, tapizados, consola, radio/pasacasete, volante y paneles interiores detallados.
- Potencia, carburación, relaciones de caja y prestaciones como atributos visibles o configuraciones de simulación.

## 6. Organización sugerida del maestro Blender

Colección raíz: `CAR-006_Chevy_Serie2_Opus78`

- `00_REFERENCE`: planos de imagen y notas, no exportar.
- `01_BODY_BLOCKOUT`: carrocería principal y volúmenes de puertas.
- `02_GLASS_BLOCKOUT`: parabrisas, luneta y cristales laterales.
- `03_FRONT_REAR`: parrilla, faros, faros auxiliares, paragolpes y baúl.
- `04_WHEELS`: ruedas, neumáticos y centros.
- `05_INTERIOR_BLOCKOUT`: tablero, butacas y consola como volúmenes simples.
- `06_OPUS_GRAPHICS_GUIDES`: guías de franjas separadas, no exportar hasta validar.
- `90_EXPORT`: jerarquía limpia para GLB.

Nombres semánticos estables: `CAR006_Body`, `CAR006_Hood`, `CAR006_Trunk`, `CAR006_FrontBumper`, `CAR006_RearBumper`, `CAR006_Grille`, `CAR006_AuxLamp_L/R`, `CAR006_Wheel_FL/FR/RL/RR`, `CAR006_Glass_Windshield`, `CAR006_Glass_Rear`.

## 7. Puertas de revisión

### Puerta A — Referencias
- [ ] Vista frontal, lateral, trasera y tres cuartos de una unidad Opus ’78 en fuentes argentinas.
- [ ] Rasgos 1978 separados de rasgos heredados de 1977 o anteriores.
- [ ] Derechos de uso documentados; referencias no embebidas como texturas.

### Puerta B — Proporciones
- [ ] Cotas verificadas o marcadas expresamente como estimaciones internas.
- [ ] Batalla, altura, ancho y voladizos coherentes con la fuente elegida.
- [ ] Origen y orientación según contrato GLB.

### Puerta C — Blockout
- [ ] Silueta cupé reconocible desde cuatro vistas ortográficas.
- [ ] Capó sin falsas tomas de aire anteriores.
- [ ] Preparación para faros auxiliares embutidos en parrilla.
- [ ] Guía de franja Opus inferior separada y editable.
- [ ] Ruedas ubicadas sobre centros de eje, sin fijar dimensiones no verificadas.

### Puerta D — Exportación
- [ ] Maestro Blender editable conservado.
- [ ] GLB autocontenido en `Web/public/assets/vehicles/`.
- [ ] Escala, ejes, origen, jerarquía y materiales revisados.
- [ ] Prueba de carga en navegador y comparación con las fuentes.
- [ ] Solo después de aprobación cambiar CAR-006 a `ready`.

## 8. Estado de implementación

No se ha creado todavía el archivo Blender ni el GLB. Esta especificación define el proceso y evita que se presenten dimensiones inferidas o un blockout genérico como reconstrucción histórica terminada.


## 9. Generador de blockout completo

Se añadió el generador procedural `scripts/blender/build_car006_chevy_opus78_blockout.py`. Produce una carrocería cupé, greenhouse hardtop, cristales, cuatro conjuntos de ruedas, frente, parrilla, faros, faros auxiliares, paragolpes, ópticas traseras provisionales, volúmenes de interior y guías separadas de la franja Opus.

**Clasificación:** blockout completo de proporciones para revisión, no reconstrucción histórica aprobada. Las cotas de largo/ancho/alto/batalla/trochas se usan como datum provisional de una prueba argentina Serie 2 de 1973; no están certificadas para Opus '78. Radio y ancho de rueda, voladizos, secciones de carrocería, cristales, interior y detalles son estimaciones de autoría, marcadas como tales en los objetos y en la escena.

El script está preparado para generar un maestro editable y un GLB de revisión al ejecutarse en Blender. Los archivos binarios no se consideran generados ni validados hasta que el script se ejecute realmente. No cambiar el manifiesto ni el estado del activo a `ready`.

Comando de ejecución y lista de validación: `Assets/Vehicles/Library/Cars/CAR-006_Chevrolet-Chevy-Serie-2-Opus-78/BLOCKOUT_BUILD.md`.


## 10. Interior ampliado

El generador añade volúmenes diferenciados para tablero, frente de instrumentos, indicadores esquemáticos, abertura de pasacasete, consola central, butacas delanteras, asiento trasero, paneles de puerta, apoyabrazos y volante. Se basa en cambios de equipamiento descritos por Archivo de autos y en la transcripción de Revista Corsa 595 publicada por Test del Ayer. La forma y posición exacta de los mandos, los indicadores, las costuras y los tapizados siguen sin validación fotográfica y permanecen como geometría de blockout.


## 11. Conjunto mecánico y accesorios

El generador incorpora un conjunto esquemático del Chevrolet 250 longitudinal de seis cilindros en línea: bloque y tapa, filtro de aire con la inscripción documental 250 Plus como propiedad del objeto, admisión, escape, radiador, transmisión, diferencial, árbol y silenciador. El color rojo del motor y la leyenda 250 Plus se basan en una descripción argentina secundaria del Opus; no se incorpora una calcomanía final ni se reconstruye el detalle mecánico interno.

Se agregaron como objetos separados y opcionales el compresor de aire acondicionado, la bomba de dirección asistida y la antena eléctrica trasera izquierda. No deben interpretarse como equipamiento estándar de todas las unidades. Las dimensiones, posiciones y recorridos mecánicos son aproximaciones de blockout.

## 12. Procedencia visual

Consultar `docs/vehicles/CAR-006-reference-audit.md` antes de modelar detalles. Esa auditoría documenta que una composición argentina de imágenes del Opus utiliza como base una Nova III norteamericana y un rodado atribuido a Oldsmobile 442; esa composición no es una fotografía de una Chevy Opus. No utilizarla como plantilla geométrica. La ficha también separa una unidad argentina conservada/restaurada y avisos actuales de venta, que no certifican equipamiento original.


## 13. Instrumental y audio

Se añadieron el estéreo de casete Norman y dos parlantes traseros como volúmenes esquemáticos, de acuerdo con la descripción argentina del equipamiento Opus. El velocímetro lleva el dato documental de escala hasta 220 km/h como metadato del objeto; no se generó una gráfica de tablero final. Posiciones, dimensiones y aspecto permanecen pendientes de contraste fotográfico.


## 14. Comprobación semántica del generador

Antes de guardar y exportar, el script exige 23 objetos clave, exactamente cuatro neumáticos, guías de franja excluidas y el estado `BLOCKOUT_NOT_APPROVED`. Si falta una pieza requerida, se detiene con un error explícito. Esta prueba valida la construcción nominal del blockout, no su fidelidad visual ni el funcionamiento mecánico.


## 15. Gestión de opcionales

El generador conserva el compresor de aire acondicionado, la bomba de dirección asistida y la antena eléctrica trasera izquierda en la colección `09_OPTIONAL_EQUIPMENT`. Permanecen dentro del maestro .blend para configurar variantes, pero se excluyen de la exportación GLB estándar. El bloque de transmisión registra la disponibilidad de caja manual estándar y automática opcional como metadato; la geometría de la caja es genérica y no representa ambas variantes simultáneamente.
