# ADR 0001 — Prototipo web paralelo para GTBA

- Estado: propuesto
- Fecha: 2026-12-28
- Decisión: evaluar una aplicación web nativa en paralelo, sin sustituir Unreal Engine.

## Contexto

GTBA está documentado alrededor de Unreal Engine, pero se quiere evaluar el acceso directo desde navegador. Aún no hay evidencia de un juego Unreal funcional ni de una aplicación web existente en el repositorio auditado.

## Decisión

Crear un prototipo aislado bajo `Web/`. Babylon.js es el candidato inicial, sujeto a una prueba técnica. El prototipo debe cargar un GLB, mostrar una escena pequeña, permitir conducción básica y alternar cinco cámaras.

## Alternativas

1. **Unreal Pixel Streaming:** conserva el runtime Unreal, pero requiere una máquina/servidor que ejecute el juego y transmita vídeo; no es la primera opción para un despliegue gratuito y autónomo.
2. **Three.js:** alternativa web viable, con mayor composición explícita de subsistemas.
3. **Babylon.js:** candidato por ofrecer un conjunto integrado de herramientas 3D; validar antes de consolidar la elección.

## Consecuencias

- Se mantiene intacta la línea Unreal.
- Se añade trabajo y mantenimiento de una segunda plataforma.
- Se podrán reutilizar activos 3D mediante GLB, sujeto a convenciones de escala, materiales y estructura.
- La decisión de migración definitiva queda aplazada hasta contar con métricas y una comparación jugable.

## Condiciones para reconsiderar

Reconsiderar el motor o detener el prototipo si no se alcanza el objetivo mínimo de rendimiento en el equipo de referencia, si la experiencia móvil resulta inviable o si el coste de alojamiento contradice el objetivo de presupuesto inicial cero.
