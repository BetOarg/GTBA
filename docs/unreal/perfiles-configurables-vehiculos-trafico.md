# Contratos de datos — vehículos y perfiles de tráfico

**Estado:** especificación versionada, todavía no conectada a Unreal. Los archivos JSON de datos reales se crearán cuando se cierre la identificación histórica de cada activo. Los esquemas no afirman que exista un runtime implementado.

## 1. Principios

1. Separar identidad histórica, apariencia, parámetros de gameplay y nivel de simulación.
2. Un dato histórico requiere una referencia identificable; un valor artístico se etiqueta como tal.
3. No completar dimensiones, potencia, masa, velocidad máxima ni relaciones mecánicas por intuición.
4. Un campo desconocido se omite o se declara `null`; no se reemplaza por un valor plausible inventado.
5. Los perfiles deben poder cambiarse sin recompilar el código.
6. El catálogo `Assets/Vehicles/catalog.csv` sigue siendo el inventario maestro. El perfil runtime referencia su `asset_id`, no crea otro identificador.

## 2. Perfil de vehículo

Esquema: [vehicle-profile.schema.json](../../Data/Schemas/vehicle-profile.schema.json).

Cada perfil deberá contener `schema_version`, `asset_id`, `identity`, `dimensions_m`, `simulation`, `handling` y `evidence`.

**Histórico:** fabricante, modelo, variante, año, dimensiones y configuración mecánica documentada.

**Gameplay:** respuesta de aceleración, sensibilidad de dirección, asistencia de estabilidad, frenado arcade y límites de simulación. Estos valores se calibran jugando y se etiquetan como `artistic_tuning`; no se presentan como prestaciones históricas.

Niveles de simulación:
- `player`: vehículo del jugador; física completa y cámara.
- `nearby_traffic`: NPC cercano; física/colisión según presupuesto.
- `distant_traffic`: movimiento simplificado por carril, sin física completa.
- `static`: vehículo estacionado o decorativo.

El Falcon comienza como `player`. El resto de la flota comienza en el nivel más barato que cumpla su función.

## 3. Perfil de circulación

Esquema: [traffic-profile.schema.json](../../Data/Schemas/traffic-profile.schema.json).

Un perfil se define por sector y franja horaria. Su composición es una lista de `asset_id` del catálogo con pesos relativos. Los pesos son probabilidades de selección dentro del perfil, no porcentajes censales ni una afirmación de la flota histórica.

Cada conjunto declara `weight_basis`:
- `artistic_tuning`: mezcla provisional para poblar el prototipo.
- `historical_data`: solo si existe una fuente cuantitativa aplicable al área y período.

Para `historical_data`, cada entrada necesita referencias y metodología. Una fotografía aislada no permite estimar frecuencias.

## 4. Flujo de validación

1. Validar el catálogo CSV.
2. Validar cada JSON contra el esquema correspondiente.
3. Comprobar que cada `asset_id` existe en el catálogo.
4. Comprobar que los pesos de cada perfil suman 1 con tolerancia definida por el validador.
5. Si `weight_basis` es `historical_data`, exigir referencias y revisión documental.
6. Comprobar que los campos históricos no estén sustituidos por valores de gameplay.
7. Importar en Unreal como Data Assets o tablas de datos, según la versión confirmada del motor.

La suma de pesos y la relación con el CSV son reglas semánticas: JSON Schema por sí solo no las garantiza. Deben cubrirse con pruebas automatizadas en el validador del repositorio.

## 5. Política de calibración del Falcon

La calibración inicial se hará en iteraciones, registrando aceleración, frenado, respuesta de dirección, estabilidad, contactos leves, cámara, audio y rendimiento. No fijar números de Chaos Vehicles hasta contar con modelo, ruedas, masa/centro de masa y primera prueba en Unreal.

Cada preset debe guardar versión, fecha, build y notas de prueba. Los parámetros artísticos no deben copiarse a la ficha histórica.

## 6. Criterio de aceptación

Los contratos se consideran listos cuando los esquemas están versionados, los ejemplos reales pasan validación, los IDs se resuelven contra el catálogo y ningún valor artístico se confunde con un dato histórico. La integración Unreal y la calibración siguen pendientes de implementación y prueba local.
