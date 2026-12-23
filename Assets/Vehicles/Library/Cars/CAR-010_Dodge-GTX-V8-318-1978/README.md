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
| Batalla | **2.810 mm** | D3 (110,6 pulgadas = 2.809 mm) | DOCUMENTADO; ver contradicción 1 |
| Suma de voladizos | 2.214 mm | Cálculo: largo − batalla | Reparto PENDIENTE |
| Peso | 1.590 kg | D1 | DOCUMENTADO para 1970 |
| Llantas | 14 pulgadas | D2 | DOCUMENTADO para 1976 |
| Trochas, neumáticos, despeje | — | — | PENDIENTE |

## 4. Mecánica

| Elemento | Dato | Fuente |
|---|---|---|
| Motor | V8 318, 5.210 cm³ (99,3 × 88 mm), válvulas a la cabeza, botadores hidráulicos | D1 |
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

1. **Batalla.** Wikipedia [D6] da 2.910 mm. D3 da 110,6 pulgadas (2.809 mm), que coincide con los 2.810 de esta ficha. Se mantiene 2.810.
2. **Potencia.** 212 CV en 1970 [D1]; 224 CV en otra nota sobre la unidad de 1970 [D7]; 230 en la última etapa [D2, D4].
3. **Aceleración 0–100.** D1 da 13,8 s en el texto y 10,2 s en su tabla. Además, esa tabla llama «seis cilindros en línea» al motor V8. No usar esas cifras para ajustar la física.

## 9. Fuentes (consulta: 23-12-2026)

| Ref. | Fuente | Cómo se revisó |
|---|---|---|
| D1 | Parabrisas, prueba de diciembre de 1970 republicada: https://parabrisas.perfil.com/noticias/clasicos/asi-probabamos-al-dodge-polara-test-prueba-de-manejo.phtml | Página consultada |
| D2 | Parabrisas, GTX V8 de 1976: https://parabrisas.perfil.com/noticias/novedades/mira-este-impecable-dodge-gtx-v8-de-1976.phtml | Página consultada |
| D3 | Motales: https://motales.com/cars/Dodge/GTX.php | Solo extracto del buscador |
| D4 | Los Andes, 05-08-2021: https://www.losandes.com.ar/mas-deportes/dodge-gtx-un-auto-que-dejo-su-marca | Página consultada |
| D5 | For B Bodies Only, copia de Wikipedia en español: https://www.forbbodiesonly.com/moparforum/threads/argentina-gtx.168884/page-2 | Página consultada |
| D6 | Wikipedia: https://www.Wikipedia.org/wiki/Dodge_GTX | Solo extracto |
| D7 | Parabrisas, colección: https://parabrisas.perfil.com/noticias/novedades/dodge-gtx-v8-coleccion-argentina-impecable-autos.phtml | Solo extracto |

Citadas en la versión anterior y no revisadas en esta sesión:

- Autocosmos: https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2024/11/07/autos-clasicos-de-argentina-linea-dodge
- Autohistoria: https://autohistoria.com.ar/marcas-de-autos/dodge/
- Targasport: https://www.targasport.com.ar/articulos/dodge-gtx-rugido-v8-del-otro-auto-argentino/
- Test del Ayer: https://www.testdelayer.com.ar/dodgegtx.htm
- FIA, homologación 1615 (competición): https://historicdb.fia.com/sites/default/files/car_attachment/1601081701/homologation_form_number_1615_group_2.pdf

La ficha FIA es la mejor pista para trochas y cotas de carrocería, porque suele traerlas medidas.

## 10. Derechos

Fotos, folletos y textos de terceros se usan solo para consulta. No se copió ninguna imagen al repositorio y ninguna fuente tiene licencia abierta identificada. Emblemas y logotipos: modelar la forma solo si se confirma el derecho de uso. Detalle en [References/manifest.csv](References/manifest.csv).

## 11. Antes de pasar a `reference_ready`

- [ ] Folleto o manual Chrysler Fevre 1978.
- [ ] Confirmar butacas, consola y tapizado de 1978.
- [ ] Trochas, neumáticos y voladizos: empezar por la ficha FIA.
- [ ] Vistas frontal, trasera, laterales, interior y vano motor de una unidad 1978.
- [ ] Foto porteña fechada entre 1977 y 1979.
