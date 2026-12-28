# GTBA Web — plan de validación en dispositivos reales

Este protocolo evita declarar compatibilidad por inferencia. Las pruebas deben ejecutarse sobre la misma build identificada por commit y registrar el resultado real. Emuladores y CI no sustituyen el hardware físico.

## Matriz mínima

| Plataforma | Navegador de referencia | Gama/dispositivo | Estado |
|---|---|---|---|
| PC Windows o Linux | Chromium y Firefox actuales | Escritorio de referencia | PENDIENTE |
| Android | Chrome estable | Gama baja | PENDIENTE |
| Android | Chrome estable | Gama media | PENDIENTE |
| Android | Chrome estable | Gama alta | PENDIENTE |
| iPhone | Safari | Modelo antiguo aún soportado | PENDIENTE |
| iPhone | Safari | Modelo reciente | PENDIENTE |

## Datos que registrar por sesión

- Commit SHA de la build y fecha/hora.
- Modelo exacto del equipo, sistema operativo y versión del navegador.
- Resolución, orientación y relación de aspecto.
- Tiempo hasta primer fotograma y tiempo de carga total.
- FPS promedio y mínimos observados durante una sesión continua de 10 minutos.
- Perfil inicial, cambios automáticos de calidad y estabilidad de fotogramas.
- Memoria disponible/consumo cuando el sistema lo permita; temperatura y throttling observables.
- Respuesta de acelerar, frenar, girar y freno de mano con multitouch.
- Cambio de cámara, pausa manual, cambio de pestaña, bloqueo/desbloqueo y retorno.
- Rotación vertical/horizontal, safe areas y legibilidad del HUD.
- Pérdida/restauración del contexto WebGL si el navegador permite reproducirla de forma segura.
- Resultado por caso: VERDE, ROJO o BLOQUEADO, con evidencia breve.

## Criterios de aceptación

1. La escena inicia sin errores de JavaScript ni fallos WebGL.
2. Los controles no quedan pegados al levantar dedos, cancelar un gesto o cambiar de aplicación.
3. Dos o más acciones táctiles pueden mantenerse a la vez.
4. Pausa y reanudación no producen movimiento acumulado ni saltos de posición.
5. El perfil adaptativo degrada calidad bajo carga sostenida y recupera gradualmente sin oscilación rápida.
6. La interfaz no queda debajo de notch, isla dinámica, barras del sistema o bordes redondeados.
7. No hay bloqueos ni cierres durante 10 minutos de conducción continua.
8. Las limitaciones de rendimiento se registran; no se ocultan reduciendo la duración de la prueba.

## Regla de publicación

No publicar como compatible con PC, Android o iPhone hasta que la plataforma correspondiente tenga pruebas físicas VERDES. Un resultado verde en una sola clase de dispositivo no valida toda la plataforma. Si una prueba no puede ejecutarse, conservar PENDIENTE; si el navegador o el dispositivo no permite una función, registrar BLOQUEADO con el motivo.

La prueba debe realizarse con presupuesto cero y sin servicios externos pagos.