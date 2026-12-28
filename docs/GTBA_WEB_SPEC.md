# GTBA Web — Especificación del prototipo

Estado: propuesta técnica para prototipo paralelo. No reemplaza ni modifica la arquitectura Unreal documentada para el proyecto principal.

## 1. Objetivo

Validar que GTBA pueda jugarse directamente desde un navegador moderno, sin instalación del cliente. El prototipo debe demostrar una experiencia mínima de conducción 3D con un vehículo, interior visible, cambio de cámaras y una zona urbana pequeña.

La primera entrega no pretende reproducir toda Buenos Aires, tráfico complejo, peatones, misiones ni el catálogo completo.

## 2. Decisión de arquitectura

- Crear una aplicación web independiente bajo `Web/`.
- Evaluar Babylon.js como motor candidato principal por sus capacidades integradas de escena, cámaras, materiales, animación, física e interacción.
- Mantener la elección condicionada a una prueba técnica comparativa y a resultados medidos en PC y Android.
- No migrar, borrar ni reestructurar el proyecto Unreal existente.
- Compartir activos maestros cuando sea viable; exportar vehículos y objetos estáticos a glTF/GLB.
- No duplicar ni alterar los IDs del catálogo maestro.

## 3. Alcance del primer prototipo

Incluido:
1. Aplicación web que inicia desde una URL estática.
2. Escena 3D de prueba con iluminación, suelo, colisiones básicas y referencias de escala.
3. Un vehículo placeholder claramente identificado como temporal hasta disponer del modelo correcto de Chevy Coupé Serie 2 Opus 78.
4. Importación de un vehículo GLB real cuando esté validado.
5. Cámaras: conductor/primera persona, cabina, seguimiento cercana, seguimiento lejana y maniobra lateral.
6. Controles de teclado y controles táctiles básicos.
7. Aceleración, frenado, dirección, marcha atrás y freno de mano simplificados.
8. HUD mínimo: velocidad y ayuda de controles.
9. Carga progresiva y gestión básica de errores de recursos.

Fuera de alcance inicial:
- Ciudad completa de Buenos Aires.
- Tráfico, peatones, policía y misiones.
- Multijugador, cuentas, guardado remoto o backend.
- Simulación mecánica realista.
- Física avanzada de daños.
- Sustituir Unreal como plataforma principal.

## 4. Requisitos funcionales y aceptación

| ID | Requisito | Criterio verificable |
|---|---|---|
| WEB-001 | Inicio web | La aplicación carga desde una URL HTTPS sin instalar software. |
| WEB-002 | Escena 3D | Se visualiza una escena 3D y el vehículo sin errores bloqueantes. |
| WEB-003 | Cambio de cámara | Las cinco vistas se pueden alternar durante la conducción. |
| WEB-004 | Interior | La cámara de conductor muestra el interior real del modelo; no una cabina inventada. |
| WEB-005 | Conducción | Acelerar, frenar, girar y retroceder producen respuestas observables. |
| WEB-006 | Teclado | Controles documentados y funcionales en PC. |
| WEB-007 | Táctil | Controles en pantalla utilizables en Android. |
| WEB-008 | Recursos | GLB y texturas se cargan desde rutas locales del despliegue, con errores informados. |
| WEB-009 | Adaptación | La interfaz se adapta a orientación vertical y horizontal. |
| WEB-010 | Integridad | No se modifica el catálogo histórico ni el proyecto Unreal. |

## 5. Rendimiento: objetivos provisionales

Medir en lugar de declarar compatibilidad sin pruebas.

- PC de referencia: equipo Windows disponible para el proyecto, con Ryzen 3 3200, 8 GB RAM y GPU AMD de 3 GB según datos aportados anteriormente.
- Android: probar en el dispositivo real de desarrollo antes de ampliar alcance.
- Objetivo inicial: mantener 30 FPS o más en la escena de prueba en el equipo de referencia, con calidad ajustable.
- Registrar FPS promedio, mínimos observados, tiempo de carga, memoria aproximada, tamaño de descarga y errores de consola.
- Reducir polígonos, materiales, resolución de texturas y sombras si no se alcanza el objetivo.
- No prometer 60 FPS ni compatibilidad universal hasta medir.

## 6. Organización propuesta

```
Web/
  README.md
  package.json
  index.html
  src/
    app/
    scene/
    vehicle/
    cameras/
    input/
    ui/
    loading/
  public/
    vehicles/
    environments/
    textures/
  tests/
docs/
  GTBA_WEB_SPEC.md
  adr/
    0001-gtba-web-parallel-prototype.md
```

La estructura es objetivo de implementación, no una afirmación de que esos archivos ya existan.

## 7. Vehículos y activos

- Blender conserva los archivos maestros editables.
- GLB es el formato de entrega web inicial.
- Separar carrocería, ruedas, cristales, luces e interior cuando la licencia y el modelo lo permitan.
- Definir pivotes, ejes, escala y nombres de nodos en una convención documentada.
- No presentar un modelo genérico como Chevy Opus 78.
- El vehículo histórico se incorpora únicamente después de verificar referencias argentinas de esa versión.
- Las fuentes visuales e históricas del proyecto deben provenir exclusivamente de páginas, archivos y publicaciones de Argentina, según la regla general de GTBA.

## 8. Datos geográficos y escenario

- Primera escena: circuito de prueba pequeño y controlado, no una reconstrucción completa de Buenos Aires.
- Cuando se incorporen calles, edificios, señalética o mobiliario histórico, documentar procedencia y licencia.
- Para investigación visual e histórica usar únicamente fuentes argentinas.
- Mantener la geografía aproximada y jugable definida para GTBA; no exigir exactitud cartográfica absoluta.
- No descargar ni redistribuir datos sin verificar sus condiciones de uso.

## 9. Calidad y pruebas

Cada incremento debe incluir:
- Instrucciones reproducibles de instalación y ejecución.
- Verificación de build de producción.
- Prueba de carga de escena.
- Prueba de cambio de cámaras.
- Prueba de controles de teclado.
- Prueba táctil en Android antes de declarar soporte móvil.
- Registro de limitaciones conocidas.

No marcar una prueba como aprobada si no se ejecutó realmente.

## 10. Despliegue

- Preferir hosting estático HTTPS para el prototipo inicial.
- Verificar límites gratuitos de almacenamiento, transferencia y tamaño de archivos antes de seleccionar proveedor.
- No incorporar servicios pagos, claves secretas, cuentas ni backend en el prototipo inicial.
- Mantener un proceso de publicación separado del desarrollo y sin despliegue automático hasta verificar el flujo.

## 11. Puertas de decisión

1. **P0 — Especificación:** revisión de alcance, riesgos y estructura.
2. **P1 — Prueba de motor:** escena vacía, cámara, input y carga GLB.
3. **P2 — Conducción:** vehículo temporal, física simplificada y cinco cámaras.
4. **P3 — Vehículo GTBA:** integrar la Chevy Opus 78 solo cuando exista modelo documentado y validado.
5. **P4 — Escenario porteño:** incorporar una zona argentina documentada.
6. **P5 — Comparación:** medir navegador frente a la ruta Unreal y decidir continuidad.

No avanzar de puerta si falla un criterio de aceptación crítico.

## 12. Riesgos abiertos

- Rendimiento de WebGL/WebGPU en GPU integrada o de baja memoria.
- Diferencias de controles y rendimiento entre navegadores móviles.
- Peso de texturas y geometría de vehículos detallados.
- Licencias de mapas, fotografías, modelos y sonidos.
- Disponibilidad de hosting gratuito con transferencia suficiente.
- Complejidad de replicar la calidad visual de Unreal en navegador.

## 13. Estado

Esta especificación define el alcance propuesto. No representa una aplicación web implementada, un vehículo terminado, una prueba de rendimiento ni un despliegue.
