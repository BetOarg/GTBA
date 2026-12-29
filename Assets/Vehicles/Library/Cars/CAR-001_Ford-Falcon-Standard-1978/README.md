# CAR-001 — Ford Falcon Standard sedán 1978

**Estado de catálogo:** `blockout` / `APPROXIMATED`. Existe concepto GLB low-poly y blockout interior; no es réplica final.

## Referencias y datos
- Dimensiones publicadas: 4.730 × 1.790 × 1.400 mm; batalla 2.780 mm; trochas 1.410/1.380 mm.
- Variante: Standard sedán, no Futura, Deluxe, Sprint, Rural ni Ranchero.
- Rasgos: faros circulares, parrilla vertical, manijas embutidas, espejo cuadrado, ventilas verticales en parante trasero.
- Fuente de ficha: [documentación detallada](../../../../../docs/unreal/falcon-1978-standard-modelo-conceptual.md).

## Archivos de producción
- Generador exterior: `scripts/generate_falcon_1978_standard.py`.
- Generador interior conceptual: `scripts/generate_falcon_1978_interior.py`.
- Entregables previos: paquetes GLB documentados fuera del repositorio; no asumir que están versionados aquí.
- Estado Unreal: importación, colisiones, UV, LOD, rig y física pendientes.

## Próximo trabajo
1. Contrastar vistas de época de la variante Standard.
2. Refinar curvaturas y paneles de carrocería.
3. Completar interior fiel a 1978 con instrumentación documentada.
4. Separar puertas, capó, baúl y componentes funcionales.
5. Preparar LOD, colisiones y prueba de importación Unreal.

No derivar el patrullero o taxi de esta ficha sin evidencia de librea/equipamiento.

## Derechos

No hay imágenes ni documentos de terceros copiados en este repositorio para esta ficha. Las fuentes enlazadas son de consulta: no se identificó una licencia que permita redistribuirlas o usarlas como textura.


---

# Identidad visual 3D — CAR-001 Ford Falcon Standard 1978

## Decisión de modelado
La unidad de CAR-001 es el sedán Standard 1978. La carrocería base es compartida con la familia sedán, pero la trompa debe usar el conjunto Standard/Taxi de faro redondo con cubreóptica cuadrado plástico. No duplicar la malla por motores 188/221/221 SP, transmisión o frenos.

## Diferencias visuales documentadas en la línea argentina 1978
La fuente argentina Todo Falcon, sección Falcon 1978, describe:
- parrilla de plástico de elementos verticales;
- Taxi/Standard: un faro redondo por lado, rodeado por cubreóptica cuadrado de plástico;
- sedán Deluxe/Futura: ópticas rectangulares;
- luces de posición y giro delanteras más grandes y envolventes;
- emblema oval Ford centrado en parrilla, sin letras Ford sobre el capó;
- manijas de puertas embutidas;
- Standard: espejo exterior cromado cuadrado y ausencia de molduras laterales;
- ventilación vertical en parante C del Standard;
- luces traseras mayores con marcha atrás en una esquina del grupo;
- paragolpes cromados sin rediseño estructural respecto de la línea anterior.

## Kits visuales de la familia 1978
- **Standard/Taxi:** frente de faros redondos + cubreópticas cuadrados; espejo cuadrado cromado; sin molduras laterales.
- **Deluxe/Futura:** frente de ópticas rectangulares; espejo gris de comando interno; molduras laterales y terminaciones específicas.
- **Futura:** emblema rectangular Futura en guardabarros; detalles de parante y panel trasero específicos.
Estos paquetes no requieren duplicar la geometría completa del sedán si los paneles principales son comunes; sí requieren piezas de frente/ópticas diferentes y accesorios configurables.

## Interior
La fuente consultada indica que el tablero conserva el diseño de la línea anterior; cambia el emblema del volante, pomo de cambios, tapizados y algunos detalles. Para Standard, usar el equipamiento de esa versión; no copiar el interior del Sprint. El blockout interior existente es conceptual y no está validado históricamente.

## Referencias visuales argentinas
- Todo Falcon — Falcon 1978: https://todofalcon.com.ar/falcon78.htm (descripción de ópticas, parrilla, manijas, espejos, molduras, parante C, luces traseras, llantas e interior; incluye imágenes de detalles).
- Archivo de autos — Ford Falcon Standard 1978: https://archivodeautos.blogspot.com/2012/02/ford-falcon-standard-1978.html (folleto argentino transcripto para ficha y cotas).
- ACA Autoclub n.º 99, octubre 1978: https://www.autoclub.org.ar/digital/autoclub/AutoClub_099_Oct%2078.pdf (publicidad contemporánea del Falcon '78).
No se usa Wikimedia ni páginas extranjeras como referencia visual de este modelo. Las fuentes argentinas se consultan; sus imágenes no se copian al repositorio ni se usan como textura.

## Faltantes
- Falta una serie de vistas ortogonales autorizadas de un Standard 1978 (frente, trasera, ambos laterales y habitáculo).
- El GLB low-poly existente no es réplica final; la geometría y el interior conceptual requieren QA visual.
- El tamaño exacto y perfil de cada pieza plástica de los cubreópticas requiere cotejo con una unidad original.

## Estado
DOCUMENTADO para el rasgo principal solicitado: faros redondos en Standard frente a rectangulares en Deluxe/Futura. PENDIENTE para geometría fina, interior y vistas ortogonales. El concepto GLB no debe elevarse a modelo histórico listo.
