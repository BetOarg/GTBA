# CAR-013 — Dodge 1500 M 1.8 Rural 1978

**Estado de catálogo corregido:** `research`. Investigación y script disponibles; GLB generado y validado no confirmados.

## Identificación y datos
- Variante: Rural M 1.8, no sedán.
- Cotas preliminares transcritas: 4.267 × 1.588 × 1.365 mm; batalla 2.489 mm; trochas 1.290/1.303 mm.
- Fuente dimensional secundaria: folleto Chrysler Fevre transcrito por Archivo de autos; cotejo con original pendiente.
- Prueba contemporánea: *Corsa* N.º 643, septiembre de 1978.
- Rasgos a cotejar: techo extendido, portón trasero, luneta con desempañador/limpialuneta, grupos ópticos y parrilla de la variante 1978.
- Ficha: [Dodge 1500 Rural 1978](../../../../../docs/unreal/dodge-1500-rural-1978-blockout.md).

## Producción
- Script: `scripts/generate_dodge_1500_rural_1978.py`.
- GLB: **no confirmado como generado**.
- Importación Unreal: pendiente.
- Dimensiones y componentes del script no se consideran resultados hasta ejecutar y validar el GLB.

## Próximos pasos
1. Obtener vistas frontal, lateral, trasera y tres cuartos de una Rural 1978.
2. Cotejar el folleto original para fijar dimensiones.
3. Ejecutar el generador y reabrir el GLB.
4. Revisar interior, portón, bisagras, limpialuneta y desempañador.
5. Añadir UV/materiales, LOD, colisiones y prueba Unreal.

## Derechos

No hay imágenes ni documentos de terceros copiados en este repositorio para esta ficha. Las fuentes enlazadas son de consulta: no se identificó una licencia que permita redistribuirlas o usarlas como textura.


---

# Identidad visual 3D — CAR-013 Dodge 1500 M 1.8 Rural 1978

## Decisión de modelado
CAR-013 es una carrocería rural de cinco puertas propia, no un sedán con baúl alargado. Debe tener malla separada del Dodge 1500 sedán. El frente puede compartir piezas de la línea argentina 1978, pero no congelar esa compatibilidad hasta comparar fotografías del sedán y la Rural.

## Rasgos visuales documentados en fuentes argentinas
- Carrocería familiar con techo extendido, paños laterales de carga, luneta posterior y portón trasero propio.
- La versión argentina no tenía ventilete en las puertas delanteras, a diferencia del Chrysler Avenger europeo de referencia.
- Los faros traseros de la Rural argentina eran distintos de los del sedán y de las versiones europeas/brasileñas.
- Los grupos ópticos traseros se ubicaban a ambos lados de la carrocería, sobre los parantes laterales del portón; no llevaban las molduras del sedán.
- El portón trasero se importaba desde Gran Bretaña, según la fuente argentina.
- La luneta trasera incorporaba desempañador eléctrico y limpialuneta accionado desde el tablero.
- El portón usaba barras de torsión para facilitar apertura/cierre; la zona de carga tenía listones longitudinales cromados y piso alfombrado.
- El asiento trasero se plegaba en distintas posiciones y el cojín podía retirarse; son elementos interiores funcionales y visibles.

## Diferencias de malla/kit
- Rural frente a sedán CAR-012: malla distinta por techo, paños laterales, portón, luneta y volumen de carga.
- Grupo óptico trasero Rural: pieza propia; no reutilizar luces del sedán.
- Portón importado y bisagras/barras de torsión: geometría propia, con cinemática de apertura.
- Frente 1978: tratar como kit compartido solo si la comparación visual demuestra que las piezas coinciden.
- Caja automática opcional, motor M 1.8 o transmisión no generan variantes de carrocería.

## Referencias visuales argentinas localizadas
- Archivo de autos — La rural del Milqui: https://archivodeautos.wordpress.com/2014/12/01/la-rural-del-milqui/ (reproducciones del folleto Chrysler Fevre 1978: exterior, portón, luneta, asientos, tablero y esquema de plegado; describe faros traseros y portón).
- Archivo de autos — Dodge 1500 M 1.8 y Rural presentados en 1978: https://archivodeautos.wordpress.com/2021/07/05/dodge-1500-m-18-y-dodge-1500-rural-presentados-en-el-ano-1978/ (contrasta versión argentina con europea/brasileña y confirma ausencia de ventiletes y ópticas traseras locales).
- Archivo de autos — Dodge 1500 M 1.8 1978: https://archivodeautos.wordpress.com/2021/02/17/dodge-1500-m-18-1978/ (folleto Chrysler Fevre y rediseño del sedán 1978; usar solo para comparar el frente, no para transferir carrocería rural).
Las imágenes son reproducciones de un folleto argentino y están sujetas a derechos; no copiarlas ni usarlas como textura.

## Faltantes
- La referencia del folleto permite reconocer portón, interior trasero, luneta y ópticas traseras, pero faltan vistas ortogonales frontal y lateral de alta resolución.
- Falta confirmar si la trompa Rural coincide pieza por pieza con el sedán M 1.8 1978.
- Faltan cotas de paneles, radios de luneta, marco del portón, posición exacta de bisagras y geometría de paragolpes.
- No se ha inspeccionado una unidad original conservada con procedencia documentada.

## Estado
DOCUMENTADO para carrocería rural, portón, disposición de luces traseras, ausencia de ventiletes y elementos del interior. PENDIENTE para geometría fina, frente compartido y vistas ortogonales. No hay GLB validado.
