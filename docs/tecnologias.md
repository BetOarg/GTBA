# Tecnologías y herramientas

## Motor y contenido

- **Unreal Engine 5:** motor previsto para gameplay, render, físicas, streaming y compilación Windows. La versión concreta queda pendiente de comprobar en el equipo.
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

## Compatibilidad

Las versiones exactas de Unreal, Blender, QGIS, plugins y SDK se fijarán cuando se cree el proyecto real y se valide una combinación reproducible. Evitar fijar versiones arbitrarias en esta etapa. Antes de generar el proyecto Unreal se debe comprobar la versión instalada y que el equipo pueda abrir y compilar un proyecto mínimo.

## Hardware

El desarrollo debe contemplar perfiles de calidad. La estación de trabajo local disponible es limitada para Unreal Engine 5; por ello, las pruebas iniciales deben usar escenas pequeñas y calidad reducida. No asumir que una GPU remota resolverá las limitaciones: el ejecutable final debe poder probarse en el hardware objetivo.
