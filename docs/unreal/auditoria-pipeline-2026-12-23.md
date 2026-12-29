# Auditoría del pipeline Blender → Unreal — 23-12-2026

**Alcance:** se ejecutaron los scripts reales en Linux con Blender 5.3.1 (módulo `bpy`) y trimesh. **Unreal no se probó:** no hay instalación disponible ni archivo `.uproject`. Nada de lo que sigue valida una importación en Unreal.

## Resultado

| Tramo | Estado |
|---|---|
| Generadores de blockouts (Python) | VERDE después de la corrección |
| Kit de entorno en Blender | VERDE en ejecución; pivotes por revisar |
| Andamiaje de la Chevy (CAR-006) | VERDE: corre dos veces sin duplicar objetos |
| Paso de `.blend` de vehículo a GLB/FBX | ROJO: no existe script ni preset |
| Importación en Unreal | BLOQUEADO |
| Equipo objetivo para usar el editor de Unreal 5 | ROJO en papel, sin medir |

## 1. Defectos encontrados y corregidos

Afectaban a los cinco GLB de vehículos: dos proxies, Falcon exterior, Falcon con interior y Dodge 1500 Rural.

| Defecto | Medición antes | Medición después |
|---|---|---|
| Los autos salían acostados de lado: se escribía Z arriba en un formato que usa Y arriba | Falcon: 4,73 de largo × 1,39 de ancho × **1,86 de alto** | 4,73 × 1,86 × 1,39 (el ancho incluye espejos) |
| No apoyaban en el piso | Punto más bajo a −0,93 m | A 0,01 m |
| Todas las piezas tenían el pivote en el origen: las ruedas no podían girar sobre su eje | 62 de 62 | 0 de 62 |
| Un material por pieza | 62 materiales | 8 |
| El interior del Falcon fallaba si no se generaba antes el exterior | Error | Corre solo |
| El GLB del Dodge se guardaba en `Assets/`, no en `Build/3D/` como dice su ficha | — | Corregido |
| `trimesh` no figuraba en ningún archivo de dependencias | — | `requirements-3d.txt` |

La conversión quedó en un solo lugar, `scripts/vehicle_glb.py`. `tests/test_vehicle_glb.py` genera los cinco archivos desde una copia limpia y revisa ejes, apoyo en el piso, pivotes y materiales.

**Los GLB entregados antes de esta fecha tienen estos defectos.** Hay que regenerarlos.

Siguen sin UV, LOD, colisiones ni rig. Son blockouts, no modelos terminados.

## 2. Reproducibilidad

Cada generador se corrió dos veces en carpetas separadas:

- Vehículos: archivos idénticos byte a byte.
- Entorno: 8 de 10 GLB idénticos. ENV-007 y ENV-009 cambian de hash, aunque sus dimensiones y vértices coinciden. Compararlos por geometría, no por hash.
- El `.blend` también cambia de hash en cada corrida.

```bash
pip install -r requirements-3d.txt
python scripts/generate_vehicle_proxies.py
python scripts/generate_falcon_1978_interior.py
python scripts/generate_dodge_1500_rural_1978.py
blender --background --python scripts/generate_environment_blockout_blender.py -- --output-dir Build/3D/Environment
```

## 3. Pendientes del procedimiento

1. **Eje frontal.** El estándar y el andamiaje de la Chevy ponen el frente en +Y de Blender. En la prueba, +Y se exportó como −Z de glTF, y glTF define el frente en +Z: el auto queda mirando al revés. Con el frente en **−Y** sale bien y coincide con la vista frontal de Blender. Conviene decidirlo antes de modelar la Chevy, porque después obliga a girar todo.
2. **Falta el exportador de vehículos desde Blender.** El estándar pide un preset versionado y una pieza de calibración, y todavía no existen.
3. **Estados incompatibles.** El pipeline usa `dimensions_ready`, `source_complete`, `exported`, `unreal_imported` y `qa_passed`. El validador no los acepta: si alguien los carga en el catálogo, la CI falla.
4. **Pivotes del entorno.** Calle, vereda, esquina y senda peatonal tienen el origen en el centro del espesor: apoyadas en cero, la mitad queda enterrada. Además, la vereda queda 1 cm por debajo de la calle (0,08 m contra 0,09 m).
5. **Versión de Blender.** El script dice 3.6 o superior; se probó solo en 5.3.1. Fijar una versión.

## 4. Hardware objetivo

| Recurso | Equipo registrado | Recomendado por Epic para Unreal 5 |
|---|---|---|
| Procesador | Ryzen 3 3200; falta la letra final (3200G: 4 núcleos; 3200U: 2) | Cuatro núcleos a 2,5 GHz |
| RAM | 8 GB | 32 GB |
| Memoria gráfica | 3 GB | 8 GB o más |

Fuente: https://dev.epicgames.com/documentation/unreal-engine/hardware-and-software-specifications-for-unreal-engine (consulta: 23-12-2026).

- El procesador alcanza solo si es el 3200G. La RAM es la cuarta parte de lo recomendado y la memoria gráfica, menos de la mitad. El riesgo está en el editor; un juego compilado y liviano es otra prueba.
- Los datos del equipo son los del documento de hardware. No los pude medir: hay que correr el diagnóstico de PowerShell de [validacion-hardware-y-entorno.md](../validacion-hardware-y-entorno.md).
- Modelar en Blender no depende de resolver Unreal: la Chevy puede avanzar igual.

## 5. Orden recomendado

1. Decidir el eje frontal y unificar los estados.
2. Medir el equipo y abrir un proyecto vacío de Unreal. Si no resulta usable, hacer la comparación con Godot ya prevista.
3. Escribir el exportador de Blender y probarlo con una pieza de calibración: un cubo de 1 m con marcas de frente, izquierda y arriba.
4. Importar el Falcon corregido como prueba de escala, ejes y pivotes.
5. Recién entonces cerrar el primer vehículo patrón.


## 6. Revisión cruzada de coordenadas — corrección

La inspección directa de `scripts/vehicle_glb.py`, los generadores y `scripts/blender/setup_chevy_opus78_reference_scene.py` muestra que la descripción anterior mezclaba dos convenciones: los generadores ya usan `+X` adelante, `+Y` izquierda y `+Z` arriba, mientras que el estándar y el andamiaje Chevy describían `+Y` adelante. Además, la matriz GLB anterior enviaba el lado izquierdo local a `+X` glTF y el frente a `+Z`, es decir, una rotación de 180° respecto de la orientación esperada por la cámara glTF.

**Convención canónica fijada:** Blender local `+X` adelante, `+Y` izquierda, `+Z` arriba. glTF usa `+Y` arriba y sus cámaras miran hacia `-Z`; el frente del vehículo exportado queda hacia `-Z` y su lado izquierdo hacia `-X`. La conversión correcta es `(x, y, z) → (-y, z, -x)`; es una rotación propia (determinante `+1`), sin reflexión. La prueba automatizada exige que la rueda izquierda quede en `-X` glTF y el eje delantero hacia `-Z`.

El andamiaje de la Chevy se alinea con esta convención: eje trasero en `X=0`, eje delantero en `X=batalla`, y trochas sobre el eje `Y`. Esto corrige la orientación del plano de referencia, pero no crea geometría del vehículo ni valida Blender/Unreal. La validación automatizada del código queda pendiente de CI tras este commit.

## 7. Corrección de la sección 6 — 29-12-2026

La sección 6 tomó la dirección de las **cámaras** glTF (−Z) como si fuera el frente de los **modelos**. La norma dice lo contrario: el frente de un modelo mira a +Z y su derecha es −X (https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#coordinate-system-and-units). El [contrato web](../web-vehicle-glb-contract.md) también pide +Z, así que los blockouts habrían aparecido mirando hacia atrás en el prototipo.

- **Se mantiene** la convención de trabajo: +X adelante, +Y izquierda, +Z arriba.
- **Cambia** la exportación: `(x, y, z) → (y, z, x)`. Frente en +Z e izquierda en +X, sin espejo.
- **Ojo en Blender:** si el auto se modela con el frente en +X, la exportación glTF común de Blender lo deja en +X. Hay que girarlo antes de exportar; al importar el resultado correcto, el frente se ve en −Y.
- El interior del Falcon tenía el volante y los pedales a la derecha. Pasaron a la izquierda.

La prueba automática controla las tres cosas: frente, lado izquierdo y volante. Los GLB generados antes del 29-12-2026 hay que rehacerlos. Unreal sigue sin probarse.
