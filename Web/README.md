# GTBA Web — prototipo técnico

Aplicación web independiente para validar conducción 3D desde navegador. No reemplaza Unreal Engine ni representa todavía una versión histórica jugable de GTBA.

## Estado actual

- Escena de prueba 3D con Babylon.js.
- Vehículo geométrico temporal para validar escala, cámaras e input. **No es una Chevy ni un modelo histórico.**
- Cinco vistas: conductor, cabina de prueba, seguimiento cercano, seguimiento lejano y lateral.
- Conducción simplificada con teclado y botones táctiles.
- Circuito neutro de prueba con edificios geométricos de escala; no es una reconstrucción de Buenos Aires.
- Sin tráfico, peatones, misiones, audio, guardado ni física vehicular avanzada.
- Sin despliegue público configurado.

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

## Compilar

```sh
npm run build
npm run preview
```

La compilación genera `Web/dist/`. No subir ese directorio al repositorio.

## Controles

| Acción | PC | Pantalla táctil |
|---|---|---|
| Acelerar | W / Flecha arriba | Acelerar |
| Frenar / reversa | S / Flecha abajo | Freno |
| Girar | A-D / flechas izquierda-derecha | ◀ ▶ |
| Freno de mano | Espacio | — |
| Cambiar cámara | 1–5 | Barra superior |

## Próximos hitos

1. Ejecutar y validar el build en CI y en un navegador real.
2. Medir FPS, carga y memoria en PC y Android.
3. Corregir los problemas detectados antes de ampliar la escena.
4. Integrar un GLB histórico solo después de validar el modelo y sus referencias argentinas.
5. Crear un escenario porteño cuando exista documentación visual argentina suficiente.

## Integridad histórica

No usar este placeholder para representar ningún modelo del Archivo Automotor Argentino. Las imágenes, fotografías, referencias históricas y visuales del proyecto GTBA deben proceder de páginas y archivos de Argentina. La escena geométrica actual es exclusivamente un banco de pruebas técnico.
