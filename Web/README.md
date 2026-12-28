# GTBA Web — prototipo técnico

Aplicación web independiente para validar conducción 3D desde navegador. No reemplaza Unreal Engine ni representa todavía una versión histórica jugable de GTBA.

## Objetivo de plataformas aprobado

**Una misma versión web para PC y dispositivos móviles**, con calidad gráfica adaptativa (adaptive).
- PC: teclado; gamepad como mejora posterior.
- Android: controles táctiles y navegador moderno con WebGL.
- iPhone/iOS: controles táctiles; Safari como referencia primaria.
- Orientación de juego horizontal y HUD adaptable.
- No se requiere instalar desde Play Store o App Store. PWA podrá evaluarse después, sin ser requisito.

La calidad adaptativa deberá seleccionar perfiles según capacidades detectadas y rendimiento medido, no solo por el nombre del dispositivo. Podrá reducir resolución interna, sombras, distancia de dibujado, densidad de tráfico y efectos. Esta decisión es un requisito aprobado, no una función ya implementada.

## Estado actual

- Escena de prueba 3D con Babylon.js.
- Vehículo geométrico temporal para validar escala, cámaras e input. **No es una Chevy ni un modelo histórico.**
- Cinco vistas: conductor, cabina de prueba, seguimiento cercano, seguimiento lejano y lateral.
- Conducción simplificada con teclado y botones táctiles.
- Circuito neutro de prueba con edificios geométricos; no es una reconstrucción de Buenos Aires.
- Sin tráfico, peatones, misiones, audio, guardado ni física vehicular avanzada.
- Sin despliegue público configurado.
- La adaptación automática y la compatibilidad validada en dispositivos reales todavía no están implementadas.

## Requisitos

- Node.js 20 o posterior.
- npm incluido con Node.js.
- Navegador moderno con WebGL habilitado.

## Ejecutar

Desde esta carpeta:

    npm install
    npm run dev

Abrir la URL local que indique Vite.

## Compilar

    npm run build
    npm run preview

La compilación genera Web/dist/. No subir ese directorio al repositorio.

## Controles

| Acción | PC | Pantalla táctil |
|---|---|---|
| Acelerar | W / Flecha arriba | Acelerar |
| Frenar / reversa | S / Flecha abajo | Freno |
| Girar | A-D / flechas izquierda-derecha | ◀ ▶ |
| Freno de mano | Espacio | — |
| Cambiar cámara | 1–5 | Barra superior |

## Próximos hitos

1. Implementar detección de capacidades y perfiles adaptativos verificables.
2. Adaptar HUD, botones táctiles, safe areas y orientación horizontal para Android/iOS.
3. Validar build en CI y navegadores reales.
4. Medir FPS, carga, memoria, temperatura y consumo en PC, Android y iPhone.
5. Corregir problemas antes de ampliar la escena.
6. Integrar un GLB histórico solo después de validar modelo y referencias argentinas.
7. Crear un escenario porteño con documentación visual argentina suficiente.

## Criterios mínimos de aceptación multiplataforma

- La interfaz respeta notch, isla dinámica, barras del sistema y bordes redondeados.
- Los controles táctiles soportan multitouch.
- Pausa y reanudación seguras al cambiar de pestaña o bloquear el teléfono.
- La calidad adaptativa prioriza estabilidad de fotogramas y memoria.
- Probar equipos reales de gama baja/media/alta; emulación no sustituye estas pruebas.
- Registrar dispositivo, navegador, versión, FPS, memoria y resultado antes de declarar compatibilidad.

## Integridad histórica

No usar este placeholder para representar ningún modelo del Archivo Automotor Argentino. Las imágenes, fotografías, referencias históricas y visuales del proyecto GTBA deben proceder de páginas y archivos de Argentina. La escena geométrica actual es exclusivamente un banco de pruebas técnico.
