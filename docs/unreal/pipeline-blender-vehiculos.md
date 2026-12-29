# Pipeline Blender → Unreal para vehículos de GTBA

**Estado:** especificación de producción. Los modelos de producción de la primera tanda todavía no están construidos.

## 1. Objetivo

Crear vehículos originales en Blender, editables y optimizados para Unreal Engine 5. Cada vehículo tendrá un **maestro histórico detallado** y, a partir de este, exportaciones optimizadas para el juego. Las diferencias de carrocería, parrilla, ópticas, paragolpes, ruedas e interiores deben conservarse por versión histórica.

El estándar completo está en [estandar-produccion-vehiculos-3d.md](estandar-produccion-vehiculos-3d.md).

> Auditoría con ejecución real: [auditoria-pipeline-2026-12-23.md](auditoria-pipeline-2026-12-23.md). La convención de ejes queda fijada en esta documentación; la normalización de estados sigue pendiente.

## 2. Orden de producción acordado

Primera tanda de automóviles emblemáticos:

1. Chevrolet Chevy Coupé Serie 2 Opus 78 — CAR-006.
2. Dodge GTX Coupé V8 318, 1978 — CAR-010.
3. IKA-Renault Torino TSX Coupé, 1978 — CAR-007.
4. Ford Falcon Sprint, modelo 1973 — CAR-003.

La prioridad es producir primero una unidad patrón de la Chevy y cerrar con ella el flujo de investigación, medición, modelado, materiales, exportación y QA. Los demás vehículos reutilizarán el método, no geometría incompatible.

El Ford Falcon Standard CAR-001 y los proxies previos son antecedentes técnicos. No sustituyen al Falcon Sprint solicitado ni cambian el orden anterior. El Dodge 1500 no forma parte de esta primera tanda.

## 3. Unidades, ejes y origen

- Trabajar en Blender con unidades métricas y registrar las cotas fuente en milímetros/metros.
- Convención local Blender: +X longitudinal hacia el frente, +Y transversal hacia la izquierda, +Z arriba; documentar el lado izquierdo/derecho de cada componente.
- Origen del vehículo: centro del eje trasero en el plano del suelo. Mantenerlo estable en todas las variantes de la misma plataforma.
- Las ruedas tendrán origen/pivote individual en el centro geométrico de su eje.
- Aplicar transformaciones antes de exportar.
- Al exportar a glTF, el frente queda en +Z y el lado izquierdo en +X (ver sección 7 de la [auditoría](auditoria-pipeline-2026-12-23.md)).
- La conversión de ejes Blender → Unreal debe quedar fijada en un preset reproducible y comprobarse con una pieza de prueba; no corregir importaciones mediante escalas arbitrarias.
- No usar dimensiones inventadas: registrar la fuente, variante exacta, método y margen de error. Las cotas preliminares no se consideran definitivas.

## 4. Colecciones y objetos

Estructura orientativa para un automóvil:

```text
VEH_CAR006_Chevy_Serie2_Opus78
├── BODY_SHELL
├── BODY_DOORS
├── BODY_HOOD
├── BODY_TRUNK
├── GLASS
├── GRILLE
├── BUMPERS
├── LIGHTS_FRONT
├── LIGHTS_REAR
├── ENGINE_ASSEMBLY
├── TRANSMISSION
├── DRIVELINE
├── SUSPENSION_FRONT
├── SUSPENSION_REAR
├── BRAKES
├── EXHAUST
├── INTERIOR
│   ├── DASHBOARD
│   ├── INSTRUMENTS
│   ├── STEERING
│   ├── SEATS_FRONT
│   ├── SEATS_REAR
│   ├── DOOR_CARDS
│   └── CONTROLS
├── WHEEL_FL
├── WHEEL_FR
├── WHEEL_RL
├── WHEEL_RR
└── COLLISION
```

La estructura concreta puede variar por vehículo. Separar piezas cuando necesiten animación, material propio, sustitución, variante o control técnico; evitar fragmentar sin motivo.

## 5. Geometría, superficies y detalle

- Bloquear primero envolvente, batalla, trochas, voladizos, altura, línea de cintura, techo, parabrisas y proporciones.
- Aprobar silueta en vistas ortogonales y tres cuartos antes de añadir detalles.
- Construir superficies de carrocería con continuidad y reflejos controlados; evitar aspecto facetado en paneles principales.
- Modelar huecos, espesores visibles, juntas, marcos, burletes, cromados, molduras, ópticas, manijas, espejos y paragolpes según la unidad patrón.
- Modelar el interior completo que pueda verse: butacas, plazas traseras, tablero, instrumental, volante, consola, palanca, pedales, paneles, techo y alfombras.
- Incorporar vano motor y conjuntos mecánicos con el nivel de detalle necesario para inspección, apertura de capó y tomas cercanas.
- No modelar tornillos o mecanismos ocultos que no aporten al uso o a una inspección prevista.
- Mantener geometría limpia, normales coherentes, espesores razonables y sin caras internas innecesarias.
- Las superficies no documentadas deben quedar como hipótesis de modelado, no como hechos históricos.

## 6. Materiales, UV y texturas

- Separar pintura, vidrio, goma, metal, cromados, plásticos, tapizados y superficies interiores.
- Crear nombres de materiales estables y reutilizables.
- Preparar UV sin solapamientos no intencionales; reservar atlas compartidos para componentes compatibles.
- No hornear ni copiar fotografías protegidas como texturas.
- No incorporar logos, emblemas o libreas reales si no se confirmó el derecho de uso. Se puede modelar la forma física sin reproducir marcas protegidas cuando sea necesario.
- Mantener versiones de color configurables, sin presentar un color artístico como color de fábrica verificado.

## 7. Piezas funcionales y preparación para juego

Para cada automóvil:

- Cuatro ruedas independientes con pivotes correctos.
- Dirección en ruedas delanteras.
- Rotación de ruedas y frenos visuales si corresponden.
- Luces delanteras, posición, giro, freno, cola y reversa separadas.
- Volante y pedales preparados para animación cuando la función lo requiera.
- Puertas, capó y baúl separados si habrá interacción o inspección.
- Sockets/puntos de referencia para cámara, audio, escape y efectos.
- Malla visual separada de colisiones simples.
- No simular físicamente cada pieza mecánica en tiempo real: la mecánica detallada es principalmente visual; la física de conducción se implementa con componentes simplificados en Unreal.

## 8. LOD, colisiones y rendimiento

- Conservar un maestro de alta calidad en Blender.
- Derivar LOD0/LOD1/LOD2 según pruebas reales de distancia y plataforma.
- Reducir interior y piezas no visibles en niveles lejanos.
- Usar colisiones simples y separadas de la malla visual; no convertir el motor o el interior detallado en colisión compleja.
- Compartir materiales y texturas donde sea razonable.
- No usar Nanite como solución automática para vehículos; evaluar versión de Unreal, GPU y mediciones.
- Para el equipo objetivo modesto (Ryzen 3 3200, 8 GB RAM y GPU AMD de 3 GB), priorizar mallas eficientes, materiales simples, texturas moderadas, culling y pooling. No fijar presupuestos de polígonos/FPS sin una prueba medida en el hardware real.

## 9. Exportación e integración

- Conservar el .blend maestro editable y exportaciones identificadas por versión.
- Exportar malla visual, colisiones y componentes móviles con nombres estables.
- Registrar preset, escala, orientación, unidades, versión de Blender y formato.
- Importar primero en una escena de prueba Unreal; verificar escala, ejes, pivotes, normales, materiales y jerarquía.
- No dar por integrada una exportación hasta comprobarla en la versión real de Unreal elegida.
- Registrar hashes de los archivos entregados y no guardar cachés ni temporales.

## 10. Control de calidad por vehículo

- [ ] Variante histórica y unidad patrón identificadas.
- [ ] Referencias frontal, trasera, ambos laterales, 3/4, interior y vano motor.
- [ ] Procedencia, fecha, derechos y licencias documentados.
- [ ] Dimensiones principales cotejadas y método registrado.
- [ ] Blockout aprobado en vistas ortogonales.
- [ ] Silueta y paneles exteriores revisados.
- [ ] Interior y tablero modelados.
- [ ] Motor y conjuntos mecánicos visibles modelados.
- [ ] Materiales y UV revisados.
- [ ] Piezas móviles y pivotes comprobados.
- [ ] Colisiones simples independientes.
- [ ] LOD generados y revisados.
- [ ] Exportación de prueba reabierta correctamente.
- [ ] Importación Unreal y escala comprobadas.
- [ ] Rendimiento medido en el hardware objetivo o perfil representativo.
- [ ] Estado del catálogo actualizado con evidencia real.

## 11. Estados de producción y etapas de aceptación

El campo `production_status` de `Assets/Vehicles/catalog.csv` es un **estado resumido de producción**, no el registro de cada puerta de aceptación. Sus valores permitidos se validan en `scripts/validate_vehicle_catalog.py`; no introducir allí etiquetas de etapa como `dimensions_ready`, `source_complete`, `exported`, `unreal_imported` o `qa_passed`.

Las puertas detalladas se registran en el dossier individual del vehículo, con evidencia y fecha. Para mantener coherencia, usar este mapeo resumido en el catálogo:

| Etapa detallada del dossier | `production_status` resumido |
|---|---|
| Research | `research` |
| Reference ready / Dimensions ready | `reference_ready` |
| Blockout | `blockout` |
| Modeling | `modeling` (o `materials` / `rig_physics` según la tarea activa) |
| Source complete / Exported / Unreal imported | `integration` |
| QA passed | `qa` |

`validated` no es un estado permitido del catálogo: la aceptación final se expresa con `qa` y con el checklist completo del dossier. No adelantar ninguna etapa por tener solo documentación, imagen conceptual o proxy genérico.

## 12. Fuentes y licencias

Los documentos y fotografías de referencia sirven para investigación; no se copian a modelos, texturas ni materiales sin autorización. Priorizar modelado propio y referencias con licencias compatibles con el uso final.

## 13. Producción de entorno — lote 00

El primer lote procedural de entorno está especificado en [produccion-3d-lote-00-entorno.md](produccion-3d-lote-00-entorno.md). El generador crea módulos genéricos para validar el flujo; no son un levantamiento histórico. Sus dimensiones son placeholders y la ejecución/importación deben verificarse localmente.
