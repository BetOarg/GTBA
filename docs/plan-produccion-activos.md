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


## Repriorización aprobada — tres coupés emblemáticas

La prioridad de producción documental y de investigación queda actualizada por decisión del proyecto. Este orden reemplaza la selección anterior cuando haya conflicto:

1. **CAR-006 — Chevrolet Chevy Coupé Serie 2 Opus 78:** versión local de la gama 1978; contemporánea al escenario.
2. **CAR-010 — Dodge GTX Coupé V8 318 1978:** configuración V8 318; no mezclar con GTX Slant-Six ni Dodge RT.
3. **CAR-040 — IKA Torino 380 W Coupé:** modelo de 1966–1970, tratado como veterano superviviente en 1978 y de aparición excepcional, no como tráfico común.

CAR-007 queda reservado a **Torino TSX Coupé 1978**, independiente del 380 W. La Dodge 1500 Rural CAR-013 se mantiene en su dossier y catálogo, pero queda postergada para una etapa posterior.

### Criterio común de producción

Para cada uno de los tres modelos prioritarios, objetivo de detalle A/B/C se decidirá por función; la ficha debe contemplar carrocería, interior, tablero e instrumental, vano/motor, ruedas, luces, partes móviles, materiales, colisiones, LOD y preparación de conducción. No se declara asset terminado por completar la investigación documental.

### Estado de entrega

Se crearon fichas documentales iniciales y se actualizaron el índice y el catálogo. **No se generaron modelos 3D nuevos, archivos Blender, GLB/FBX ni integración Unreal** en este cambio. La siguiente etapa es cerrar referencias visuales/licencias y cotas por variante antes de construir geometría.


## CAR-003 — Ford Falcon Sprint 1973 confirmado

El usuario confirmó que el año correcto solicitado es **1973**. CAR-003 queda definido como Ford Falcon Sprint argentino de primera etapa (1973–1977, anterior al restyling 1978). La presentación comercial del Sprint fue en mayo de 1973; no debe confundirse con el Falcon Futura 1972 equipado con motor 221 SP, ni con el Sprint restilizado de 1978–1981.

La ficha individual registra mecánica, carrocería, interior, instrumental y diferencias de época. Se mantienen pendientes la selección de unidad patrón por año, cotas cotejadas con documentación primaria, referencias visuales con procedencia y licencias, y modelado 3D. Estado: research; no hay GLB ni integración Unreal confirmados.


## Ampliación de inventario — familia IKA / IKA-Renault

Se amplía el catálogo histórico con la gama argentina de IKA y su etapa IKA-Renault. Se incorporan como filas separadas: Kaiser Carabela, Kaiser Bergantín, Rambler Classic, Rambler Ambassador, Rambler Cross Country, Renault Dauphine y Gordini de fabricación local; variantes Torino 380 coupé y sedán, 300 S, GS 200, TS, L y Grand Routier; además de Gordini TC y Torino Nürburgring como vehículos históricos de competición. CAR-007 (Torino TSX 1978) y CAR-040 (Torino 380 W) permanecen separados.

Los Renault 4, Renault 6 y Renault 12 ya están en el catálogo como CAR-023, CAR-024 y CAR-022; se reconocen como parte de la producción IKA/IKA-Renault sin duplicar IDs.

En utilitarios y comerciales se amplía con Jeep 4x4, Jeep pick-up, Baqueano y Jeep Furgón Utilitario, además del camión IKA Carguero. Se conserva Estanciera (UTL-007) y Gladiator (UTL-008), ya existentes.

**Criterio de 1978:** Jeep puede ser contemporáneo según variante y unidad; la mayor parte de las líneas discontinuadas (Carabela, Bergantín, Rambler, Dauphine/Gordini, Baqueano/Carguero tempranos) quedan como veteranos de frecuencia baja o estáticos hasta encontrar evidencia de supervivencia en Buenos Aires. No se asignan frecuencias de tráfico por el solo hecho de haber sido fabricados en Argentina. Competición queda fuera del tráfico civil.

Fuentes de partida: [Autohistoria — IKA](https://autohistoria.com.ar/marcas-de-autos/ika/), [Test del Ayer — índice](https://www.testdelayer.com.ar/test.htm), [Test del Ayer — blog](https://www.testdelayer.com.ar/el-blog-de-test-del-ayer.htm), [Unocuarentaytres Ortúzar — archivo IKA](https://unocuarentaytresortuzar.blog/marcas/ika/). Verificar denominación, años y detalles de cada subvariante antes del modelado.


## Investigación de familia IKA / IKA-Renault — revisión de cronología

Se incorporó `docs/investigacion-vehiculos-ika.md` como matriz técnica y visual de las familias IKA. La revisión corrige dos errores de clasificación importantes: el Torino 300/300 S es sedán, no existe evidencia suficiente para conservar un supuesto Torino 380 sedán de serie; y el GS 200 corresponde a la evolución presentada en 1973, no a 1972. Se añadieron Renault 850, Torino S/Flotillero, Torino SE y Torino ZX como configuraciones diferenciadas.

El catálogo conserva el Torino Grand Routier 1978–1981 y el ZX 1979–1981 como generaciones de la etapa Renault; el ZX queda explícitamente excluido del parque 1978. La matriz separa variantes de carrocería, mecánica, cronología y uso; antes del modelado se deben cerrar las cotas y las vistas de una unidad patrón.

**Fuentes verificadas para esta revisión:** Autohistoria (cronología de IKA), Autocosmos (gama y mecánicas Torino), AUTOWEB (cronología de versiones), Archivo de autos (gama inicial Torino), TargaSport (generaciones Rambler), Autoweb (Gladiator), UNC (Renault Gordini) y ADEFA (anuarios de producción). Enlaces y límites de uso están en la matriz.


## IKA — descomposición de utilitarios

Se preparan dossiers independientes para UTL-007 Estanciera, UTL-008 Gladiator, UTL-012 Jeep IKA corto, UTL-013 Jeep IKA largo, UTL-014 Baqueano y UTL-015 Estanciera Utilitario. Corrección: el Furgón Utilitario pertenece a Estanciera, no a Jeep. JA-3UA/UB/CB y JA-2PA/PB se separan por chasis y tracción. Gladiator primera serie, T80 y T-1000 se tratan como generaciones visuales diferentes. La documentación basta para separar familias, pero no para cerrar presencia, frecuencia, cotas completas ni unidad patrón de CABA 1978. No se generaron modelos 3D en esta actualización.


## Investigación Rambler — estado y criterio para 1978

Se desarrollan fichas separadas para CAR-043 Classic, CAR-044 Ambassador y CAR-045 Cross Country, además del candidato de servicio EMG-002. La documentación disponible confirma tres carrocerías/familias comerciales y una larga evolución por generaciones; no permite asumir circulación habitual en Buenos Aires en 1978. Classic y Cross Country quedan como supervivientes de baja frecuencia o estáticos hasta localizar evidencia porteña fechada. Ambassador tuvo continuidad de producción más tardía (hasta 1975 según fuentes consultadas), pero también requiere evidencia de unidad superviviente.

La Cross Country fue utilizada históricamente como ambulancia y carroza fúnebre según fuentes secundarias; se toma como base de investigación la Classic Cross Country 660 de 1967, cuya ficha técnica y dimensiones aparecen en una reproducción de prueba de época. Esto no demuestra que fuera ambulancia de fábrica ni que una unidad concreta circulara en CABA en 1978. EMG-002 permanece en research, no en producción 3D.


## Investigación de autobombas MAN-Metz

Se amplía EMG-003 con un dossier de identificación. La evidencia histórica consultada sitúa la incorporación de autobombas MAN-Metz alemanas a Bomberos de la Policía Federal en Buenos Aires desde la década de 1960. Se documentan por separado una MAN-Metz modelo 1957 de Bomberos Voluntarios de Mercedes y una MAN 16.168 asociada a PFA/Bomberos en Retiro, esta última con fabricante de carrocería desconocido. No se ha confirmado que ninguna de esas dos referencias corresponda exactamente a la unidad que circulaba en Buenos Aires en 1978. EMG-003 permanece en research; no producir un modelo final ni inventar carrocería, capacidad, bomba, escalera, insignias o librea.


## Torino — variantes que pueden aparecer en Buenos Aires durante 1978

Se separan tres referencias contemporáneas: CAR-007 TSX coupé (línea 1976–1979, versión 1978 anterior al rediseño de 1979), CAR-059 SE sedán (1973–1978) y CAR-054 Grand Routier sedán, cuya fabricación comenzó el 15 de septiembre de 1978 según fuentes históricas secundarias. El ZX (CAR-060) es 1979–1981 y queda excluido del parque 1978. El Torino 380 W (CAR-040) terminó su producción en 1970 y solo puede aparecer como superviviente antiguo. El anuario ADEFA 1978 publica producción hasta 1977: registra 3.106 TSX y 3.021 SE para 1977, además de 0 Rambler en 1976 y 1977; no debe confundirse ese anuario con cifras de producción del año calendario 1978.
