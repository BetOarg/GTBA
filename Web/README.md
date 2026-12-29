# GTBA Web — prototipo técnico

Aplicación web independiente para validar conducción 3D desde navegador. No reemplaza Unreal Engine ni representa todavía una versión histórica jugable de GTBA.

## Estado actual

- Escena de prueba 3D con Babylon.js.
- Vehículo geométrico temporal para validar escala, cámaras e input. **No es una Chevy ni un modelo histórico.**
- Cinco vistas: conductor, cabina de prueba, seguimiento cercano, seguimiento lejano y lateral.
- Conducción arcade desacoplada del renderizado: aceleración, frenado progresivo, arrastre, freno de mano y dirección suavizada; parámetros provisionales, no física realista.
- Calidad adaptativa inicial con perfiles Bajo/Medio/Alto y ajuste gradual de resolución interna según FPS.
- HUD con perfil de calidad activo, pausa manual y suspensión/reanudación al cambiar de pestaña.
- Entrada táctil con punteros simultáneos; controles de acelerar, frenar, dirección y freno de mano.
- Guía al usuario para girar el dispositivo a horizontal; márgenes compatibles con safe areas.
- Circuito neutro de prueba con edificios geométricos; no es una reconstrucción de Buenos Aires.
- Transformaciones de suelo, calzada, señalización y edificios estáticos congeladas después de asignar sus posiciones; el vehículo y las cámaras permanecen dinámicos.
- Contrato versionado y cargador runtime para activos GLB históricos; CAR-006 permanece en estado `placeholder`.
- Sin tráfico, peatones, misiones, audio, guardado, colisiones ni simulación física vehicular realista.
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

## Pruebas, validación y compilación

```sh
npm test
npm run validate:vehicles
npm run build
npm run preview
```

Las pruebas unitarias verifican la calidad adaptativa, el manifiesto, el cargador GLB y el núcleo de conducción arcade. El validador comprueba que no se declaren GLB inexistentes. La compilación genera `Web/dist/`; no subir ese directorio al repositorio. La congelación de transformaciones estáticas es una optimización de CPU de la escena; su impacto real en FPS debe medirse en dispositivos y no se considera una mejora cuantificada hasta contar con benchmarks.

## Contrato de vehículos GLB

La configuración vive en `src/vehicle-asset-manifest.json`. CAR-006 — Chevrolet Chevy Coupé Serie 2 Opus 78 — está registrado como `placeholder`, con `modelPath: null`. El cargador runtime ya está conectado: solo importa activos `ready` con ruta GLB local; si el estado es `placeholder` o la importación falla, conserva la geometría temporal. No hay todavía un GLB histórico aprobado.

Antes de cambiarlo a `ready`, el GLB debe existir en `public/assets/vehicles/`, ser autocontenido y superar la revisión de escala, ejes, origen, jerarquía, materiales, fidelidad histórica y derechos. Ver [contrato GLB](../docs/web-vehicle-glb-contract.md) y [expediente histórico CAR-006](../docs/vehicles/CAR-006-chevrolet-chevy-serie-2-opus-78.md).

## Controles

| Acción | PC | Pantalla táctil |
|---|---|---|
| Acelerar | W / Flecha arriba | Acelerar |
| Frenar / reversa | S / Flecha abajo | Freno |
| Girar | A-D / flechas izquierda-derecha | ◀ ▶ |
| Freno de mano | Espacio | Mano |
| Cambiar cámara | 1–5 | Barra de cámaras |
| Pausar / continuar | Botón Pausar | Botón Pausar |

## Próximos hitos

1. Medir FPS sostenidos, memoria, temperatura y consumo en PC, Android y iPhone.
2. Calibrar perfiles y umbrales con equipos reales de gama baja, media y alta.
3. Validar orientación, multitouch, pausa/reanudación y recuperación WebGL en Safari iOS y navegadores Android.
4. Completar el expediente histórico, dimensional y de derechos de CAR-006 antes del blockout definitivo.
5. Construir el maestro Blender, exportar un GLB revisado y cambiar CAR-006 a `ready` solo después de validar escala, ejes, origen, fidelidad y derechos.
6. Sustituir el circuito neutro por sectores porteños cuando exista documentación visual argentina suficiente.
7. Evolucionar la dinámica de conducción con pruebas de jugabilidad y colisiones antes de añadir tráfico, peatones, misiones, audio y guardado.

## Integridad histórica

No usar este placeholder para representar ningún modelo del Archivo Automotor Argentino. Las imágenes, fotografías, referencias históricas y visuales del proyecto GTBA deben proceder de páginas y archivos de Argentina. La escena geométrica actual es exclusivamente un banco de pruebas técnico.
