# Tecnologías y herramientas

## Motor y contenido

- **Unreal Engine 5:** motor previsto para gameplay, render, físicas, streaming y compilación Windows.
- **Blender:** modelado, UV, materiales, animación y preparación de assets.
- **GIS:** QGIS y herramientas abiertas de procesamiento geoespacial; formatos como GeoJSON, GeoPackage y GeoTIFF cuando la licencia y el tamaño lo permitan.
- **Git/GitHub:** historial, revisión, Issues, PR y Releases.
- **Git LFS:** archivos binarios grandes del proyecto.

## Servicios opcionales

- **Higgsfield MCP/Bridge:** investigar capacidades, límites, términos y compatibilidad actuales antes de integrar.
- **GPU remota RTX PRO 6000:** usar solo para tareas que requieran memoria o potencia adicional y con aprobación de presupuesto.
- Los servicios externos no serán dependencias obligatorias para ejecutar el juego final.

## Política de costo

Priorizar software gratuito y de uso público. “Gratis” no significa automáticamente libre de restricciones: revisar licencia, uso comercial, atribución, límites, retención de datos y condiciones de exportación.

No activar servicios facturables, comprar créditos, alquilar GPU ni consumir APIs pagas sin aprobación explícita.

## Compatibilidad

Las versiones exactas de Unreal, Blender, QGIS, plugins y SDK se fijarán cuando se cree el proyecto real y se valide una combinación reproducible. Evitar fijar versiones arbitrarias en esta etapa.

## Hardware

El desarrollo debe contemplar perfiles de calidad. La estación de trabajo local disponible es limitada para Unreal Engine 5; por ello, las pruebas iniciales deben usar escenas pequeñas y calidad reducida. Una GPU remota puede ayudar a compilar o renderizar, pero no elimina la necesidad de probar el ejecutable en hardware objetivo.
