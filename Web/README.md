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
npm run build
npm run preview
```

Las pruebas unitarias verifican la selección inicial de perfiles y los cambios graduales por rendimiento. La compilación genera `Web/dist/`; no subir ese directorio al repositorio. La congelación de transformaciones estáticas es una optimización de CPU de la escena; su impacto real en FPS debe medirse en dispositivos y no se considera una mejora cuantificada hasta contar con benchmarks.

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
5. Integrar un GLB histórico solo después de validar el modelo y sus referencias argentinas.
6. Sustituir el circuito neutro por sectores porteños cuando exista documentación visual argentina suficiente.
7. Añadir tráfico, peatones, misiones, audio, guardado y física vehicular por etapas.

## Integridad histórica

No usar este placeholder para representar ningún modelo del Archivo Automotor Argentino. Las imágenes, fotografías, referencias históricas y visuales del proyecto GTBA deben proceder de páginas y archivos de Argentina. La escena geométrica actual es exclusivamente un banco de pruebas técnico.


## Especificación multiplataforma

Consultar [la especificación PC, Android e iPhone](../docs/web-adaptive-pc-mobile.md), que fija los criterios de adaptación y validación real. La calidad adaptativa ya está implementada en el prototipo, pero la compatibilidad física con equipos reales sigue pendiente de mediciones.

## Tráfico web (prototipo)

La escena web incluye cuatro vehículos de tráfico cinemático en dos carriles. La simulación es independiente de la física del jugador, limita velocidad y aplica seguimiento básico para evitar aproximaciones excesivas. Los vehículos se reciclan al superar los límites del circuito de prueba.

Este tráfico es un bloque técnico: no representa todavía densidad, reglas, semáforos, colectivos ni comportamiento histórico de Buenos Aires. Los modelos son geométricos temporales y no deben confundirse con vehículos argentinos documentados.
