# Biblioteca de vehículos — GTBA / Buenos Aires, década de 1970

Biblioteca central de modelos históricos del proyecto. El catálogo maestro sigue siendo `catalog.csv`; esta carpeta organiza la investigación, producción y entregas. **Total actual: 427 registros**, distribuidos por familia:

## Familias

- [Automóviles](Library/Cars/README.md) — 118 registros
- [Taxis y configuraciones de servicio](Library/Taxis/README.md) — 7 registros
- [Chasis de colectivos](Library/Buses/Chassis/README.md) — 28 registros
- [Carrocerías de colectivos](Library/Buses/Bodies/README.md) — 23 registros
- [Camiones](Library/Trucks/README.md) — 52 registros
- [Pick-ups](Library/Utility/Pickups/README.md) — 17 registros
- [Utilitarios especializados](Library/Utility/Specialized/README.md) — 25 registros
- [Emergencias](Library/Emergency/README.md) — 6 registros
- [Motocicletas, motonetas y ciclomotores](Library/Motorcycles/README.md) — 93 registros
- [Tractores y maquinaria agrícola](Library/Agricultural/README.md) — 58 registros

Los conteos son los índices vigentes de la rama de trabajo y deben mantenerse sincronizados con `catalog.csv`. Chasis y carrocerías de colectivos son inventarios separados, no duplicados de una misma unidad.

## Archivos por vehículo

Cada modelo tendrá una carpeta propia cuando comience su producción, nombrada con su ID estable, por ejemplo `CAR-006_Chevrolet-Chevy-Serie-2-Opus-78`. Dentro se conservarán, cuando existan entregas reales:

- `Source/`: archivo editable Blender (.blend) y recursos propios vinculados.
- `Exports/GLB/`: exportación autocontenida para inspección/intercambio.
- `Exports/Unreal/`: FBX u otro formato de importación validado.
- `References/`: inventario de enlaces, fechas, notas, derechos y licencias; no copiar material protegido sin permiso.
- `README.md`: ficha histórica, decisiones de modelado, versiones y checklist de aceptación.

No crear archivos binarios vacíos ni declarar entregas inexistentes. Las carpetas de producción se crean al existir una entrega real.

## Niveles de detalle

- **A — Maestro detallado:** exterior e interior completos, vano motor, trenes, habitáculo, tablero, materiales, piezas móviles y documentación. Es el nivel objetivo del archivo fuente para los vehículos emblemáticos.
- **B — Juego cercano:** derivado optimizado del maestro, con exterior e interior visibles, ruedas/luces funcionales, colisiones y LOD.
- **C — Fondo/estático:** derivado de menor coste, con silueta y rasgos identificatorios conservados.

El maestro detallado no se degrada para cumplir el presupuesto del juego: las versiones optimizadas se derivan de él. El nivel A/B/C depende de la función en el juego, no se deduce automáticamente de la prioridad P0–P3 del catálogo.

## Reglas históricas y técnicas

- La ambientación general abarca 1970–1979. Los años concretos se registran para identificar variantes y cronologías verificables, no para fijar un único año como identidad del juego. Incluir vehículos anteriores cuando correspondan al parque de época; no exigir evidencia individual de circulación en Buenos Aires para cada modelo.
- No inferir frecuencia en CABA por producción nacional o por una prueba periodística.
- No mezclar variantes de años distintos ni combinar piezas de diferentes restylings.
- En colectivos, chasis y carrocería son registros/activos separados.
- Taxi, patrullero, ambulancia y autobomba requieren evidencia de configuración y librea.
- Registrar procedencia, fecha y licencia de cada referencia. No redistribuir fotos protegidas sin permiso.
- Distinguir medidas verificadas, medidas publicadas aún no cotejadas y aproximaciones artísticas.
- Aplicar la [política de referencias fotográficas argentinas](../../docs/politica-referencias-fotograficas-vehiculos-argentinos.md), que incorpora MercadoLibre Argentina como fuente visual complementaria para todas las familias.

## Pipeline de producción

Investigación de variante → selección de unidad patrón → referencias y derechos → cotas → blockout dimensional → carrocería exterior → interior → vano motor y conjuntos mecánicos visibles → piezas funcionales → materiales/UV → rig y colisiones → LOD → exportación → Unreal → QA histórico, visual y de rendimiento.

## Primera tanda de automóviles emblemáticos

Orden de producción acordado:

1. **CAR-006 — Chevrolet Chevy Coupé Serie 2 Opus 78.**
2. **CAR-010 — Dodge GTX Coupé V8 318, 1978.**
3. **CAR-007 — IKA-Renault Torino TSX Coupé, 1978.**
4. **CAR-003 — Ford Falcon Sprint, modelo 1973.**

El Falcon Standard conceptual existente se conserva como antecedente de pipeline, no reemplaza al Sprint ni altera este orden. El Dodge 1500 queda fuera de esta primera tanda.

## Documentación de producción

- [Estándar de producción 3D de vehículos](../../docs/unreal/estandar-produccion-vehiculos-3d.md)
- [Pipeline Blender → Unreal](../../docs/unreal/pipeline-blender-vehiculos.md)
- [Lote 01 — proxies y conceptos existentes](../../docs/unreal/produccion-3d-lote-01-vehiculos.md)

**Estado:** organización documental e inventario creados; no implica que los vehículos estén modelados ni validados.


## Actualización del inventario industrial — 26-12-2026

- Catálogo actualizado a 351 registros.
- Se incorporan TRK-041 (Ford F-250), TRK-042 (Mercedes-Benz L 914) y BUS-047 (Mercedes-Benz LO 914).
- BUS-012 queda identificado como Ford B-600, chasis de colectivo, separado del camión F-600 TRK-005.
- UTL-038 (Ford Falcon Ranchero) se clasifica correctamente como pick-up; conserva su ID.
- El índice de vehículos mantiene separados camiones, chasis de colectivos y pick-ups. Los registros existentes no se eliminan ni se renumeran.

## Ampliación Fiat Concord — 26-12-2026

- Se incorporan **TRK-049 Fiat 697 BN**, camión militar especial 6x6, y **BUS-051 Fiat 697 B**, chasis de ómnibus.
- Se separan ambas denominaciones del 697 N/T civil; no se fusionan registros.
- El catálogo pasa a **362 registros**: 49 camiones y 28 chasis de colectivos. Los 360 IDs previos permanecen intactos.
- La discrepancia entre la clasificación de ADEFA para 697 B y el manual técnico de identificación queda documentada en los índices y el dossier histórico.

## Ampliación de camiones — Unimog y auditoría ADEFA

- Se incorporan TRK-050 Mercedes-Benz Unimog U 416 y TRK-051 Unimog U 421.
- Se actualizan 18 fichas existentes con cronologías, variantes y cifras ADEFA 1978 por modelo.
- El catálogo maestro pasa de 362 a 364 registros; el índice de camiones pasa de 49 a 51.
- Los acumulados ADEFA se documentan como producción histórica y no como parque circulante. Las cifras no desglosadas permanecen a nivel de familia.

## Ampliación Chevrolet — C-30 y códigos internos GM

- Se incorpora TRK-052 Chevrolet C-30 (CS 31003), camión liviano naftero de 1969–1973, 1.404 unidades.
- Se documentan en TRK-007 los códigos internos D-6503/D-6803 y CD 51703/52003/61703/62003/71703/72003, sin asignar equivalencias comerciales no demostradas.
- El catálogo maestro alcanza 365 registros y el índice de camiones 52.
