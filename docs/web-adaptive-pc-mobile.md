# GTBA Web — especificación multiplataforma adaptativa

**Decisión aprobada:** calidad gráfica adaptativa (adaptive) y plataformas PC + Android + iPhone mediante una misma aplicación web.

## 1. Objetivo
Permitir jugar GTBA desde navegador de escritorio y móvil, compartiendo código, contenido y evolución. La versión web complementa el objetivo principal Unreal Engine; no lo sustituye ni obliga a duplicar el juego completo en Babylon.js.

## 2. Perfiles gráficos
- **Bajo:** resolución interna reducida, sombras desactivadas o mínimas, distancia corta, efectos mínimos y tráfico reducido.
- **Medio:** resolución y distancia moderadas, sombras limitadas, efectos selectivos y tráfico moderado.
- **Alto:** mayor resolución, sombras y distancia superiores, efectos compatibles con el presupuesto de memoria.
- **Dinámico:** ajuste gradual durante la sesión si el rendimiento cae o se recupera.

Los umbrales numéricos quedan pendientes de mediciones reales. La selección considerará capacidades WebGL/GPU y rendimiento observado; no dependerá exclusivamente del user-agent. Se podrá ofrecer selección manual de calidad cuando exista menú de ajustes.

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
La decisión de producto está aprobada, pero el prototipo sigue siendo una escena técnica Babylon.js con vehículo geométrico temporal. Todavía no hay juego histórico completo, perfiles adaptativos implementados, pruebas reales multiplataforma ni despliegue público. La calidad adaptativa es requisito de implementación, no una función ya disponible.

## 7. Orden de implementación
1. Instrumentación de FPS, tiempo de frame y eventos de contexto WebGL.
2. HUD responsive y safe areas.
3. Entrada unificada para teclado y multitouch.
4. Perfiles bajo/medio/alto y ajuste dinámico con límites conservadores.
5. Pruebas de navegador en equipos reales.
6. Optimización de carga y recursos 3D.
7. Publicación web después de superar las pruebas de aceptación.

## 8. Restricciones
- Mantener presupuesto cero: no introducir servicios pagos ni recursos facturables obligatorios.
- Las referencias históricas, imágenes y documentación visual deben proceder de fuentes argentinas.
- No presentar placeholders como modelos históricos.
- Mantener Unreal Engine como dirección principal; la web es una vía adicional de acceso.