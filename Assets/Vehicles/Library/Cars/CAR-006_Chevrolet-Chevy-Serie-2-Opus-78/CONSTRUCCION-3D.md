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
| Largo máximo | 4,860 | 4.860 | Test del Ayer, road test Serie 2 1973; referencia de familia, no cota Opus 78 específica |
| Ancho máximo | 1,843 | 1.843 | Test del Ayer, Serie 2 1973; referencia de familia |
| Alto descargado | 1,398 | 1.398 | Test del Ayer, Serie 2 1973; referencia de familia |
| Alto cargado | 1,388 | 1.388 | Test del Ayer, Serie 2 1973; referencia de familia |
| Batalla | 2,819 | 2.819 | Test del Ayer, Serie 2 1973; referencia de familia |
| Trocha delantera | 1,5116 | 1.511,6 | Test del Ayer, Serie 2 1973; referencia de familia |
| Trocha trasera | 1,509 | 1.509 | Test del Ayer, Serie 2 1973; referencia de familia |
| Despeje | 0,172 | 172 | Test del Ayer, Serie 2 1973; referencia de familia |
| Peso en seco | — | 1.495 kg | Test del Ayer, Serie 2 1973; no usar como masa en orden de marcha |
| Capacidad de tanque | — | 68 l | Test del Ayer, Serie 2 1973 |
| Llantas | — | 10 × 6 pulgadas | Test del Ayer, Serie 2 1973; disco perforado |
| Neumáticos | — | 7.34 × 14 (designación publicada) | Test del Ayer, Serie 2 1973; no convertir a medida moderna ni inferir diámetro exterior |

**Control de discrepancias:** Test del Ayer publica 1.398 mm de altura descargada y 2.819 mm de batalla. Monkey Motor redondea a 1.400 y 2.820 mm, respectivamente. Para el datum preliminar se conserva la cifra más precisa del road test, sin presentar esa precisión como garantía de que la carrocería Opus 78 tenga exactamente las mismas cotas. Una ficha de Auto Archivo transcribe la altura como 13.980 mm; se considera un error tipográfico evidente y no se utiliza.

**Límite de transferencia:** el road test que contiene estas cifras corresponde a una Coupé Serie 2 1973 (revista *Corsa* n.º 398, diciembre de 1973), no a una Opus 78. Monkey Motor agrupa la Serie 2 entre 1973 y 1978, pero tampoco aporta un plano dimensional específico del último año. Por tanto, estas cifras son una envolvente inicial de familia para orientar la escena de referencia, no una certificación dimensional de la variante 1978.

Estas dimensiones no definen la posición de cada panel. No inventar voladizos, centros de ruedas, diámetro exterior de neumáticos, altura de cubos ni coordenadas de parabrisas. Obtenerlos de planos o vistas calibradas y registrar incertidumbre.

## Identificación de la variante y equipamiento de 1978

La denominación del catálogo debe leerse como **Chevrolet Chevy Coupé Serie 2, gama modelo 1978**. “Opus ’78” identifica la campaña/publicidad con la que GM Argentina presentó la gama 1978; no se ha encontrado evidencia de que fuera una denominación de modelo estampada como emblema independiente. Mantener el nombre histórico de catálogo CAR-006 por continuidad, pero en rótulos y documentación usar “Serie 2 — gama Opus ’78”.

La presentación de la gama fue en octubre de 1977 para el año-modelo 1978. La línea incluía Chevy Super y Malibú (sedanes) y Coupé Serie Dos. La nota contemporánea reproducida de *Corsa* n.º 595, noviembre de 1977, identifica a la Coupé Serie Dos como el tope de gama y permite fijar este equipamiento:

- Faros suplementarios de iodo: equipo estándar en la Coupé Serie Dos y Malibú; el Chevy Super era la excepción.
- Asientos traseros rediseñados, apoyabrazos laterales redimensionados, nuevo diseño de tablero y consola, preparados para incorporar pasacasete o pasa-magazines.
- Nuevos tapizados y colores de carrocería.
- Caja automática con palanca al piso: opcional para la Coupé Serie Dos.
- Dirección de potencia: opcional para toda la línea.
- Antena eléctrica: ofrecida como novedad/opción.
- Aire acondicionado: opcional para Coupé Serie Dos y Malibú.

**Regla de modelado:** no convertir los opcionales en equipamiento obligatorio. La unidad de referencia debe definir si lleva dirección hidráulica, aire acondicionado, antena eléctrica y caja automática. Hasta identificar una unidad patrón concreta, estos componentes se documentan como variantes configurables y no se fijan en la malla base.

La misma fuente de época confirma que las características básicas de la gama anterior se conservaron. No utilizar la descripción de una unidad restaurada para asumir que todas las Opus 78 llevaban la misma combinación de accesorios.

Fuentes:
- *Corsa* n.º 595, noviembre de 1977, transcripción y contexto: https://testdelayer.blogspot.com/2025/04/noticias-de-ayer-presentacion-de-la.html
- *Clarín*, recorte del 12-10-1977 y presentación en el Club Hípico Argentino: https://archivodeautos.blogspot.com/2025/09/presentacion-de-la-gama-chevy-1978-en.html
- *Archivo de autos*, publicidad de *Gente* del 27-10-1977: https://archivodeautos.blogspot.com/2014/08/el-opus-78-de-chevrolet.html
- Historia y variantes de la Chevy argentina: https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2025/07/17/autos-clasicos-de-argentina-chevrolet-chevy

## Referencias visuales y calibración

1. Usar como primera referencia visual el informe de Oldtimer de una unidad Opus 78 turquesa boreal: https://www.youtube.com/watch?v=8HAZixnIvTI. Revisar frontal, lateral, trasera, vano motor, ruedas, interior y asientos traseros en los segmentos indicados en la descripción.
2. Usar la publicación de Test del Ayer sobre otra unidad Opus 78 como contraste: https://testdelayer.blogspot.com/2016/05/chevy-serie-2-opus-78-de-gaston-amato.html.
3. Registrar cada captura en References/manifest.csv con autor, URL, fecha de consulta, variante observada, vista, perspectiva/distorsión y estado de derechos.
4. No usar capturas de video como ortofotos sin corregir perspectiva; son referencias visuales para identificar formas y piezas.
5. Si las referencias difieren, no promediar: registrar discrepancia y elegir unidad patrón con justificación.

## Auditoría de referencias visuales adicionales

Se incorporan estas referencias al expediente, con alcances distintos:

| Referencia | Qué aporta | Qué no permite afirmar |
|---|---|---|
| *Corsa* n.º 595, noviembre de 1977 | Identificación contemporánea de la gama 1978 y equipamiento estándar/opcional | No es un plano ortogonal ni aporta cotas de carrocería |
| *Clarín*, 12-10-1977 | Presentación contemporánea y material gráfico de la línea | La reproducción digital no está calibrada y sus derechos no habilitan redistribución |
| Test del Ayer, unidad de Gastón Amato, publicada 23-05-2016 | Fotos de una unidad anunciada como 1978 Opus SS 250 Plus; útil para comparar exterior, llantas, franjas y piezas | Está radicada en Mar del Plata; el texto del aviso es del vendedor, no una certificación independiente. El interior no estaba montado en esa publicación. No elegirla todavía como patrón definitivo |
| Oldtimer Car Garage, informe de una Opus 78 turquesa boreal/negra | Recorrido visual de frente y lateral, trasera/baúl, vano motor, ruedas, suspensión e interior | Unidad restaurada y filmada en perspectiva; no proporciona ortofotos ni prueba que todos los opcionales sean universales |
| AutoCosmos, historia de la Chevy argentina (17-07-2025) | Secuencia histórica y fotografías complementarias para contraste | No sustituye documentación GM ni distingue todas las piezas exclusivas de 1978 |

La referencia de Test del Ayer describe la unidad de Gastón Amato como “Modelo 1978 Opus SS 250 PLUS” y menciona manual original y calcomanías para colocar; también declara que el instrumental Orlan Rover estaba nuevo para colocar y que el interior no estaba montado. Por esa razón se conserva como **candidato de referencia exterior**, no como unidad patrón certificada.

El video de Oldtimer divide su inspección en segmentos: frente/lateral, trasera/baúl, motor, ruedas/suspensión e interior/asiento trasero. Es útil para identificar conjuntos y proporciones relativas, pero cada fotograma conserva perspectiva y distorsión de lente. No escalar capturas como si fueran planos.

Fuentes:
- Test del Ayer, unidad Gastón Amato: https://testdelayer.blogspot.com/2016/05/chevy-serie-2-opus-78-de-gaston-amato.html
- Oldtimer Car Garage, informe completo: https://www.youtube.com/watch?v=8HAZixnIvTI
- AutoCosmos, historia y galería: https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2025/07/17/autos-clasicos-de-argentina-chevrolet-chevy

**Resultado de la auditoría:** hay más referencias visuales para cotejo, pero ninguna fuente consultada aporta seis vistas ortogonales calibradas de la misma unidad Opus 78. Sigue faltando una unidad patrón documentada y las cotas de voladizos, centros de ruedas, radio de neumáticos, altura de cubos y geometría de cristales. No iniciar aún superficies de carrocería a escala final.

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

## Control de transferencia de cotas del Nova estadounidense

Se localizó una tabla de dimensiones del Chevrolet Nova 1968 para carrocería 2-door sedan que publica batalla de 111 pulgadas, largo total de 189,4 pulgadas, voladizo delantero de 29,8 pulgadas, trasero de 48,6 pulgadas, trochas de 59,0/58,9 pulgadas y ancho máximo de 72,4 pulgadas. Es una referencia de comparación del modelo de origen, no una ficha de la coupé argentina Serie 2 Opus 78.

La coincidencia de batalla (111 pulgadas = 2.819,4 mm) con la cota argentina de 2.819 mm no autoriza a transferir los voladizos ni la geometría exterior. La longitud publicada para la Chevy argentina es 4.860 mm, distinta de la cifra del Nova 2-door sedan; además, las publicaciones estadounidenses consultadas no son consistentes entre sí en ancho/altura y pueden usar carrocerías o criterios de medición distintos.

**Decisión:** usar el Nova 1968 solo para estudiar genealogía de arquitectura y localizar documentación Fisher/GM; no usar sus cotas de carrocería, cristales, voladizos, trochas ni paneles como dimensiones de la Chevy argentina. Las medidas locales del road test Serie 2 siguen siendo la referencia preliminar de familia, sujetas a confirmación para 1978.

Fuentes comparativas:
- Tabla de dimensiones Nova 1968, con variantes y códigos de medición: https://www.novaresource.org/dimensions.htm
- Folleto Chevrolet Chevy II/Nova 1968, especificaciones de época: https://xr793.com/wp-content/uploads/2017/08/1968-Chevrolet-Chevy-II-Nova.pdf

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
