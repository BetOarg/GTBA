# GTBA Web — especificación multiplataforma adaptativa

**Decisión aprobada:** calidad gráfica adaptativa (adaptive) y plataformas PC + Android + iPhone mediante una misma aplicación web.

## 1. Objetivo
Permitir jugar GTBA desde navegador de escritorio y móvil, compartiendo código, contenido y evolución. La versión web complementa el objetivo principal Unreal Engine; no lo sustituye ni obliga a duplicar el juego completo en Babylon.js.

## 2. Perfiles gráficos
- **Bajo:** resolución interna reducida, sombras desactivadas o mínimas, distancia corta, efectos mínimos y tráfico reducido.
- **Medio:** resolución y distancia moderadas, sombras limitadas, efectos selectivos y tráfico moderado.
- **Alto:** mayor resolución, sombras y distancia superiores, efectos compatibles con el presupuesto de memoria.
- **Dinámico:** ajuste gradual durante la sesión si el rendimiento cae o se recupera.

Los umbrales numéricos quedan pendientes de mediciones reales. La primera implementación de perfiles por capacidades y FPS, con histéresis, está propuesta en la PR #14; no está integrada en main ni calibrada en hardware real. La selección no debe depender exclusivamente del user-agent. La selección manual podrá añadirse cuando exista menú de ajustes.

## 3. Plataformas y entrada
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

## 4. Rendimiento y estabilidad
- Priorizar estabilidad de fotogramas, memoria y temperatura sobre efectos.
- Reducir resolución interna antes de degradar geometría esencial.
- Aplicar límites de distancia, LOD, instancing y carga progresiva.
- Evitar descargas masivas iniciales; separar recursos por sector.
- Suspender o reducir actividad cuando la pestaña queda en segundo plano.
- Recuperarse de pérdida del contexto WebGL cuando sea posible.

## 5. Validación obligatoria
Matriz mínima: escritorio con teclado; Android de gama baja/media/alta; iPhone de generaciones distintas. Registrar modelo, sistema operativo, navegador, versión, tiempo de carga, FPS sostenidos, memoria, temperatura observada, controles, rotación, pausa/reanudación y resultado.

No declarar soporte validado por inferencia ni por emulador. La compatibilidad queda pendiente hasta probar hardware real.

## 6. Alcance y límites actuales
La decisión de producto está aprobada. El prototipo sigue siendo una escena técnica Babylon.js con vehículo geométrico temporal, no un juego histórico completo. La PR #14 implementa en una rama separada perfiles adaptativos, controles multitáctiles, pausa/reanudación y safe areas; la compilación y las pruebas unitarias iniciales ya pasaron en una revisión previa, pero la versión actual sigue pendiente de CI final y de integración. No hay pruebas reales multiplataforma ni despliegue público.

## 7. Orden de implementación
1. Completar revisión y CI de la PR #14, sin fusionar automáticamente.
2. Calibrar perfiles bajo/medio/alto con mediciones de FPS y memoria.
3. Probar teclado, multitouch, pausa/reanudación, safe areas y restauración WebGL en equipos reales.
4. Optimizar carga, distancia de dibujado, LOD, instancing y recursos 3D.
5. Publicar la versión web solo después de superar las pruebas de aceptación.

## 8. Restricciones
- Mantener presupuesto cero: no introducir servicios pagos ni recursos facturables obligatorios.
- Las referencias históricas, imágenes y documentación visual deben proceder de fuentes argentinas.
- No presentar placeholders como modelos históricos.
- Mantener Unreal Engine como dirección principal; la web es una vía adicional de acceso.