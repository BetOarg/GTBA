# CAR-006 — Brief de construcción 3D

Este brief convierte la ficha histórica en instrucciones de producción. No sustituye la evidencia de fábrica ni autoriza a completar huecos con piezas de otros años.

## Objetivo de la primera entrega

Un blockout dimensional reproducible de la Chevrolet Chevy Coupé Serie 2, gama 1978 (Opus 78), con proporciones verificables y nomenclatura final. No modelar aún cromados pequeños, insignias, tapizados finos ni texturas fotográficas.

## Configuración Blender

- Unidades: métricas; escala de escena 1.0.
- Ejes locales: X transversal, Y longitudinal hacia el frente, Z arriba.
- Origen: centro del eje trasero sobre el plano del suelo.
- Simetría: construir media carrocería cuando sea conveniente y conservar el plano central exacto.
- Nombres: VEH_CAR006_Chevy_Serie2_Opus78.
- Colecciones iniciales: REF_GUIDES, BODY_BLOCKOUT, GLASS_BLOCKOUT, WHEELS, CHASSIS_REFERENCE, INTERIOR_BLOCKOUT, LIGHTS_BLOCKOUT, COLLISION_PROXY.

## Envolvente provisional

Usar solo para iniciar el blockout; las cotas son secundarias y deben cotejarse antes de aprobar dimensiones:

- Largo total: 4.860 m.
- Ancho total: 1.843 m.
- Alto total: 1.400 m.
- Batalla: 2.820 m.
- Trocha delantera: 1.512 m.
- Trocha trasera: 1.509 m.

No inferir voladizos, diámetro de rueda, altura libre, posición de ejes ni coordenadas de puntos de carrocería a partir de estas seis cotas. Deben medirse de referencias ortogonales o conseguirse en documentación primaria. Si faltan, etiquetar cada valor como estimación y conservar su margen de error.

## Orden de construcción

1. Preparar referencias frontal, trasera, lateral, superior, tres cuartos, interior y vano motor. Cada archivo debe registrar URL, autor, fecha, licencia y variante observada.
2. Calibrar las vistas con las cotas disponibles; registrar distorsión de perspectiva y puntos de control.
3. Bloquear ruedas y ejes solo cuando sus centros puedan justificarse por referencia; no fijarlos por intuición.
4. Construir envolvente de carrocería: capó, frente, parabrisas, techo, luneta, puertas, cuarto trasero, baúl y bajos.
5. Revisar silueta en vistas ortogonales y tres cuartos antes de subdividir/refinar superficies.
6. Bloquear habitáculo y vano motor con volúmenes correctos; no añadir piezas mecánicas no visibles sin fuente.
7. Validar rasgos Opus 78: frente, faros auxiliares, franjas bajas, llantas, butacas, tablero/consola y emblemas.
8. Congelar el blockout aprobado; registrar dimensiones medidas, estimadas y pendientes.
9. Recién entonces avanzar a superficies finales y detalle.

## Lista de comprobación del blockout

- [ ] La unidad patrón está identificada y no mezcla años/versiones.
- [ ] Las seis vistas de referencia tienen procedencia y derechos documentados.
- [ ] Largo/ancho/alto/batalla/trochas cotejados o claramente marcados como provisionales.
- [ ] La silueta coincide en frontal, trasera, lateral y tres cuartos.
- [ ] Línea de cintura, techo, parabrisas, luneta, capó y voladizos revisados.
- [ ] Centros de rueda y diámetros respaldados por referencias.
- [ ] No se añadieron franjas, llantas o emblemas de otra variante.
- [ ] Se conserva archivo .blend editable y registro de versión.

## Entregables esperados

- Source/VEH_CAR006_Chevy_Serie2_Opus78_Blockout.blend
- References/manifest.csv
- README.md actualizado con cotas y discrepancias.
- Capturas ortogonales de control (frente, lateral, trasera, superior y 3/4).

Los nombres anteriores son destinos futuros, no archivos existentes. No declarar blockout hasta inspeccionar el .blend y las capturas.