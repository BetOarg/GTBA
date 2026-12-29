# Claude handoff — CAR-020 Fiat 125 sedán argentino

## Reglas del proyecto
- Repositorio GTBA; Buenos Aires aproximada, ambientación 1978.
- Investigación histórica y visual exclusivamente con fuentes argentinas.
- No copiar ni redistribuir fotos, manuales, publicidad, logos, texturas o modelos protegidos sin licencia/permiso.
- Separar datos de fábrica, prueba de época, reconstrucción secundaria, observación de unidad superviviente y afirmaciones de vendedor.
- Mantener main intacta; esta tarea vive en una PR draft. No fusionar, publicar, desplegar ni borrar sin autorización del usuario.

## Archivos
- README.md: identidad, cronología, variantes S/SL, mecánica, cambios visuales, datos medidos y pendientes.
- References/manifest.csv: registro de fuentes, fechas, límites, derechos y usos.
- Catálogo maestro: Assets/Vehicles/catalog.csv, registro CAR-020.
- Carrocerías relacionadas: CAR-097 Sport/Coupé, Familiar y Multicarga tienen que seguir separadas; CAR-019 es Fiat 1600.

## Decisiones ya documentadas
- Para 1978 usar la serie de carrocería actualizada presentada en 1977: Fiat 125 S (100 CV DIN) y SL (110 CV DIN).
- El SL hereda el motor Potenciado BC.038; no asignar su motor automáticamente a todo S.
- La prueba Corsa n.º 501 de enero de 1976 es una berlina Potenciada; sus prestaciones corresponden a esa unidad.
- El Mirafiori y su caja de cinco velocidades son de 1980, fuera de la ambientación.
- No confundir Fiat 125 con Fiat 1600 pese al parecido exterior.

## Próximos pasos para Claude
1. Leer README, manifest y catálogo antes de editar.
2. Buscar folleto de Fiat Concord 1977/78, manual de taller y catálogo de repuestos argentinos.
3. Verificar detalles de parrilla, emblemas, llantas, tapizados y diferencias S/SL con anuncios de época.
4. Inspeccionar unidades supervivientes con año verificable y registrar ID/URL/fecha/ángulos/modificaciones; no afirmar inspección de galerías no abiertas.
5. Confirmar carburador y potencia de la versión S, y la especificación exacta del SL 1978.
6. Ejecutar validadores de CSV y catálogo.
7. No declarar ready hasta modelo propio, GLB validado, importación Unreal y QA visual/técnico.
8. Actualizar este handoff cuando aparezca nueva evidencia o se modifique una decisión.


## Criterio 3D visual actualizado
- Separar modelos por diferencias estéticas verificables, no por cilindrada, potencia, carburación, caja u otros cambios mecánicos invisibles.
- Mantener y actualizar 3D_VISUAL_VARIANTS.md.
- Si falta una referencia visual argentina, marcar SIN REFERENCIA VISUAL ARGENTINA SUFICIENTE y PENDIENTE; no inferir detalles.
- Preferir carrocería base compartida con kits para cambios menores; mallas separadas para chapa/carrocería distinta.
