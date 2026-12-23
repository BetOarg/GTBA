# Plan de producción y control de activos — GTBA

## Objetivo

Convertir el catálogo histórico en una cola de producción que pueda ejecutarse por etapas sin perder requisitos. El catálogo maestro está en [Assets/Vehicles/catalog.csv](../Assets/Vehicles/catalog.csv); el contexto histórico y las fichas extensas permanecen en [registro-activos-3d.md](registro-activos-3d.md).

## Fuente de verdad

- Assets/Vehicles/catalog.csv: una fila por activo o variante identificable. Mantener IDs estables; no reutilizar IDs borrados.
- docs/registro-activos-3d.md: razonamiento histórico, fuentes, ficha detallada, reglas de modelado.
- docs/vehiculos-y-transito-1978.md: función del tráfico y requisitos de simulación.
- docs/recursos-y-licencias.md: política de procedencia y derechos.

El CSV conserva también los modelos que no entran en la primera versión. backlog significa reservado, no aprobado históricamente ni modelado.

## Estados controlados

### Producción
1. backlog: inventariado para etapa futura.
2. research: investigación histórica y técnica.
3. blocked: no avanzar por licencia, evidencia, dependencia o hardware.
4. reference_ready: referencias y variante aprobadas.
5. blockout: volumen y proporciones preliminares.
6. modeling: geometría de producción.
7. materials: materiales y texturas.
8. rig_physics: ruedas, dirección, puertas, colisiones y física.
9. audio: motor, escape, bocina y sonidos de servicio.
10. integration: importado e integrado en Unreal.
11. qa: control histórico, visual y de rendimiento.
12. validated: aceptación completa.
13. excluded: fuera del período o alcance; conservar registro y motivo.

### Evidencia histórica
- needs_*: requiere investigación concreta.
- documented: existe fuente suficiente para el dato descrito.
- verified: corroborado por fuentes independientes y referencia visual fechada.
- Nunca usar verified para inferir presencia local a partir de un dato nacional general.

## Reglas de variantes

- Cada carrocería de colectivo es un asset distinto vinculado a un chasis compatible; no asumir combinaciones sin foto/ficha.
- Taxi, patrullero, ambulancia y autobomba son configuraciones de servicio explícitas, no simples cambios de color.
- Un modelo base puede compartir geometría con variantes solo si año, carrocería y dimensiones coinciden.
- Una variante histórica incierta se conserva como backlog con needs_*, no se inventa.
- Las frecuencias de tráfico serán parámetros de diseño hasta que existan datos históricos suficientes.

## Orden de producción aprobado para prototipo

### Lote 0 — validación de pipeline
- Probar un vehículo genérico CC0 solo para importación, escala, colisión y rendimiento.
- No presentarlo como vehículo histórico final.

### Lote 1 — núcleo jugable
- Ford Falcon sedán: vehículo del jugador (P0).
- Mercedes-Benz LO 1114 con una carrocería porteña cuya combinación esté documentada.
- Peugeot 504 particular/taxi como variante de servicio.
- Fiat 128 y Chevrolet Chevy para comprobar diversidad de siluetas.
- Un tramo compacto de Palermo/Libertador, una parada, semáforos y peatones básicos.

### Lote 2 — servicios y vida urbana
- Ford Falcon patrullero, con fuerza y librea verificadas.
- Rambler Cross Country ambulancia, cuando se identifique una unidad y conversión coherentes.
- MAN autobomba, solo tras identificar modelo, carrocería y organismo.
- Camión Mercedes-Benz L 1114, Ford F-100 y taxi adicional.

### Lote 3 — expansión del parque
- Resto de automóviles, taxis, colectivos/carrocerías, camiones y utilitarios según demanda de escena y evidencia.
- Veteranos de baja frecuencia y unidades estáticas.
- Variantes deportivas y de flotas especiales.

## Criterios de salida por activo

Un asset no pasa a validated hasta tener:
- variante/año con evidencia;
- dimensiones contrastadas;
- referencias frontal, lateral, trasera y tres cuartos;
- licencia/procedencia de cada recurso externo;
- archivo fuente editable Blender;
- exportación e importación Unreal reproducibles;
- escala, pivote, colisiones, LOD y materiales revisados;
- prueba en el hardware objetivo;
- revisión histórica y técnica registrada.

## Restricciones de rendimiento

El hardware objetivo de referencia es modesto. No se debe producir una flota completa de alta densidad antes de medir un vertical slice. Usar física completa solo para jugador y vehículos cercanos necesarios; tráfico lejano con movimiento simplificado, pooling, LOD y materiales compartidos. No fijar budgets numéricos definitivos hasta medir en una build real.

## Dependencias que bloquean el modelado final

- Versión exacta de Unreal Engine y entorno Windows de compilación.
- Referencias históricas suficientes por variante.
- Derechos de uso de fotos, logotipos, sonidos y modelos.
- Flujo de importación Blender → Unreal validado.
- Prueba de rendimiento con un activo real.

## Qué significa “terminado”

El registro documental y el diseño de producción pueden completarse en GitHub. El videojuego no puede declararse terminado hasta que exista proyecto Unreal, assets fuente, gameplay implementado, builds reproducibles y pruebas en hardware. Este plan no sustituye esas entregas.


## Primer lote de producción 3D iniciado

Se incorporó un generador procedural Blender para el kit modular de entorno de diez piezas. El código fuente está en `scripts/generate_environment_blockout_blender.py` y el protocolo de ejecución/aceptación en [produccion-3d-lote-00-entorno.md](unreal/produccion-3d-lote-00-entorno.md).

Estado real: SCRIPT_READY. No se marca ningún activo como modelado, exportado, importado ni validado hasta ejecutar Blender y revisar los archivos generados. Las dimensiones del lote son artísticas/provisionales, no mediciones históricas.


## Lote 01 — proxies vehiculares

Se generaron dos proxies GLB: sedán genérico y colectivo genérico. El generador reproducible está en `scripts/generate_vehicle_proxies.py`; el protocolo y limitaciones están en [produccion-3d-lote-01-vehiculos.md](unreal/produccion-3d-lote-01-vehiculos.md).

CAR-001 (Ford Falcon) y BUS-001 (Mercedes-Benz LO 1114) continúan siendo los objetivos históricos de modelado, pero sus registros se marcan como `proxy_generated` / `ARTISTICO` únicamente para señalar que hay un proxy de escala asociado. Los proxies no son esos vehículos ni sus dimensiones de fábrica.


## Concepto CAR-001 — Ford Falcon Standard 1978

Se generó un concepto GLB low-poly a partir de las cotas publicadas de un folleto Ford Motor Argentina y de descripciones específicas de la línea 1978. Se incorporó una ficha de producción y un generador reproducible en `scripts/generate_falcon_1978_standard.py`. El registro de evidencia incorpora cuatro fuentes con su validez temporal y condiciones de uso.

Estado: `blockout` / `APPROXIMATED`. Es un modelo conceptual, no una réplica final. El ancho publicado corresponde a carrocería; los espejos amplían los bounds visuales. No se han validado colisiones, UV, LOD, rig de ruedas ni importación Unreal.

 
## Interior de cabina — CAR-001

Se añadió un GLB derivado con interior de blockout para probar cámara de conducción: asientos delanteros y traseros, tablero, volante, palanca, consola, paneles de puertas y pedales. El interior es provisional y no representa el acabado original de fábrica. Requiere referencias visuales de cabina 1978 antes de cualquier refinamiento histórico.


## Biblioteca central de vehículos (estructura creada)

La biblioteca se encuentra en `Assets/Vehicles/Library/`, con índices por familia y enlaces al catálogo maestro. Cada activo tendrá carpeta individual al comenzar su producción, identificada por el ID estable. La ficha individual registrará evidencia, cotas, vistas, derechos, fuente Blender, exportaciones y QA.

Niveles A/B/C describen el detalle requerido por función jugable y no sustituyen las prioridades P0–P3. Los archivos binarios se incorporan solo después de generarse y verificarse; no se crean placeholders que puedan confundirse con entregables.


## Primeras fichas individuales de la biblioteca

Se han creado dossiers para CAR-001 (Ford Falcon Standard 1978), CAR-013 (Dodge 1500 M 1.8 Rural 1978), CAR-039 (Peugeot 504 TN 1978) y BUS-001 (familia de chasis LO 1114). El resto de los 92 registros permanece en sus índices por familia y se convertirá en dossier individual al iniciar su investigación/modelado.

Se corrigió el estado de CAR-013 y CAR-039 a `research`: sus investigaciones y scripts/documentación no equivalen a GLB generado. En particular, el script Dodge Rural no tiene ejecución/archivo resultante confirmados; no se atribuye una validación no comprobada.
