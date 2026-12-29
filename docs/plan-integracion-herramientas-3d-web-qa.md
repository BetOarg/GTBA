# Plan de integración de herramientas para GTBA

**Estado:** PROPUESTA TÉCNICA DOCUMENTADA — no implica herramientas instaladas ni integraciones ejecutadas.  
**Fecha de auditoría:** 2026-12-29  
**Base revisada:** `main` en `0f2c0a9e8f541d6a5325f8c8a7ec09e5a0bc7291`.

## 1. Objetivo y límites

Aprovechar herramientas gratuitas para mejorar la producción de activos, la versión web y la validación, sin migrar el motor principal ni crear dependencias de pago.

Decisiones invariables:

- Unreal Engine 5 sigue siendo el motor principal de GTBA.
- `Web/` es un prototipo paralelo basado en Babylon.js; no se migra a Three.js.
- Blender es el entorno de autoría 3D previsto.
- No se añade una dependencia obligatoria de servicios externos, MCP remoto, nube, GPU alquilada o APIs facturables.
- Presupuesto: cero.
- No se reemplazan ni renumeran IDs del Archivo Automotor Argentino.
- Las referencias históricas y visuales de GTBA deben proceder exclusivamente de páginas, archivos y publicaciones argentinas.
- Una herramienta de generación 3D no convierte una imagen en evidencia histórica ni valida por sí misma una réplica.

## 2. Estado comprobado antes del plan

En la revisión de `main` se encontraron:

- `UnrealProject/`, documentación de arquitectura UE5 y pipeline Blender → Unreal.
- `Blender/README.md`, con organización prevista para vehículos, edificios, entorno y materiales.
- `Web/` con Babylon.js 8, Vite, controles PC/táctiles, cámaras, conducción simplificada, calidad adaptativa y pruebas Node.
- `Web/package.json` no incluye actualmente Rapier, Three.js, React Three Fiber, Drei ni Playwright.
- `Web/README.md` describe el estado de `main` en la base auditada; la PR #38 propone tráfico cinemático y permanece abierta, sin integrar. No asumir que una PR abierta está incorporada.
- Workflows existentes: `.github/workflows/validate-repository.yml`, `validate-web-vehicle-assets.yml` y `validate-web.yml`.
- La documentación de tecnologías mantiene explícitamente UE5, Blender y GIS; no contempla migración de motor.

Este documento no afirma que Blender MCP, Playwright, Rapier ni otras herramientas estén instaladas o funcionando.

## 3. Decisiones por herramienta

| Herramienta | Decisión | Uso previsto / motivo |
|---|---|---|
| Blender MCP | EVALUAR, opcional | Asistencia al flujo de autoría en Blender. No es dependencia del juego ni sustituye revisión humana, fuentes, topología, UV, materiales o QA. |
| glTF Transform | ADOPTAR EN FASE DE PIPELINE | Optimizar GLB/GLTF de distribución web: compresión, limpieza y validación reproducible. Mantener los archivos fuente editables y exportaciones maestras. |
| Playwright | ADOPTAR EN FASE DE QA WEB | Pruebas de navegador para carga, HUD, controles, cámaras, pausa, errores de consola y regresiones. Complementa, no reemplaza, pruebas en dispositivos físicos. |
| Chrome DevTools MCP | EVALUAR, opcional | Diagnóstico asistido de rendimiento en navegador. Las métricas reproducibles deben quedar en scripts/informes; MCP no será requisito para compilar ni jugar. |
| Rapier | DIFERIR, sujeto a prueba comparativa | Evaluar solo si la física actual de `Web/src` no cubre colisiones/interacción requerida. No sumar un segundo sistema físico sin benchmark y decisión arquitectónica. |
| Tone.js | DIFERIR | Solo cuando exista diseño de audio y material sonoro con procedencia/licencia registrada. Comprobar primero Web Audio nativo y audio de Unreal. |
| TRELLIS.2 | NO INCORPORAR AL FLUJO BASE | Requisitos de cómputo y calidad/limpieza del resultado por validar; no asumir que corre en el equipo objetivo ni que genera un asset listo para juego. Evaluación futura aislada, sin servicios pagos. |
| UniRig | DIFERIR | Solo si se incorpora un flujo de personajes riggeados y tras validar compatibilidad/licencia y calidad de deformaciones. |
| Recast Navigation | DIFERIR | Considerar cuando existan peatones/NPC y navegación real. Verificar bindings y compatibilidad con Babylon.js/UE5 antes de elegir implementación. |
| Ecctrl | DESCARTAR PARA BABYLON.JS | Está orientado al ecosistema React Three Fiber/Three.js; no justifica introducir ese stack en el prototipo Babylon.js. |
| Three.js, React Three Fiber, Drei | DESCARTAR EN ESTA ARQUITECTURA | Duplican el renderizador y fuerzan una migración no justificada. |
| Three Geospatial | DESCARTAR EN ESTA ARQUITECTURA | Complemento del ecosistema Three.js; no es la vía para el cielo/atmósfera de Babylon.js o Unreal. |
| three-bvh-csg | DESCARTAR EN ESTA ARQUITECTURA | Herramienta específica de Three.js; no incorporarla a Babylon.js/UE5. |
| three.quarks | DESCARTAR EN ESTA ARQUITECTURA | Sistema de partículas del ecosistema Three.js; evaluar sistemas nativos de Babylon.js/Unreal si hacen falta efectos. |
| img2threejs | NO INCORPORAR | No es un flujo verificable de producción de vehículos históricos; no reemplaza modelado ni validación. |
| Unity MCP / Godot AI | DESCARTAR | Motores alternativos incompatibles con la decisión vigente de mantener UE5 y Babylon.js para el prototipo web. |
| Claude Code Game Studios | NO ES DEPENDENCIA | Puede servir como asistente externo, pero no debe introducir archivos, servicios ni decisiones automáticas sin revisión y pruebas. |

## 4. Arquitectura objetivo

### 4.1 Autoría y activos

1. Investigar cada vehículo con referencias argentinas y registrar procedencia, licencia, fecha y vistas disponibles.
2. Definir identidad visual y variantes según diferencias visibles verificables; no crear mallas separadas por diferencias mecánicas invisibles.
3. Modelar y conservar el archivo fuente en Blender.
4. Exportar GLB/GLTF para la versión web y formatos compatibles con el pipeline de Unreal.
5. Ejecutar validaciones estructurales y optimización sobre copias de distribución; no destruir el archivo maestro.
6. Registrar estado por etapa: investigación, blockout, modelado, exportación, integración y QA.

### 4.2 Runtime web

- Mantener Babylon.js como renderizador de `Web/`.
- Mantener la simulación de conducción existente hasta que pruebas concretas justifiquen reemplazar o complementar partes.
- Mantener el tráfico cinemático separado de la física del jugador mientras alcance el prototipo; revisar PR #38 antes de extenderlo.
- Añadir Rapier solo mediante experimento aislado, comparación documentada y pruebas de colisión/rendimiento.
- No importar librerías de Three.js dentro del runtime Babylon.js.

### 4.3 Unreal Engine

- UE5 continúa como destino principal de gameplay y compilación Windows.
- Blender conserva la autoría de modelos.
- No crear ni declarar un proyecto `.uproject` compilable hasta verificar la versión instalada y ejecutar la validación en el equipo.
- No introducir MCP como requisito para abrir, compilar o jugar el proyecto.

## 5. Fases de implementación y criterios de aceptación

### Fase A — Inventario de activos y contrato GLB

- Revisar el contrato existente `docs/web-vehicle-glb-contract.md` y el cargador `docs/web-vehicle-runtime-loader.md`.
- Definir una salida de distribución reproducible, separada de los archivos maestros.
- Probar glTF Transform sobre un GLB de prueba no histórico o un activo con derechos confirmados.
- Comparar tamaño antes/después, validar que el modelo carga y comprobar materiales, jerarquía, pivotes y orientación.
- No procesar en lote el catálogo hasta que el piloto pase.

**Aceptación:** prueba reproducible, informe de tamaños, carga verificada y fuente intacta.

### Fase B — QA automatizado de navegador

- Añadir Playwright como dependencia de desarrollo, no de runtime, solo en una PR específica.
- Cubrir inicio de la app, carga de escena, ausencia de errores críticos, HUD, cambio de cámara, pausa/reanudación y controles principales.
- Usar fixtures deterministas y no depender de servicios externos.
- Guardar capturas/trazas solo como artefactos de CI cuando sean útiles; no versionar resultados temporales.
- Mantener las pruebas unitarias Node existentes.

**Aceptación:** CI ejecuta pruebas de navegador de forma repetible y no presenta fallos; los resultados se distinguen de la validación física en Android/iPhone.

### Fase C — Diagnóstico de rendimiento

- Establecer una escena y recorrido reproducibles.
- Medir FPS, tiempo de frame, memoria, tamaño de descarga y errores WebGL.
- Comparar perfiles de calidad existentes.
- Usar Chrome DevTools MCP únicamente como ayuda opcional; registrar las métricas esenciales sin depender de él.

**Aceptación:** informe con entorno, navegador, resolución, perfil, método y resultados; no afirmar compatibilidad móvil sin dispositivos reales.

### Fase D — Física avanzada

- Crear una rama experimental para Rapier únicamente si los requisitos de colisión no quedan cubiertos por la solución actual.
- Comparar estabilidad, control, colisiones, integración con Babylon.js, tamaño del bundle y FPS.
- No mezclar el experimento con la PR de tráfico ni migrar todo el runtime por anticipado.

**Aceptación:** benchmark comparativo, pruebas automatizadas y decisión explícita de adoptar o descartar.

### Fase E — Asistencia de autoría y personajes

- Evaluar Blender MCP en una instalación local controlada, con permisos mínimos y sin acceso a secretos.
- No permitir que el agente publique, borre o sobrescriba activos sin revisión.
- Evaluar TRELLIS.2/UniRig solo con recursos autorizados y capacidad de cómputo disponible sin costo.
- Los resultados generados quedan como blockout hasta revisión de topología, proporciones, UV, materiales, escala, licencia y fidelidad visual.

**Aceptación:** procedimiento reproducible, coste cero, licencia compatible y revisión humana documentada.

## 6. Seguridad, licencias y costos

- Revisar licencia, mantenimiento, versión, dependencias y avisos de cada paquete antes de añadirlo.
- Fijar versiones y conservar lockfile.
- No incluir tokens, credenciales ni endpoints privados en el repositorio.
- MCP local es una herramienta de desarrollo opcional; nunca una dependencia del juego publicado.
- No descargar ni reutilizar fotografías de anuncios o archivos argentinos fuera de los usos permitidos. Una imagen de referencia no concede derechos de redistribución.
- No usar generación de modelos para atribuir características históricas que no estén documentadas.
- Cualquier costo, crédito, servicio pago o licencia comercial incompatible bloquea la incorporación.

## 7. Orden recomendado

1. Revisar y cerrar correctamente la revisión de PR #38 (tráfico) sin mezclarla con esta iniciativa.
2. Completar un piloto de optimización GLB con glTF Transform.
3. Añadir Playwright y pruebas E2E del prototipo web.
4. Medir rendimiento real y documentar límites del hardware.
5. Evaluar Rapier solo si hay una necesidad técnica demostrada.
6. Evaluar Blender MCP como herramienta de productividad local.
7. Dejar personajes, navegación avanzada, audio y generación 3D para hitos posteriores.

## 8. Estado y pendientes en la base auditada

| Elemento | Estado al crear este plan |
|---|---|
| Auditoría de arquitectura/repositorio | VERIFICADA en la base indicada |
| Unreal Engine 5 como motor principal | CONFIRMADO |
| Babylon.js como prototipo web | CONFIRMADO |
| Blender como herramienta de autoría prevista | CONFIRMADO |
| glTF Transform instalado/integrado | PENDIENTE |
| Playwright instalado/integrado | PENDIENTE |
| Rapier instalado/integrado | PENDIENTE / DIFERIDO |
| Blender MCP configurado | PENDIENTE / OPCIONAL |
| Chrome DevTools MCP configurado | PENDIENTE / OPCIONAL |
| Pruebas físicas en Android/iPhone | PENDIENTE |
| Build Unreal compilada | PENDIENTE |

Este plan es una guía de implementación revisable. No declara que las fases estén ejecutadas, que el prototipo esté publicado ni que exista una build jugable.


## 9. Seguimiento de implementación — 2026-12-29

Auditoría posterior de GitHub: los siguientes cambios existen como pull requests abiertas y **no están integrados en `main`**. Los resultados CI indicados corresponden a los commits concretos revisados, no a pruebas en dispositivos físicos.

| PR | Alcance | Estado GitHub | Validación observada |
|---|---|---|---|
| #38 | Tráfico cinemático web de prueba (4 vehículos temporales, 2 carriles y seguimiento básico) | ABIERTA, mergeable; no fusionada | Validate GTBA Web prototype: SUCCESS; Validate repository foundation: SUCCESS; Validate vehicle asset contract: SUCCESS |
| #39 | Este plan de integración | ABIERTA, mergeable; no fusionada | Validate repository foundation: SUCCESS |
| #40 | Playwright y pruebas smoke de navegador | ABIERTA, mergeable; no fusionada | Validate repository foundation: SUCCESS; Validate vehicle asset contract: SUCCESS; Validate GTBA Web prototype: SUCCESS |
| #41 | Pipeline no destructivo glTF Transform | ABIERTA, mergeable; no fusionada; apilada sobre #40 | Validate GTBA Web prototype: SUCCESS |



**Actualización de esta revisión:** el seguimiento de esta sección se añadió en el commit `0d7b74a4b57771795c57d100584a7540e11dcd45`. La validación de base del commit anterior `b0d218b1250dac54d2e7ffa6464145e9d7099a85` había terminado en SUCCESS; el workflow de push del nuevo commit quedó QUEUED al momento de la comprobación. No marcar la actualización documental como CI verde hasta que ese workflow finalice.

### Interpretación y límites

- Playwright ya está propuesto en la PR #40 como dependencia de desarrollo y prueba automatizada de escritorio con Chromium. La emulación táctil no sustituye Android/iPhone físicos.
- glTF Transform ya está propuesto en la PR #41 con `dedup` y `prune`; no aplica compresión con pérdida ni reducción de polígonos. Las pruebas usan un GLB sintético.
- La auditoría del árbol de `main` registró cero archivos `.glb`. Por tanto, todavía no se validó un vehículo histórico real en Babylon.js ni se midió una reducción real de tamaño.
- El tráfico de #38 es cinemático y temporal: todavía no incluye semáforos, intersecciones, prioridad vial, peatones ni vehículos históricos.
- La PR #41 depende de la rama de #40; conservar el orden de integración y volver a comprobar CI/base antes de cualquier fusión.
- La PR #12 sobre la familia SIAM Siambretta y motofurgones también continúa abierta como borrador; no declarar esos registros integrados en `main`.
- No se ha fusionado ninguna de estas PR durante esta actualización.

### Próximos criterios de aceptación

1. Revisar los diffs completos y la relación de dependencias de #38–#41.
2. Integrar solo mediante aprobación explícita y en orden compatible con las ramas apiladas.
3. Conseguir un GLB histórico con referencias argentinas y derechos de uso aclarados; ejecutar el pipeline en una copia y verificar carga, jerarquía, materiales, escala y pivotes.
4. Ejecutar pruebas reales en los dispositivos disponibles antes de declarar compatibilidad móvil.
5. Mantener la implementación Unreal separada: el README de `main` sigue indicando que no existe todavía un `.uproject` compilable.
