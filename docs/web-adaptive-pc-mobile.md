# GTBA Web — especificación multiplataforma adaptativa

**Decisión de producto:** una misma aplicación web para PC, Android e iPhone, con calidad gráfica adaptativa.

## Objetivo
Permitir jugar GTBA desde navegador de escritorio y móvil compartiendo código y contenido. La web complementa Unreal Engine como dirección principal; no lo reemplaza ni obliga a duplicar el juego completo en Babylon.js.

## Perfiles gráficos
- **Bajo:** resolución interna reducida, sombras desactivadas o mínimas, distancia corta, efectos mínimos y tráfico reducido.
- **Medio:** resolución y distancia moderadas, sombras limitadas, efectos selectivos y tráfico moderado.
- **Alto:** mayor resolución, sombras y distancia superiores, efectos compatibles con el presupuesto de memoria.
- **Dinámico:** ajuste gradual durante la sesión si el rendimiento cae o se recupera.

La implementación inicial de perfiles adaptativos ya está integrada en main mediante PR #14. Los umbrales todavía requieren calibración con mediciones reales. La selección no debe depender exclusivamente del user-agent; se debe combinar detección de capacidades con rendimiento observado.

## Plataformas y entrada
### PC
- Teclado como entrada inicial; gamepad como mejora posterior.
- HUD adaptable a monitor y ventana redimensionable.

### Android
- Controles táctiles grandes y separados.
- Multitouch para acelerar, frenar y girar simultáneamente.
- Escala adaptable a distintas relaciones de aspecto y densidades.

### iPhone
- Safari como referencia primaria de validación.
- Respetar safe areas, notch/isla dinámica y barras del sistema.
- Gestionar pausa, reanudación y pérdida/restauración del contexto gráfico.

### Orientación
- Juego horizontal como objetivo de experiencia.
- Indicación clara si el dispositivo está en vertical; no depender de mecanismos de bloqueo no soportados por el navegador.

## Rendimiento y estabilidad
- Priorizar estabilidad de fotogramas, memoria y temperatura sobre efectos.
- Reducir resolución interna antes de degradar geometría esencial.
- Aplicar límites de distancia, LOD, instancing y carga progresiva.
- Evitar descargas masivas iniciales; separar recursos por sector.
- Suspender o reducir actividad cuando la pestaña queda en segundo plano.
- Recuperarse de pérdida del contexto WebGL cuando sea posible.

## Validación obligatoria
Matriz mínima: escritorio con teclado; Android de gama baja/media/alta; iPhone de generaciones distintas. Registrar modelo, sistema operativo, navegador, versión, tiempo de carga, FPS sostenidos, memoria, temperatura observada, controles, rotación, pausa/reanudación y resultado.

No declarar soporte validado por inferencia ni por emulador. La compatibilidad queda pendiente hasta probar hardware real.

## Alcance y límites actuales
El prototipo sigue siendo una escena técnica Babylon.js con vehículo geométrico temporal, no un juego histórico completo. La calidad adaptativa, controles multitáctiles, pausa/reanudación y safe areas están en el código de la rama principal; falta validar dispositivos físicos y calibrar umbrales. No hay pruebas reales multiplataforma ni despliegue público.

## Orden de implementación
1. Calibrar perfiles bajo/medio/alto con mediciones de FPS y memoria.
2. Probar teclado, multitouch, pausa/reanudación, safe areas y restauración WebGL en equipos reales.
3. Optimizar carga, distancia de dibujado, LOD, instancing y recursos 3D.
4. Integrar un GLB histórico solo después de validar modelo y referencias argentinas.
5. Publicar la versión web solo después de superar las pruebas de aceptación.

## Restricciones
- Mantener presupuesto cero: no introducir servicios pagos ni recursos facturables obligatorios.
- Las referencias históricas, imágenes y documentación visual deben proceder de fuentes argentinas.
- No presentar placeholders como modelos históricos.
- Mantener Unreal Engine como dirección principal; la web es una vía adicional de acceso.
