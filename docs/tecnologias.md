# Tecnologías y herramientas

## Motor y contenido

- **Unreal Engine 5:** motor elegido para gameplay, render, físicas, streaming y compilación Windows. La versión exacta queda pendiente de confirmar en el equipo antes de generar el proyecto real.
- **Chaos Vehicles:** base de física para el vehículo del jugador; tráfico distante con movimiento simplificado.
- **Blender:** modelado, UV, materiales, animación y preparación de assets.
- **GIS:** QGIS y herramientas abiertas de procesamiento geoespacial; formatos como GeoJSON, GeoPackage y GeoTIFF cuando la licencia y el tamaño lo permitan.
- **Git/GitHub:** historial, revisión, Issues, PR y Releases.
- **Git LFS:** archivos binarios grandes del proyecto.

## Política económica obligatoria

- Presupuesto del proyecto: **cero**.
- Usar únicamente software gratuito y recursos de uso público con licencias compatibles.
- No contratar servicios, comprar datos o licencias, consumir créditos, alquilar GPU ni activar servicios facturables.
- No incorporar herramientas que requieran suscripción para completar el flujo principal.
- No convertir servicios externos, APIs, MCP o almacenamiento remoto en dependencias obligatorias del juego.
- Cualquier recurso que sea gratuito solo para uso personal/no comercial queda excluido del contenido distribuible.

## Decisión de motor

Unreal Engine 5 queda confirmado como motor del proyecto. No se contempla migración a otro motor en esta etapa. La versión instalada y el toolchain se verificarán cuando haya acceso al PC; hasta entonces se avanza con especificaciones independientes de versión, investigación, pipeline de assets y diseño del vertical slice.

No se debe inventar una versión, generar un `.uproject` con asociación incorrecta ni afirmar compilaciones que no hayan ocurrido.

## Compatibilidad y hardware

El desarrollo debe contemplar perfiles de calidad y una escena piloto reducida. La estación de trabajo local registrada es limitada para Unreal Engine 5; por ello:
- empezar con un mapa pequeño y pocos actores;
- no activar Lumen ni Nanite por defecto;
- evitar World Partition hasta que el tamaño real lo justifique;
- utilizar colisiones simples, LOD, culling y pooling;
- limitar Chaos Vehicles completo al vehículo del jugador y a pruebas cercanas;
- medir CPU, memoria, GPU, FPS y estabilidad cuando se pueda ejecutar localmente.

No asumir que una GPU remota resolverá las limitaciones: el ejecutable final debe poder probarse en el hardware objetivo.

## Especificaciones de implementación

- [Plan de implementación del vertical slice](unreal/plan-implementacion-vertical-slice.md)
- [Pipeline Blender → Unreal para vehículos](unreal/pipeline-blender-vehiculos.md)
- [Arquitectura de tráfico y circulación](unreal/arquitectura-trafico.md)
- [Validación de hardware y entorno](validacion-hardware-y-entorno.md)
