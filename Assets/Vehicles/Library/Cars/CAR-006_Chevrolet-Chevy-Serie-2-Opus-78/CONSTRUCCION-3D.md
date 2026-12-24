# CAR-006 — Brief de construcción 3D

## Propósito y límite

Construir un activo fiel a la Chevrolet Chevy Coupé Serie 2, gama Opus 78. La primera entrega es un blockout de proporciones; no debe presentarse como modelo histórico terminado. No reconstruir zonas no documentadas por intuición ni mezclar accesorios de distintas unidades.

## Configuración de escena

- Blender, unidades métricas, escala 1.0.
- Ejes locales Blender: +X longitudinal hacia el frente, +Y transversal hacia la izquierda, +Z arriba.
- Origen: centro del eje trasero sobre el plano del suelo.
- Escala de trabajo: 1 unidad Blender = 1 metro.
- Nombre raíz: VEH_CAR006_Chevy_Serie2_Opus78.
- Colecciones: REF_GUIDES, BODY_BLOCKOUT, GLASS_BLOCKOUT, WHEELS, CHASSIS, INTERIOR_BLOCKOUT, LIGHTS, COLLISION_PROXY.
- Mantener una mitad de carrocería editable y simetría en X hasta aprobar la silueta; aplicar simetría solo cuando el diseño lo requiera.

## Envolvente dimensional de partida

| Parámetro | Metros | Milímetros | Fuente/estado |
|---|---:|---:|---|
| Largo máximo | 4,860 | 4.860 | Test del Ayer |
| Ancho máximo | 1,843 | 1.843 | Test del Ayer |
| Alto descargado | 1,398 | 1.398 | Test del Ayer |
| Batalla | 2,819 | 2.819 | Test del Ayer |
| Trocha delantera | 1,5116 | 1.511,6 | Test del Ayer |
| Trocha trasera | 1,509 | 1.509 | Test del Ayer |
| Despeje | 0,172 | 172 | Test del Ayer |

Estas dimensiones definen la envolvente general, no la posición de cada panel. No inventar voladizos, centros de ruedas, diámetro de neumáticos ni coordenadas de parabrisas. Obtenerlos de planos o vistas calibradas y registrar incertidumbre.

## Referencias visuales y calibración

1. Usar como primera referencia visual el informe de Oldtimer de una unidad Opus 78 turquesa boreal: https://www.youtube.com/watch?v=8HAZixnIvTI. Revisar frontal, lateral, trasera, vano motor, ruedas, interior y asientos traseros en los segmentos indicados en la descripción.
2. Usar la publicación de Test del Ayer sobre otra unidad Opus 78 como contraste: https://testdelayer.blogspot.com/2016/05/chevy-serie-2-opus-78-de-gaston-amato.html.
3. Registrar cada captura en References/manifest.csv con autor, URL, fecha de consulta, variante observada, vista, perspectiva/distorsión y estado de derechos.
4. No usar capturas de video como ortofotos sin corregir perspectiva; son referencias visuales para identificar formas y piezas.
5. Si las referencias difieren, no promediar: registrar discrepancia y elegir unidad patrón con justificación.

## Contraste institucional de la mecánica

La ficha del Museo Científico Tecnológico de la Facultad de Ciencias Exactas, Físicas y Naturales de la Universidad Nacional de Córdoba documenta la evolución del motor Chevrolet 250 y su aplicación en la Coupé Chevy Serie 2 Opus. Corrobora la configuración 250 7B, cilindrada, diámetro/carrera, compresión, potencia, par y carburador Holley RX 7214-A. Sus imágenes corresponden a una pieza museística del motor y sirven para estudiar componentes mecánicos; no aportan cotas ni geometría de la carrocería. Fuente: https://fcefyn.unc.edu.ar/facultad/general/museos-fcefyn/museo-cientifico-tecnologico/colecciones/motores-automotrices/motor-chevrolet-250/.

## Jerarquía de documentación de carrocería

La generación de origen es el Chevrolet Nova 1968. Priorizar, en este orden: documentación GM/Nova 1968 (folleto, Fisher Body, assembly manual y ficha de dimensiones); documentación local de Chevy/Serie 2; fotografías de prensa argentinas de 1977; y unidades supervivientes como contraste. El testimonio de Jorge Ferreyra Basso es clave para distinguir el diseño original estadounidense de las intervenciones locales de la Serie 2.

No usar el Nova 1973 como plantilla de carrocería: recibió cambios de frente y ventanilla trasera respecto de la generación/estilo 1968 que conservó la Chevy argentina. Su manual Fisher puede orientar procedimientos generales de servicio, pero no paneles, cristales ni geometría exterior. El manual Fisher 1968 es una pista más adecuada, aún no inspeccionada y localizada solo en una oferta comercial.

El folleto Nova 1968 publica una batalla de 111 pulgadas (2.819,4 mm), cercana a los 2.819 mm publicados para la Chevy argentina. Esta coincidencia apoya la relación de arquitectura, pero no demuestra identidad de carrocería ni permite derivar voladizos, trochas, altura, parabrisas o paneles. Las cotas argentinas mantienen prioridad.

## Fuente de prensa de época — AUTOCLUB, diciembre de 1977

El ejemplar 94 de *AUTOCLUB* (ACA), diciembre de 1977, página impresa 57, publica «Novedades en la línea Chevy» con una fotografía frontal en tres cuartos. La nota contemporánea indica faros de yodo embutidos en la parrilla para Malibú y Coupé Serie 2, y menciona la dirección de potencia. URL: https://www.autoclub.org.ar/digital/autoclub/AutoClub_094_Dic77.pdf.

Uso: referencia visual frontal y evidencia de equipamiento/cronología. La toma es oblicua, no ortográfica ni calibrada; sirve para cotejar la organización del frente, no para escalar ni derivar geometría. El ejemplar digital no concede derechos de reutilización: no extraer ni incluir la foto como textura o asset. No extrapolar faros de yodo al Chevy Super.

## Fotografías de prensa argentina, octubre–noviembre de 1977

Archivo de autos atribuye reproducciones de tres diarios porteños: *Clarín* (12/10/1977, gama completa), *La Nación* (17/10/1977, Coupé Serie 2 en vista lateral de tres cuartos) y *La Prensa* (07/11/1977, detalles de interior/tablero/consola y frente/ópticas). Fuente: https://archivodeautos.wordpress.com/2021/05/03/la-linea-chevrolet-chevy-de-general-motors-argentina-para-el-ano-1978/.

Jerarquía de uso: La Nación aporta la silueta lateral histórica más útil; Clarín sirve para comparar la presentación de la gama; La Prensa ayuda a identificar disposición del habitáculo y faros. Todas son reproducciones pequeñas/tramadas, con perspectiva y marca de agua; no son planos ortogonales ni están calibradas. No medir proporciones ni escalarlas. No descargar, quitar marcas de agua, redistribuir ni usar como texturas: los derechos no están aclarados. Se necesita consultar originales de diario o conseguir material con permiso.

## Nuevas pistas de documentación GM/Nova 1968

Se identificaron tres manuales complementarios en fichas comerciales; ninguno fue inspeccionado y ninguno constituye documentación local de GM Argentina:

- **Factory Assembly Instruction Manual 1968**, reimpresión identificada como OEM 3918850, 381 páginas. La descripción enumera montaje de carrocería al bastidor, frame, suspensión, frenos, dirección, ruedas/neumáticos, chapa, parrilla/radiador, paragolpes, electricidad y opciones. Potencialmente útil para despiece y relaciones entre conjuntos. Fuente: https://www.faxonautoliterature.com/1968-Chevy-II-Nova-Bound-Factory-Assembly-Manual-Reprint.
- **Chassis Service Shop Manual 1968**. La ficha anuncia dimensiones de bastidor, procedimientos de servicio y esquemas eléctricos. Útil como referencia de arquitectura inferior del Nova 1968, no para transferir cotas al Chevy argentino sin corroboración. Fuente: https://www.classicnova.ca/holiday-gifts/books-manuals-dvd-3086/service-shop-manuals-3094/nova-chevy-ii-chassis-service-shop-manual-1968.
- **Fisher Body Service Manual 1968**. La ficha anuncia alineación/tolerancias de carrocería, puertas, cristales, molduras e interior. Potencialmente útil para mecanismos y ensamblaje, pero no demuestra identidad completa con la carrocería local. Fuente: https://www.ecklers.com/nova-fisher-body-service-manual-1968-85-181544-1.html.

Las tres referencias son comerciales/reimpresiones; no se adquirieron ni inspeccionaron. No se localizaron copias gratuitas con derechos claros. No comprar ni incorporar sin autorización del usuario. Sus descripciones no permiten derivar medidas ni procedimientos específicos. El manual local anunciado como Opus 78 sigue sin validación: la ficha visible declara fecha de edición 1972 y no muestra un enlace directo al PDF.

## Pistas de manuales Chevrolet argentinos y control de edición

Auto-mobilia, librería argentina de bibliografía automotriz, ofrece en su catálogo:
- **Chevrolet Chevy Malibú 1978 — Guía del Dueño**, descrita como manual de 200 páginas con operación, conservación y especificaciones de servicio. Prioridad para localizar controles, instrumental, denominaciones y equipamiento de la gama; corresponde al sedán Malibú y no debe suponerse idéntica a la Coupé Serie 2. Ficha: https://www.auto-mobilia.com.ar/productos/chevrolet-chevy-malibu-1978-guia-del-dueno/.
- **Chevrolet Chevy SS-Coupé — Manual Reparaciones y Ajustes**, descrito como 129 páginas con motor, caja, diferencial, datos técnicos y pares de apriete. No se identifica año/edición y no se anuncia cobertura de carrocería. Ficha: https://www.auto-mobilia.com.ar/productos/chevrolet-chevy-ss-coupe-manual-reparaciones-y-ajustes-s3gzm/.

No se compraron ni inspeccionaron. Antes de utilizarlos, solicitar tapa, página legal, índice y páginas de interés; confirmar originalidad, editorial y año. No inferir geometría de carrocería desde el manual mecánico.

También se localizó una copia digital estadounidense de *1978 Chevrolet Passenger Car and Light Truck Unit Repair Manual*. La URL dice ST_333_78, pero la portada extraída indica **ST 333-76**. El prólogo describe overhaul de componentes mayores para Chevrolet 1978 (incluido Nova y Malibu), no servicio completo ni carrocería. La discrepancia de número debe resolverse antes de citarla como ST 333-78. No transferir sus datos al Chevy argentino sin cotejo. URL: https://www.73-87chevytrucks.com/techinfo/7387CKMans/Unit_Repair/ST_333_78_1978_Chevrolet_Passenger_Car_and_Light_Truck_Unit_Repair_Manual.pdf. La copia online no autoriza redistribución.

## Orden de modelado

1. Bloquear envolvente general, suelo y cuatro ruedas con posición de ejes respaldada por referencia.
2. Construir carrocería exterior: bajos, frente, capó, guardabarros, puertas, techo hardtop, parabrisas, luneta, cuarto trasero y baúl.
3. Revisar frontal, trasera, ambos laterales, superior y tres cuartos antes de subdividir.
4. Añadir cristales, marcos, burletes, parrilla, paragolpes y ópticas.
5. Crear interior de volúmenes completos: tablero, consola, butacas, plazas traseras, paneles, volante y pedales.
6. Modelar mecánica visible: motor 250 7B, caja, cardán, diferencial, suspensión, frenos y escape; priorizar las partes que puedan verse en juego.
7. Incorporar rasgos Opus 78 confirmados: franjas bajas, faros auxiliares, tapizados/tablero y emblemas de la unidad patrón.
8. Separar piezas móviles y preparar pivotes; mantener componentes no animados unidos para reducir draw calls.
9. Revisar escala, normales, topología, nombres, origen, colisiones y exportación de prueba.

## Pautas de fidelidad

- Motor de referencia: Chevrolet 250 7B, 4.097 cm³, seis cilindros en línea; 170 HP SAE a 4.400 rpm según Test del Ayer.
- Llantas publicadas: disco perforado 10 x 6 pulgadas. Neumático 7.34 x 14 aparece en fuente secundaria; verificar la unidad patrón.
- Frenos: disco delantero de 277,6 mm y tambor trasero.
- Suspensión delantera independiente con resortes helicoidales; trasera de eje rígido con elásticos semielípticos.
- No añadir dirección asistida, A/A, antena eléctrica o transmisión automática como estándar; deben ser variantes configurables.

## Rendimiento objetivo

- Conservar un maestro de alta calidad independiente del asset de juego.
- Crear LODs y colisiones simples para el juego; no usar la geometría de motor/interior en todos los niveles de distancia.
- Separar interior detallado para cámara cercana y variante simplificada para tráfico lejano.
- Materiales compartidos y texturas optimizadas; no basar el realismo en texturas fotográficas sin licencia.
- Validar en el hardware objetivo modesto; medir antes de aumentar polígonos, sombras o materiales.

## Criterios de aceptación del blockout

- [ ] La unidad patrón y su configuración están identificadas.
- [ ] Cotas globales introducidas en metros sin errores de conversión.
- [ ] Centros de ejes, ruedas y diámetro de rodado respaldados por referencias.
- [ ] Silueta coincide en seis vistas y tres cuartos.
- [ ] Frente, techo, línea de cintura, puertas, luneta y cola corresponden a Opus 78.
- [ ] No hay mezcla con piezas de años anteriores o posteriores.
- [ ] Se documentan todas las estimaciones y discrepancias.
- [ ] Archivo .blend abre correctamente y se conserva editable.

## Entregables previstos

- Source/VEH_CAR006_Chevy_Serie2_Opus78_Blockout.blend
- References/manifest.csv
- README.md con evidencia, cotas y discrepancias.
- Capturas de control: frontal, trasera, ambos laterales, superior y tres cuartos.

Estos son destinos esperados, no archivos ya creados. El blockout solo podrá marcarse como existente después de inspeccionar el .blend y las vistas de control.

## Preparación de escena — script de referencias

Script disponible: scripts/blender/setup_chevy_opus78_reference_scene.py.

El script prepara una colección no destructiva con:
- unidades métricas y escala 1:1;
- datum longitudinal en la estación del eje trasero (X=0);
- estación delantera en X=2,819 m, según la batalla publicada;
- marcadores de trocha delantera y trasera según las cifras publicadas;
- línea central y líneas de estación de ejes;
- propiedades de escena con cotas generales publicadas.

**Límites deliberados:** los marcadores son de vista en planta. Su Z=0 es un plano de dibujo, no la altura real de los cubos. El script no asigna radio de neumático, altura de cubos, voladizos, ubicación longitudinal de la carrocería ni contorno de paneles. Tampoco crea geometría del vehículo. Es un andamiaje de medición para no inventar proporciones.

Ejecución: abrir Blender, pestaña Scripting, cargar el archivo .py, ejecutar y revisar la colección CAR006_REFERENCE_DATUMS. Guardar manualmente el archivo como Source/VEH_CAR006_Chevy_Serie2_Opus78_ReferenceSetup.blend solo después de inspeccionar la escena. El nombre es una ruta prevista, no un archivo existente.

Validación pendiente: ejecutar en una versión de Blender disponible, comprobar que los objetos se crean sin errores, guardar y reabrir el .blend, y revisar las vistas ortográficas. La sintaxis del script puede validarse fuera de Blender, pero eso no demuestra compatibilidad de ejecución con la API bpy.


## Referencia Fisher Body 1969 — alcance de uso

Fuente: 1969 Fisher Body Service Manual, parte 8700351, portada fechada agosto de 1968. Copia digital: https://autohistorypreservationsociety.org/wp-content/uploads/1969-FISHER-Service-Manual-Body-Manual-Pg-1-693.pdf

Secciones potencialmente útiles:
- Sección 3, *Underbody*: puntos maestros de medición, referencias de largueros, soportes de carrocería y cotas horizontales/verticales de Nova/Acadian X-body.
- Sección 4, *Stationary Glass*: procedimientos de extracción, instalación y sellado de cristales fijos.
- Secciones 5–8: frente, puertas, cuartos traseros y tapa del compartimiento posterior.
- Secciones 14–17: tapizados, asientos, electricidad y molduras.

**Límite de transferencia:** manual de 1969 para vehículos estadounidenses/canadienses; no acredita identidad dimensional con la Chevy argentina ni con la Serie 2 Opus 78. Las cotas inferiores sirven como referencia metodológica y comparativa, no para ubicar directamente los paneles de la unidad argentina. La batalla local de 2.819 mm no demuestra igualdad de plataforma en todos los puntos.

No escalar capturas del PDF ni usar sus ilustraciones como planos locales. Para geometría exterior siguen faltando vistas ortogonales argentinas y cotas de centros de rueda, voladizos y contornos de cristales.
