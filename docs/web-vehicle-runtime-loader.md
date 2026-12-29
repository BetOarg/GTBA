# Cargador runtime de vehículos GLB — GTBA Web

## Objetivo

Conectar el manifiesto de vehículos con Babylon.js sin convertir un placeholder en un activo histórico por accidente. El cargador permite incorporar un GLB local aprobado cuando exista; mientras tanto, la escena mantiene su geometría temporal.

## Flujo

1. La aplicación importa `src/vehicle-asset-manifest.json` durante el build.
2. Busca el ID del vehículo que debe aparecer (`CAR-006`).
3. Si `status` es `placeholder`, no solicita ningún archivo y mantiene visibles las mallas temporales.
4. Si `status` es `ready`, valida la ruta local bajo `/assets/vehicles/` y solicita el GLB con el loader glTF de Babylon.js.
5. Solo después de completar la importación, crea un nodo raíz, aplica `unitScale` y `rotationY`, adjunta los nodos importados al vehículo y desactiva las mallas temporales.
6. Si la importación falla, informa el problema en el estado del HUD y conserva el placeholder.

## Contrato

- El modelo debe estar dentro de `Web/public/assets/vehicles/`.
- La ruta del manifiesto debe comenzar con `/assets/vehicles/` y terminar en `.glb`.
- Se rechazan rutas externas, traversal (`..`) y separadores invertidos.
- El origen esperado sigue siendo el centro del eje trasero sobre el plano del suelo.
- El manifiesto declara `gltf-y-up`; la conversión de ejes y el origen deben estar resueltos en el GLB, no corregidos con ajustes improvisados en runtime.
- `unitScale` y `rotationY` son transformaciones explícitas del manifiesto.
- No se modifica el estado de placeholder hasta que la importación termina correctamente.

## Pruebas automatizadas

`Web/test/vehicle-runtime.test.js` verifica:

- búsqueda de ID en el manifiesto;
- división segura de la ruta GLB;
- rechazo de rutas externas o inválidas;
- ausencia de importación para placeholders;
- adjunción y transformaciones para un asset listo;
- conservación del placeholder si falla la importación.

La compilación CI valida además el manifiesto existente y construye el bundle de producción.

## Estado actual

- Cargador runtime: implementado en la rama de trabajo.
- Dependencia glTF de Babylon.js: agregada.
- CAR-006: continúa `placeholder`, `modelPath: null`.
- Archivo GLB: no existe ni se declara.
- Integración física en navegador/dispositivos: pendiente de pruebas.
- No se declara que el modelo histórico esté terminado ni que la aplicación esté publicada.

## Próximo paso de producción

Completar el expediente dimensional y visual argentino de CAR-006, producir el maestro editable en Blender, exportar un GLB original y revisarlo antes de cambiar su estado a `ready`.
