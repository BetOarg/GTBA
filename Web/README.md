# GTBA Web — prototipo técnico

Aplicación web independiente para validar conducción 3D desde navegador. No reemplaza Unreal Engine ni representa todavía una versión histórica jugable de GTBA.

## Estado actual

- Escena de prueba 3D con Babylon.js.
- Vehículo geométrico temporal para validar escala, cámaras e input. **No es una Chevy ni un modelo histórico.**
- Cinco vistas: conductor, cabina de prueba, seguimiento cercano, seguimiento lejano y lateral.
- Conducción simplificada con teclado y botones táctiles.
- Calidad adaptativa inicial con perfiles Bajo/Medio/Alto y ajuste gradual de resolución interna según FPS.
- HUD con perfil de calidad activo, pausa manual y suspensión/reanudación al cambiar de pestaña.
- Entrada táctil con punteros simultáneos; controles de acelerar, frenar, dirección y freno de mano.
- Guía al usuario para girar el dispositivo a horizontal; márgenes compatibles con safe areas.
- Circuito neutro de prueba con edificios geométricos; no es una reconstrucción de Buenos Aires.
- Transformaciones de suelo, calzada, señalización y edificios estáticos congeladas después de asignar sus posiciones; el vehículo y las cámaras permanecen dinámicos.
- Sin tráfico, peatones, misiones, audio, guardado ni física vehicular avanzada.
- Sin despliegue público configurado.

La calidad adaptativa y la interfaz móvil son una primera implementación técnica en revisión. Los umbrales requieren calibración en hardware real; no se declara compatibilidad validada con Android/iPhone hasta realizar pruebas en dispositivos físicos.

## Requisitos

- Node.js 20 o posterior.
- npm incluido con Node.js.
- Navegador moderno con WebGL habilitado.

## Ejecutar

Desde esta carpeta:

```sh
npm install
npm run dev
```

Abrir la URL local que indique Vite.

## Pruebas y compilación

```sh
npm test
npm run test:e2e
npm run validate:vehicles
npm run build
npm run preview
```

Las pruebas unitarias verifican física, activos, calidad adaptativa y el pipeline GLB con un fixture sintético. `npm run test:e2e` ejecuta el runner independiente `scripts/e2e-smoke.mjs`, inicia Vite y ejecuta una prueba de navegador con Playwright/Chromium: carga de escena, cámaras, pausa/reanudación, teclado y entrada táctil emulada mediante CDP. Requiere que las dependencias estén instaladas y Chromium esté disponible (`npx playwright install chromium`). La CI instala Chromium y ejecuta esta prueba automáticamente. Esta prueba de escritorio con emulación táctil no sustituye pruebas en Android/iPhone físicos.

La compilación genera `Web/dist/`; no subir ese directorio al repositorio. La congelación de transformaciones estáticas es una optimización de CPU de la escena; su impacto real en FPS debe medirse en dispositivos y no se considera una mejora cuantificada hasta contar con benchmarks.

## Pipeline GLB no destructivo

`glTF Transform` se instala como dependencia de desarrollo; no se incorpora al runtime Babylon.js. El comando procesa un GLB de entrada y crea un derivado independiente:

```sh
npm run optimize:glb -- ../ruta/al/modelo-maestro.glb public/assets/vehicles/optimized/modelo.glb
```

El piloto aplica únicamente deduplicación de recursos repetidos y poda de recursos no referenciados (`dedup` y `prune`), conservando nombres únicos y `extras`. No aplica compresión con pérdida, reducción de polígonos, cuantización ni conversión de texturas. Rechaza rutas iguales y salidas existentes; nunca sobrescribe el maestro. Informa tamaños antes/después, pero un archivo menor no demuestra por sí solo calidad ni fidelidad.

**Estado del piloto:** el repositorio todavía no contiene archivos GLB. Las pruebas automatizadas usan un GLB sintético para comprobar la seguridad del proceso; la optimización de un modelo histórico real, su carga en Babylon.js, la inspección visual y la comparación de tamaño quedan PENDIENTES hasta disponer de un activo autorizado y revisado. No cambiar CAR-006 a `ready` por esta integración.

## Controles

| Acción | PC | Pantalla táctil |
|---|---|---|
| Acelerar | W / Flecha arriba | Acelerar |
| Frenar / reversa | S / Flecha abajo | Freno y reversa |
| Girar | A-D / flechas izquierda-derecha | ◀ ▶ |
| Freno de mano | Espacio | Mano |
| Cambiar cámara | 1–5 | Barra de cámaras |
| Pausar / continuar | Botón Pausar | Botón Pausar |

## Próximos hitos

1. Completar CI de la implementación adaptativa.
2. Medir FPS sostenidos, memoria, temperatura y consumo en PC, Android y iPhone.
3. Calibrar perfiles y umbrales con equipos reales de gama baja, media y alta.
4. Validar orientación, multitouch, pausa/reanudación y recuperación WebGL en Safari iOS y navegadores Android.
5. Completar el piloto GLB con un activo histórico autorizado y revisar modelo, referencias argentinas y carga real.
6. Sustituir el circuito neutro por sectores porteños cuando exista documentación visual argentina suficiente.
7. Añadir tráfico, peatones, misiones, audio, guardado y física vehicular por etapas.

## Integridad histórica

No usar este placeholder para representar ningún modelo del Archivo Automotor Argentino. Las imágenes, fotografías, referencias históricas y visuales del proyecto GTBA deben proceder de páginas y archivos de Argentina. La escena geométrica actual es exclusivamente un banco de pruebas técnico.

## Especificación multiplataforma

Consultar [la especificación PC, Android e iPhone](../docs/web-adaptive-pc-mobile.md), que fija los criterios de adaptación y validación real. La calidad adaptativa ya está implementada en el prototipo, pero la compatibilidad física con equipos reales sigue pendiente de mediciones.
