# Contrato de activos GLB históricos — GTBA Web

**Estado:** contrato técnico y manifiesto inicial. No existe todavía un GLB histórico aprobado ni integrado.

## Objetivo

Permitir que el prototipo Babylon.js reemplace su vehículo geométrico temporal por un activo 3D real, sin confundir placeholders con modelos históricos ni introducir rutas a archivos inexistentes.

## Manifiesto

La fuente de configuración es `Web/src/vehicle-asset-manifest.json`.

Cada entrada registra:

- `vehicleId`: ID estable del catálogo maestro.
- `displayName`: variante histórica exacta.
- `status`: `placeholder` o `ready`.
- `modelPath`: ruta local al GLB o `null` mientras no exista.
- `unitScale` y `rotationY`: ajustes explícitos y revisables.
- `notes`: estado o limitaciones.

Un activo solo puede marcarse `ready` cuando el archivo exista en `Web/public/assets/vehicles/`, haya sido inspeccionado y supere las verificaciones de escala, ejes, origen, jerarquía y materiales. No declarar un archivo como disponible por el solo hecho de crear su registro.

## Contrato geométrico

- Formato de intercambio web: glTF 2.0 binario (.glb), autocontenido.
- Eje vertical glTF: +Y.
- Escala base: metros, sin escalas correctivas arbitrarias.
- Origen del vehículo: centro del eje trasero en el plano del suelo.
- Orientación longitudinal: frente del vehículo hacia +Z.
- Ruedas y piezas móviles deben conservar pivotes y nombres semánticos.
- Materiales PBR; texturas empaquetadas en el GLB cuando corresponda.
- No incluir enlaces a texturas remotas ni dependencias externas.
- Mantener el maestro editable Blender separado de los derivados optimizados para navegador.

## Procedencia histórica y derechos

Las referencias visuales e históricas de GTBA deben provenir exclusivamente de páginas, publicaciones y archivos argentinos. El modelo debe ser geometría original del proyecto. No incorporar fotografías, planos, escaneos, emblemas o texturas protegidos dentro del GLB sin autorización compatible con el uso previsto. Registrar fuente, fecha, variante, licencia y decisiones inferidas en el expediente del vehículo.

## Primer activo previsto

La primera entrada es **CAR-006 — Chevrolet Chevy Coupé Serie 2 Opus 78**, por ser el patrón inicial acordado en el pipeline de vehículos. Permanece en estado `placeholder`; el expediente histórico preliminar está en [CAR-006](vehicles/CAR-006-chevrolet-chevy-serie-2-opus-78.md). La documentación todavía no certifica todas las particularidades exteriores y dimensionales de 1978, por lo que no habilita aún el blockout definitivo ni el estado `ready`.

## Validación automática

Desde `Web/`:

```sh
npm test
npm run validate:vehicles
npm run build
```

El validador comprueba esquema, IDs únicos, estado, escala, ruta local y existencia física de todo GLB declarado como listo. No certifica fidelidad histórica, calidad visual ni rendimiento; esos puntos requieren revisión humana y pruebas en navegador.

## Siguiente puerta de aceptación

1. Completar expediente histórico y de derechos de CAR-006.
2. Confirmar cotas y orientación del blockout.
3. Construir y revisar el maestro Blender.
4. Exportar un GLB autocontenido.
5. Registrar el archivo y pasar validación automática.
6. Inspeccionar el GLB en navegador y comparar silueta, escala, pivotes y materiales con referencias argentinas.
7. Solo entonces cambiar `status` a `ready` e integrar el cargador runtime.
