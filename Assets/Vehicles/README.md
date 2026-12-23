# Biblioteca de vehículos — GTBA / Buenos Aires 1978

Biblioteca central de modelos históricos del proyecto. El catálogo maestro sigue siendo `catalog.csv`; esta carpeta organiza el trabajo y sus futuras entregas.

## Familias

- [Automóviles](Library/Cars/README.md) — 105 registros
- [Taxis y configuraciones de servicio](Library/Taxis/README.md) — 7 registros
- [Chasis de colectivos](Library/Buses/Chassis/README.md) — 15 registros
- [Carrocerías de colectivos](Library/Buses/Bodies/README.md) — 23 registros
- [Camiones](Library/Trucks/README.md) — 28 registros
- [Pick-ups](Library/Utility/Pickups/README.md) — 13 registros
- [Utilitarios](Library/Utility/Specialized/README.md) — 18 registros
- [Emergencias](Library/Emergency/README.md) — 6 registros
- [Motocicletas, motonetas y ciclomotores](Library/Motorcycles/README.md) — 20 registros
- [Tractores y maquinaria agrícola](Library/Agricultural/README.md) — 2 registros

## Archivos por vehículo

Cada modelo tendrá una carpeta propia cuando comience su producción, nombrada con su ID estable, por ejemplo `CAR-001_Ford-Falcon_1978`. Dentro se conservarán:

- `Source/`: archivo editable Blender (.blend).
- `Exports/GLB/`: exportación autocontenida para inspección/intercambio.
- `Exports/Unreal/`: FBX u otro formato de importación validado.
- `References/`: enlaces, fechas, notas y licencias.
- `README.md`: ficha individual y checklist de aceptación.

No crear archivos binarios vacíos. Las carpetas se crean al existir una entrega real.

## Niveles de detalle

- **A — Conducible:** exterior e interior detallados, tablero, piezas móviles, ruedas, materiales, rig, colisiones y LOD.
- **B — Tráfico cercano:** exterior completo, interior visible, luces/ruedas funcionales y colisión simplificada.
- **C — Fondo/estático:** silueta y rasgos identificatorios optimizados.

El nivel A/B/C depende de la función en el juego, no se deduce automáticamente de la prioridad P0–P3 del catálogo.

## Reglas históricas

- 1978 es el año de referencia; vehículos más antiguos solo como supervivientes documentados.
- No inferir frecuencia en CABA por producción nacional o por una prueba periodística.
- No mezclar variantes de años distintos.
- En colectivos, chasis y carrocería son registros/activos separados.
- Taxi, patrullero, ambulancia y autobomba requieren evidencia de configuración y librea.
- Registrar procedencia y licencia de cada referencia. No redistribuir fotos protegidas sin permiso.

## Pipeline de producción

Investigación → referencias/licencias → cotas → blockout → exterior → interior → detalles funcionales → materiales → rig/física → LOD/colisiones → exportación → Unreal → QA histórico y rendimiento.

**Estado:** organización documental creada; no implica que los vehículos estén modelados ni validados.

## Investigación histórica

- [Familia IKA / IKA-Renault: cronología, variantes y plan de referencias](../../docs/investigacion-vehiculos-ika.md)
