# Producción 3D — lote 00: kit modular de entorno

**Estado:** fuente procedural incorporada; ejecución Blender pendiente. No se afirma que existan todavía archivos `.blend` o `.glb` generados.

## Objetivo del lote

Iniciar producción con diez piezas de blockout reutilizables. Se prioriza entorno modular antes que vehículos históricos porque permite validar escala, pivotes, colisiones, exportación y rendimiento con menos dependencias de referencias protegidas.

El lote es un **blockout artístico genérico**. Sus dimensiones son parámetros provisionales de gameplay expresados en metros, no mediciones de calles o mobiliario de Buenos Aires en 1978. No se deben usar para definir el ancho real de avenidas, veredas, esquinas ni ubicación de infraestructura.

## Activos cubiertos

| ID | Activo | Geometría inicial | Estado |
|---|---|---|---|
| ENV-001 | Street_Straight_A | Prisma de calzada 20 × 8 × 0,18 m | Fuente procedural |
| ENV-002 | Sidewalk_Straight_A | Losa 20 × 2 × 0,16 m | Fuente procedural |
| ENV-003 | Corner_90_A | Intersección cruciforme 12 × 12 m | Fuente procedural |
| ENV-004 | Crosswalk_A | Siete bandas de cruce, 4 × 3,6 m | Fuente procedural |
| ENV-005 | Building_Blockout_Corner_A | Volumen de esquina 8 × 8 × 12 m | Fuente procedural |
| ENV-006 | Building_Background_A | Volumen de fondo 12 × 10 × 20 m | Fuente procedural |
| ENV-007 | Tree_Street_A | Tronco y copa low-poly genérica | Fuente procedural |
| ENV-008 | Street_Lamp_A | Columna y brazo simplificados | Fuente procedural |
| ENV-009 | Traffic_Signal_A | Poste y caja con lentes apagadas | Fuente procedural |
| ENV-010 | Bus_Stop_Shelter_A | Refugio genérico de prueba | Fuente procedural |

Los módulos de semáforo, alumbrado, vegetación y refugio no representan todavía tipologías históricas confirmadas. Se usan únicamente para comprobar composición, escala y pipeline.

## Fuente de producción

- Script: [`scripts/generate_environment_blockout_blender.py`](../../scripts/generate_environment_blockout_blender.py)
- Catálogo maestro: [`Assets/Environment/catalog.csv`](../../Assets/Environment/catalog.csv)
- Salida local prevista: `Build/3D/Environment/`
- Exportación: un GLB por activo y un archivo maestro Blender.
- Unidad: metros; sistema métrico; eje Z vertical.
- Pivote: origen local centrado en el plano de apoyo; las excepciones se deben documentar antes de producción final.
- Materiales: siete materiales neutros de blockout, sin texturas ni marcas de terceros.

## Ejecución en Windows

Desde la raíz del repositorio, con Blender 3.6 o posterior instalado:

```powershell
blender.exe --background --python scripts/generate_environment_blockout_blender.py -- --output-dir Build/3D/Environment
```

La salida esperada es:

```text
Build/3D/Environment/
├── GTBA_Environment_Blockout.blend
├── environment_blockout_manifest.csv
└── GLB/
    ├── ENV-001_SM_Street_Straight_A.glb
    ├── ENV-002_SM_Sidewalk_Straight_A.glb
    └── ... (10 GLB en total)
```

Los binarios generados son locales y no se incorporan al repositorio automáticamente. Revisar el manifiesto y abrir el `.blend` en Blender antes de aprobarlos.

## Criterios de aceptación del lote 00

1. Blender ejecuta el script sin errores y guarda el archivo maestro.
2. Se generan exactamente diez GLB y diez filas de datos en el manifiesto.
3. Cada activo conserva su ID `ENV-001` a `ENV-010` y nombres estables.
4. Todas las dimensiones están expresadas en metros y marcadas como provisionales.
5. Los orígenes, orientaciones y escalas se revisan en Blender.
6. Los GLB se importan en un proyecto de prueba Unreal Engine 5 y conservan escala y orientación.
7. Las colisiones simples se añaden y prueban en Unreal; todavía no se consideran finalizadas en este lote.
8. Se prueba una escena mínima con Falcon proxy antes de ampliar el entorno.
9. El perfil de calidad se mantiene conservador para el equipo objetivo: sin Lumen/Nanite por defecto, materiales simples y LOD/culling según mediciones.

## Fuera de alcance

- Geometría vial histórica definitiva o georreferenciada.
- Fachadas reales de Palermo o cualquier barrio.
- Semáforos, luminarias, refugios, señales o mobiliario con diseño histórico aprobado.
- Modelos de vehículos finales.
- Texturas fotográficas, logos, carteles comerciales o material con derechos sin permiso.
- Proyecto Unreal compilable y build jugable.

## Puerta hacia el lote 01

Cuando el lote 00 esté generado y revisado en Blender, el siguiente activo será un **proxy vehicular de escala** para comprobar dimensiones relativas y cámara. El Ford Falcon 1978 de producción solo pasa a modelado histórico cuando se disponga de referencias frontal, lateral, trasera y tres cuartos con variante identificada y derechos compatibles. No se sustituirá esa evidencia por un modelo genérico presentado como Falcon.



## Resultado de generación — paquete GLB de blockout

Se generó fuera del repositorio un paquete de previsualización con diez GLB low-poly y un manifiesto CSV. Los diez GLB se reabrieron con un lector glTF, se comprobó que contienen geometría y que sus bounds son finitos; el ZIP pasó la prueba de integridad. La geometría se generó con primitivas programáticas para poder entregar modelos 3D de inmediato.

**Importante:** estos GLB son un primer blockout geométrico, no un archivo maestro Blender editable. No tienen colisiones dedicadas, LODs, UVs de producción ni integración Unreal verificada. El script Blender del repositorio sigue siendo el camino para generar el archivo maestro `.blend` y repetir las exportaciones desde Blender. El paquete de previsualización no está versionado en GitHub; se entrega como archivo descargable en la conversación.
