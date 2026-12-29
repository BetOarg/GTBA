# CAR-014 — Fiat 600 S argentino (1977–1982)

**Estado de catálogo:** `research`. Variante argentina de 1978 identificada a nivel histórico y mecánico preliminar; modelado 3D y cotejo visual por unidad pendientes.

## Identificación de la variante objetivo

- Familia: Fiat 600 nacional, sedán de dos puertas con motor trasero.
- Variante para GTBA 1978: **Fiat 600 S**, introducida en Argentina en 1977 y vigente durante el año de ambientación.
- Fabricación nacional iniciada el 8 de abril de 1960 en Caseros. Fiat/Stellantis describe el desarrollo local de estampados y componentes mecánicos en Argentina.
- El 600 S sustituyó al 600 R en julio de 1977 según Stellantis y Carburando; Archivo de autos reproduce el anuncio de Fiat Concord de agosto de 1977 sobre el inicio de producción. No fijar un único día de cambio de serie.
- Mantener separados los 600 inicial, D, E, R y S. No trasladar al S la parrilla, paragolpes, molduras, ruedas o mecánica de un R.

## Especificación mecánica: datos y discrepancias

- Motor trasero longitudinal, cuatro cilindros en línea, refrigerado por aire.
- Variante S: motor Fiat tipo **100 R7.038**, derivado del 100 R2.038 del Fiat 133, pero no idéntico.
- Cilindrada documentada: **843 cm³**. La carrera y relación de compresión difieren del motor 903 cm³ del Fiat 133.
- Relación de compresión publicada para el 600 S: **7,4:1**, asociada al uso de nafta común.
- Potencia: la reproducción argentina del artículo de *La Prensa* de 15-08-1977 y Autocosmos indican **32 CV DIN**. Algunas fichas retrospectivas publican cifras diferentes (34/38 CV y, en una nota de Carburando, incluso 866 cm³). No adoptar esas cifras sin documento primario que explique norma de medición, unidad o error de transcripción.
- Cigüeñal con sentido de giro inverso respecto de motores convencionales, rasgo compartido con la familia derivada del Fiat 133; verificar orientación y montaje con manual de taller.
- Caja manual de cuatro marchas; tren motriz y refrigeración deben cotejarse con manual argentino del 600 S.
- La incorporación de alternador en lugar de dínamo aparece como novedad de la serie S en fuentes argentinas. Confirmar amperaje, regulador y disposición exacta con documentación de fábrica.

## Rasgos exteriores que identifican al S

Fuentes argentinas de Fiat/Stellantis describen:
- paragolpes de sección en U, sin defensas tradicionales, con uñas de goma;
- eliminación de ornamentaciones cromadas de la carrocería;
- escudo/parrilla frontal negro, con filetes cromados y emblema Fiat central;
- evolución de colores y terminaciones a lo largo de la producción.

La cantidad y disposición exacta de filetes, el diseño del emblema, llantas, aros de ópticas, luces traseras y molduras deben verificarse en una unidad argentina de 1977–1978. No aplicar los cambios de terminación plástica de 1981 a la unidad 1978.

## Referencias visuales argentinas

El manifiesto `References/manifest.csv` separa:
- fuente institucional del fabricante argentino;
- prueba y noticia de época reproducidas por archivos argentinos;
- historia técnica argentina retrospectiva;
- clubes y localizadores de unidades supervivientes.

Los anuncios de MercadoLibre son pistas para localizar unidades y ángulos. Títulos, años y estado son declaraciones de vendedores. No se consideran galerías inspeccionadas salvo registro explícito. No descargar, copiar ni redistribuir fotografías sin autorización o licencia compatible.

## Criterio de modelado para GTBA

- Unidad patrón inicial: Fiat 600 S argentino de serie 1977–1978, sin accesorios de restauración moderna.
- Priorizar silueta compacta, proporciones de carrocería, capot delantero, techo, puertas, guardabarros, portón trasero del vano motor, paragolpes U, escudo frontal y ruedas.
- Modelar interior, tablero, volante, butacas, tapizados, instrumental y mandos únicamente tras cotejar material argentino de época.
- Motor trasero, ventilación/refrigeración, vano y compartimiento delantero deben corresponder al S nacional, no al Fiat 133.
- Registrar por separado modificaciones de unidades supervivientes: llantas, escape, carburador, volante, butacas, pintura, accesorios y preparación deportiva.
- No usar fotos de referencia como texturas ni copiar marcas/emblemas protegidos como archivos de terceros.
- Blender source, GLB/FBX, materiales, UV, colisiones, LOD, importación Unreal y QA: pendientes. No hay modelo 3D de producción confirmado.

## Estado de investigación

- [x] Confirmar que CAR-014 es la familia Fiat 600 y que el S corresponde al año 1978.
- [x] Registrar cronología de lanzamiento nacional y transición R → S.
- [x] Registrar la identificación del motor 100 R7.038 y cilindrada 843 cm³.
- [x] Documentar discrepancias de potencia/cilindrada entre fuentes secundarias.
- [x] Incorporar fuentes argentinas de fabricante, prensa histórica, archivo y clubes/localizadores.
- [ ] Obtener manual de taller y folleto argentino original del Fiat 600 S.
- [ ] Confirmar potencia, carburador, compresión y sistema eléctrico con documentación primaria.
- [ ] Inspeccionar una unidad argentina 1977–1978 y registrar vistas frontal, trasera, laterales, tres cuartos e interior.
- [ ] Separar cambios 1977–1980 de las modificaciones de 1981–1982.
- [ ] Obtener cotas verificadas y completar hoja dimensional.
- [ ] Crear y validar modelo 3D propio.

## Derechos

No se incorporan fotografías, texturas, logotipos ni documentos de terceros al repositorio. Los enlaces son fuentes de consulta. La disponibilidad pública de una fotografía no concede derechos para copiarla, redistribuirla o utilizarla como textura en el juego.


---

# Identidad visual 3D — CAR-014 Fiat 600

## Decisión de modelado
El objetivo 1978 es un Fiat 600 S argentino. Se necesita una malla base de la carrocería S y un conjunto de piezas visuales que la distingan de la serie R anterior. No se crearán modelos separados por cilindrada, potencia, compresión, alternador ni otras diferencias mecánicas.

## Diferencias visuales que sí importan
- **600 R frente a 600 S:** el S usa paragolpes de sección U con uñas de goma, elimina ornamentaciones cromadas y presenta tratamiento negro de parrilla/escudo frontal. Esto justifica un kit visual S frente al R; confirmar detalles de emblema, filetes y piezas pequeñas con fotos argentinas fechadas.
- **600 E frente a series anteriores:** la transición de puertas delanteras de apertura inversa a puertas de apertura convencional cambia el corte de chapa y la geometría de puertas; requiere geometría distinta cuando se represente esa serie.
- **Series inicial/D/E/R:** no crear una malla por cada denominación hasta disponer de una comparación argentina de faros, parrilla, paragolpes, molduras, cola y puertas. Documentar solo cambios observados.

## Base 1978
- Carrocería: sedán dos puertas, motor trasero.
- Frente: escudo/parrilla negra con filetes y emblema central según las fuentes argentinas del S.
- Paragolpes: perfil U y uñas de goma.
- Cromados: ornamentación de carrocería reducida/eliminada respecto de series anteriores.
- Ruedas, aros de ópticas, luces traseras y emblemas: PENDIENTE de cotejo visual de una unidad 1977–78 original.

## No crear variantes por
843 cm³, potencia, carburación, relación de compresión, sentido de giro del cigüeñal, alternador/dínamo u otros cambios no visibles.

## Evidencia visual localizada
- Fiat/Stellantis Argentina y publicaciones argentinas de época identifican los cambios de serie S.
- Archivo de autos reproduce publicidad argentina de 1977.
- Clubes y anuncios argentinos sirven como localizadores de sobrevivientes; una unidad restaurada no demuestra originalidad de cada pieza.
- Faltan fotografías verificadas y fechadas de frente, cola, ambos laterales e interior de una unidad original 1977–78 con vistas comparables.

## Estado
**DOCUMENTADO parcialmente.** Hay referencia argentina para los rasgos principales del S; faltan detalles visuales de cierre. No hay geometría ni GLB validado. No declarar SIN REFERENCIA total: la referencia existe, pero es incompleta.
