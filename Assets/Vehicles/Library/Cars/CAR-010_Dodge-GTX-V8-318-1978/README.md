# CAR-010 — Dodge GTX Coupé V8 318 (1978)

**Estado:** research. **Evidencia:** DOCUMENTADO con fuentes secundarias y una prueba de época de 1970. **Circulación en CABA en 1978:** PENDIENTE. **Modelo 3D:** no existe.

**Rol:** coupé deportiva contemporánea. **Nivel objetivo:** B; A si se elige como vehículo conducible.

## 1. Qué se modela

- Coupé hardtop de 2 puertas, Chrysler Fevre Argentina, planta San Justo.
- Unidad patrón propuesta: GTX V8 318, año-modelo 1978, caja manual de 4 marchas.
- Fin de producción de las coupés: 1979 [D4].
- Separar de la GTX inicial de seis cilindros, de la RT (CAR-011) y de la Polara Coupé (CAR-103). No usar sus parrillas, insignias ni accesorios.

## 2. Evolución que afecta al modelo

| Año | Cambio | Fuente | Estado |
|---|---|---|---|
| 1970 | V8 de 212 CV a 4.400 rpm, origen mexicano | D1 | DOCUMENTADO en prueba de época |
| 1972 | Queda solo con V8; nueva parrilla | D5 | HIPÓTESIS |
| 1973 | Compresión de 8,5 a 8,8:1 y 230 HP SAE | D5 | HIPÓTESIS para el año; los 230 HP de la última etapa figuran también en D4 |
| 1974 | Motores importados de Canadá | D2, D5 | DOCUMENTADO |
| 1974 | Butacas y tapizado nuevos, llantas cromadas, insignia GTX en guardabarros traseros | D5 | HIPÓTESIS |
| 1978 | Butacas más anchas, consola central y tapizado nuevos | D5 | HIPÓTESIS: es el dato clave de la unidad patrón y falta folleto |

D5 es un foro que copia Wikipedia en español. No alcanza para elevar un dato por sí solo.

## 3. Cotas para el blockout

| Cota | Valor | Fuente | Estado |
|---|---:|---|---|
| Largo | 5.024 mm | D3, D6 | DOCUMENTADO, coinciden |
| Ancho | 1.904 mm | D3 (75 pulgadas) | DOCUMENTADO |
| Alto | 1.425 mm | Ficha anterior; D3 da 56 pulgadas (1.422 mm) | DOCUMENTADO |
| Batalla | **2.819 mm** | D8, D9 | DOCUMENTADO en homologación FIA 1615 (base 1971); sustituye la cifra secundaria de 2.810 mm |
| Suma de voladizos | 2.214 mm | Cálculo: largo − batalla | Reparto PENDIENTE |
| Peso | 1.590 kg | D1 | DOCUMENTADO para 1970 |
| Llantas | 14 pulgadas | D2 | DOCUMENTADO para 1976 |
| Trocha delantera | 1.435,1 mm | D9 | DOCUMENTADO en homologación FIA 1615 (base 1971) |
| Trocha trasera | 1.460,5 mm | D9 | DOCUMENTADO en homologación FIA 1615 (base 1971) |
| Neumáticos y despeje | — | — | PENDIENTE para la unidad 1978 |

## 4. Mecánica

| Elemento | Dato | Fuente |
|---|---|---|
| Motor | V8 318, 5.210 cm³ (99,31 × 84 mm), válvulas a la cabeza, botadores hidráulicos | D1 |
| Potencia 1978 | 230 HP SAE, valor de trabajo | D2 (1976), D4 |
| Carburador | Holley 7227 | D2 (1976) |
| Caja | Manual de 4 marchas al piso; reversa con gatillo en la palanca | D1 |
| Embrague | Monodisco seco, 266,7 mm | D1 |
| Suspensión delantera | Independiente, barras de torsión | D1 |
| Suspensión trasera | Elásticos semielípticos | D1, D2 |
| Frenos | Discos adelante, tambores atrás, servo y doble circuito | D1 |
| Carrocería | Autoportante | D1 |
| Prestaciones 1970 | Unos 190 km/h | D1 |
| Relaciones de caja y diferencial | — | PENDIENTE |

## 5. Exterior

- Silueta hardtop sin parante central, cola larga y baúl grande.
- Frente de la etapa posterior a 1972. Dibujo exacto de la parrilla 1978: PENDIENTE.
- Techo vinílico: documentado para la GTX en general [D3]; su uso en 1978 está PENDIENTE.
- Ópticas traseras, molduras, insignias y diseño de llanta 1978: PENDIENTE.

## 6. Interior

- Instrumental 1970: velocímetro de 20 a 240 km/h con parcial, tacómetro chico y algo tapado, presión de aceite, temperatura, amperímetro y combustible [D1].
- Butacas delanteras individuales y reclinables; atrás entran tres personas [D1].
- Unidad 1976: tablero en símil madera con símil cuero negro, aire acondicionado, calefacción y radio [D2]. Es una unidad en venta: el equipo pudo ser opcional.
- Para 1978, consola y butacas cambian según D5. No modelar el interior final con las referencias de 1970 o 1976.

## 7. Despiece para Blender

1. Carrocería, capó, puertas y tapa de baúl.
2. Vidrios y marcos hardtop.
3. Parrilla, ópticas, insignias y paragolpes.
4. Motor V8, admisión, filtro, escape y vano.
5. Caja, cardán y eje trasero.
6. Barras de torsión delanteras y elásticos traseros.
7. Cuatro ruedas con pivote propio en el centro.
8. Interior: butacas, asiento trasero, tablero, volante, consola, palanca, pedales y paneles.

## 8. Contradicciones

1. **Batalla.** La ficha FIA 1615 indica 2.819 mm (111 pulgadas); se adopta esa cota en lugar de la cifra secundaria de 2.810 mm. Wikipedia [D6] publica 2.910 mm, incompatible con la homologación. La ficha FIA corresponde a la GTX homologada en 1971 y es base dimensional, no prueba de que todas las cotas se mantuvieran idénticas en 1978.
2. **Potencia y alimentación.** Las fuentes citan 212 CV para 1970 [D1], 224 CV para otra unidad de 1970 [D7] y 230 HP para una etapa posterior [D2, D4]. No hay aquí una ficha primaria específica de la GTX 1978 que cierre potencia, carburador y compresión. La homologación 1615 refleja una configuración base de 1971 (Carter BBD y 8,5:1), mientras que D2 describe una unidad de 1976 con Holley 7227. No transferir ninguno de esos componentes a la unidad 1978 sin fuente de año.
3. **Aceleración 0–100.** D1 da 13,8 s en el texto y 10,2 s en su tabla. Además, esa tabla llama «seis cilindros en línea» al motor V8. No usar esas cifras para ajustar la física.

## 9. Homologación FIA: base técnica y límites

La ficha FIA 1615 identifica la Dodge GTX argentina, grupo 2, motor V8 de 5.210 cm³ y homologación desde el 02-04-1971. La hoja dimensional registra batalla 2.819 mm, trocha delantera 1.435,1 mm, trasera 1.460,5 mm, largo 5.024,12 mm, ancho 1.904,49 mm y alto 1.425,95 mm. También describe carrocería autoportante de acero, dos puertas, suspensión delantera por barras de torsión, trasera por elásticos semielípticos, frenos de disco delanteros y tambor trasero, y motor 318 con diámetro 99,31 mm y carrera 84 mm [D8, D9].

**Límite de aplicación:** es la homologación de base de 1971, no un folleto ni ficha de fabricación del año 1978. Sus dimensiones son una referencia mucho más sólida que las fichas web secundarias, pero deben cotejarse con una unidad 1978 antes de congelar la geometría. El peso FIA de 1.430 kg excluye combustible y herramientas, mientras que los 1.590 kg de D1 corresponden a una prueba de carretera de 1970; no son mediciones directamente comparables. La homologación indica carburador Carter BBD 47495-BBD49595 y compresión 8,5:1 en su configuración de base; D2 describe una unidad 1976 con Holley 7227. No elegir el carburador ni la compresión de la unidad 1978 hasta conseguir documentación específica.

## 10. Fuentes (consulta: 23-12-2026)

| Ref. | Fuente | Cómo se revisó |
|---|---|---|
| D1 | Parabrisas, prueba de diciembre de 1970 republicada: https://parabrisas.perfil.com/noticias/clasicos/asi-probabamos-al-dodge-polara-test-prueba-de-manejo.phtml | Página consultada |
| D2 | Parabrisas, GTX V8 de 1976: https://parabrisas.perfil.com/noticias/novedades/mira-este-impecable-dodge-gtx-v8-de-1976.phtml | Página consultada |
| D3 | Motales: https://motales.com/cars/Dodge/GTX.php | Solo extracto del buscador |
| D4 | Los Andes, 05-08-2021: https://www.losandes.com.ar/mas-deportes/dodge-gtx-un-auto-que-dejo-su-marca | Página consultada |
| D5 | For B Bodies Only, copia de Wikipedia en español: https://www.forbbodiesonly.com/moparforum/threads/argentina-gtx.168884/page-2 | Página consultada |
| D6 | Wikipedia: https://www.Wikipedia.org/wiki/Dodge_GTX | Solo extracto |
| D7 | Parabrisas, colección: https://parabrisas.perfil.com/noticias/novedades/dodge-gtx-v8-coleccion-argentina-impecable-autos.phtml | Solo extracto |
| D8 | FIA Historic Database, Dodge GTX, homologación 1615: https://historicdb.fia.com/car/dodge-gtx | Ficha oficial de homologación; identifica país, cilindrada, grupo y vigencia |
| D9 | FIA, ficha de homologación 1615, Grupo 2: https://historicdb.fia.com/sites/default/files/car_attachment/1601081701/homologation_form_number_1615_group_2.pdf | Documento consultado; cotas, trochas, motor y componentes homologados para la base de 1971 |

Citadas en la versión anterior y no revisadas en esta sesión:

- Autocosmos: https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2024/11/07/autos-clasicos-de-argentina-linea-dodge
- Autohistoria: https://autohistoria.com.ar/marcas-de-autos/dodge/
- Targasport: https://www.targasport.com.ar/articulos/dodge-gtx-rugido-v8-del-otro-auto-argentino/
- Test del Ayer: https://www.testdelayer.com.ar/dodgegtx.htm
- FIA, homologación 1615 (competición): https://historicdb.fia.com/sites/default/files/car_attachment/1601081701/homologation_form_number_1615_group_2.pdf

La ficha FIA es la mejor pista para trochas y cotas de carrocería, porque suele traerlas medidas.

## 11. Derechos

Fotos, folletos y textos de terceros se usan solo para consulta. No se copió ninguna imagen al repositorio y ninguna fuente tiene licencia abierta identificada. Emblemas y logotipos: modelar la forma solo si se confirma el derecho de uso. Detalle en [References/manifest.csv](References/manifest.csv).

## 12. Antes de pasar a `reference_ready`

- [ ] Folleto o manual Chrysler Fevre 1978.
- [ ] Confirmar butacas, consola y tapizado de 1978.
- [ ] Trochas, neumáticos y voladizos: empezar por la ficha FIA.
- [ ] Vistas frontal, trasera, laterales, interior y vano motor de una unidad 1978.
- [ ] Foto porteña fechada entre 1977 y 1979.


---

# Identidad visual 3D — CAR-010 Dodge GTX V8 318 1978

## Decisión de modelado
El objetivo es una GTX V8 318 de 1978. No crear modelos separados por potencia, origen del motor, carburador, compresión o transmisión. Una unidad V8 y una GTX Slant Six solo requieren mallas distintas si se demuestra una diferencia de apariencia; el cambio de motor oculto no justifica otra carrocería.

## Rasgos visuales conocidos de la familia
- Coupé hardtop de dos puertas, con techo y estructura reforzada sin parante central convencional visible.
- La GTX de 1970 tiene una primera configuración de frente/cola; la publicidad argentina de 1976 muestra la evolución posterior y confirma que las ópticas traseras difieren de la primera versión.
- Las fuentes argentinas describen una actualización de parrilla a comienzos de la década y la publicidad de 1976 muestra la etapa posterior al rediseño de 1972.
- No trasladar automáticamente al año 1978 la parrilla, ópticas, insignias, llantas, techo vinílico o interior de una unidad 1970 o 1976.

## Referencias visuales argentinas localizadas
- Archivo de autos — GTX en publicidad de 1976: https://archivodeautos.wordpress.com/2025/08/22/dodge-gtx-en-una-publicidad-del-ano-1976/ (publicidad de Chrysler Fevre publicada en Siete Días el 01-10-1976; identifica que la unidad ya tiene el rediseño de 1972 y que las luces traseras difieren de 1970).
- Parabrisas — GTX V8 de 1976: https://parabrisas.perfil.com/noticias/novedades/mira-este-impecable-dodge-gtx-v8-de-1976.phtml (unidad anunciada/descrita como 1976; no es ficha de fábrica 1978).
- Test del Ayer — prueba Automundo/Corsa de 1970: https://www.testdelayer.com.ar/pruebas/dodge-gtx-v8.htm y https://testdelayer.com.ar/dodgegtx.htm (referencia de primera serie, no patrón 1978).
- Archivo de autos — cupé GTX de 1970: https://archivodeautos.blogspot.com/2014/04/la-cupe-gtx-de-dodge.html.
Estas fuentes son argentinas y permiten reconocer la familia y una evolución de 1976, pero no cierran la configuración estética 1978.

## Aviso de referencia faltante
**SIN REFERENCIA VISUAL ARGENTINA SUFICIENTE para congelar una Dodge GTX V8 318 1978.** En la investigación disponible no apareció una serie identificable de 1978 con vistas de frente, cola, ambos laterales e interior. Tampoco se encontró folleto Chrysler Fevre 1978 accesible y verificable que permita fijar parrilla, ópticas traseras, molduras, llantas, tapizados y consola de ese año.

La homologación FIA 1615 es una ficha técnica de base de 1971; no debe usarse como referencia visual ni como prueba de que cada panel se mantuvo igual en 1978. La publicidad de 1976 es una pista de la etapa anterior, no sustituto de la unidad objetivo.

## No crear variantes por
V8 318 frente a Slant Six, potencia, carburador, caja, diferencial, compresión o cifras de homologación si no se acredita una diferencia visible.

## Próximo paso
Buscar folleto/manual Chrysler Fevre 1978, fotografías argentinas fechadas y una unidad original identificable. Hasta entonces, mantener CAR-010 en research y no construir una malla histórica definitiva ni inventar el frente/cola 1978.

## Estado
PENDIENTE. Hay referencias parciales argentinas de 1970 y 1976; falta evidencia visual específica suficiente para 1978. No existe GLB validado.


## Ampliación de referencias argentinas (consulta 28-12-2026)

Se agregan cinco registros en `References/manifest.csv`: dos fuentes editoriales argentinas, un índice de clasificados de MercadoLibre Argentina, un material audiovisual del Club Dodge de la República Argentina y una nota argentina sobre actividad del club.

### Hallazgos históricos que sí se pueden sostener

- Targasport describe el lanzamiento de la GTX a fines de 1970, primero con Slant Six y luego con V8 318 mexicano de 212 HP; identifica la evolución de 1973 con parrilla plástica/chapa, nuevas butacas, tapizados y consola, y 230 HP a 4.400 rpm. También señala motores importados de Canadá desde 1974. Es una fuente secundaria argentina y no sustituye una ficha Chrysler Fevre específica de 1978.
- Autocosmos (07-11-2024) confirma que la línea Dodge argentina fue fabricada por Chrysler-Fevre entre 1968 y 1979, distingue Polara, Coronado, RT y GTX, y caracteriza la GTX como coupé de dos puertas sin marco de ventanillas. Resume las cifras de 212/230 CV según procedencia del V8 y la caja manual de cuatro marchas al piso.
- El material del canal oficial del Club Dodge presenta una conversación sobre la historia de las coupés Dodge en Argentina con socios del club. Se incorpora como fuente de contexto y posible vía para consulta experta, no como dato técnico primario.

### MercadoLibre Argentina: límites de la búsqueda

El índice consultado mostró GTX declaradas 1970, 1971, 1973 y 1974 en Quilmes, José C. Paz, Pilar, Río Cuarto y otras localidades. El extracto no mostró una unidad declarada 1978. No se inspeccionaron anuncios individuales ni galerías fotográficas; por tanto, no se atribuye a esas publicaciones ninguna cota, detalle de carrocería ni pieza específica de la unidad patrón 1978.

Índice: https://autos.mercadolibre.com.ar/coleccion/dodge-gtx-2-puertas

### Consecuencias para el modelo 1978

- Mantener como identidad objetivo la GTX V8 318 argentina, hardtop de dos puertas, distinta de la GTX Slant Six inicial, la RT y la Polara Coupé.
- El rediseño de 1973 sirve como base visual posterior a la primera GTX, pero todavía falta una referencia visual fechada de 1978 para congelar parrilla, insignias, molduras, llantas, butacas y consola.
- La procedencia canadiense del motor V8 desde 1974 está respaldada por la fuente secundaria consultada, pero no determina por sí sola el carburador, compresión, calibración ni potencia exacta de una unidad 1978.
- La homologación FIA 1615 sigue siendo una referencia dimensional/técnica de base 1971; no debe presentarse como especificación completa del año 1978.
- No se incorporaron fotografías, texturas, emblemas ni archivos audiovisuales al repositorio.

### Estado de referencia

- [x] Incorporar fuentes argentinas de historia y evolución de la GTX.
- [x] Incorporar una vía de contacto/consulta con el Club Dodge.
- [x] Registrar el índice de MercadoLibre con su alcance y limitaciones.
- [x] Mantener separadas las fuentes de 1970/1971/1973/1976 de la configuración objetivo 1978.
- [ ] Localizar y revisar una unidad superviviente declarada 1978.
- [ ] Obtener folleto, manual o ficha de Chrysler-Fevre Argentina 1978.
- [ ] Inspeccionar vistas exteriores e interiores de una unidad 1978.
- [ ] Confirmar carburador, compresión, caja, diferencial, butacas y consola para el año.
- [ ] Solicitar permiso antes de reutilizar fotografías de clubes o publicaciones.
