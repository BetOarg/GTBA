# Arquitectura técnica propuesta

## Principio

Unreal Engine será responsable del runtime y del gameplay. Blender será herramienta de creación de contenido. GIS será el flujo de adquisición, limpieza, georreferenciación y conversión de datos urbanos. GitHub alojará código, documentación y fuentes versionables.

## Subsistemas

- **World/GIS pipeline:** ingestión de datos, CRS, limpieza, validación y exportación.
- **World building:** sectores, streaming, calles, edificios, parques y colisiones.
- **Vehicle system:** input, aceleración, frenado, dirección, suspensión arcade y daños.
- **Traffic system:** rutas, semáforos, vehículos y reglas de circulación.
- **Pedestrian system:** navegación peatonal y zonas de seguridad.
- **Time/environment:** día, noche, clima, iluminación y audio ambiental.
- **Mission system:** objetivos, checkpoints, persecuciones y eventos.
- **Save/config:** progreso, opciones y configuración local.
- **UI/audio/camera:** HUD, cámaras, sonido y accesibilidad.

## Unreal Engine

Evaluar Unreal Engine 5 con World Partition o una estrategia de streaming por sectores según el tamaño real del mapa y las necesidades de memoria. No activar todas las tecnologías de renderizado de alta exigencia por defecto: el perfil de hardware objetivo debe determinar Nanite, Lumen, sombras, distancia de dibujado y calidad.

El repositorio todavía no contiene un proyecto Unreal generado. No crear archivos binarios ficticios ni afirmar que existe una compilación.

## GIS a Unreal

1. Obtener datos con fuente, fecha, licencia y CRS conocidos.
2. Validar geometrías y topología.
3. Reproyectar a un CRS métrico adecuado para el área.
4. Definir origen local, orientación, unidades y escala.
5. Simplificar geometrías cuando corresponda.
6. Exportar capas a formatos de intercambio documentados.
7. Importar y comprobar alineación con puntos de control.
8. Generar colisiones y LOD adecuados.
9. Registrar versión del dataset y parámetros del proceso.

## Coordenadas y precisión

No utilizar grados geográficos como unidades del mundo Unreal. Mantener coordenadas de doble precisión en el procesamiento GIS y convertir a coordenadas locales cercanas al origen al importar. Definir un origen de proyecto y documentar cualquier cambio.

## Recursos y automatización

Higgsfield MCP/Bridge podrá asistir en la generación y transferencia de recursos si las funciones y licencias vigentes lo permiten. No se considera un sustituto del editor Unreal, del pipeline de importación ni de las pruebas del juego.

GPU remota será opcional para tareas pesadas. El proyecto debe poder abrirse, editarse y compilarse en una estación compatible sin depender de una sesión remota específica.
