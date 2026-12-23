# Producción 3D — lote 01: proxies vehiculares de escala

**Estado:** dos modelos GLB genéricos generados y validados estructuralmente. No son modelos históricos ni activos finales.

## Objetivo

Probar proporciones relativas, encuadre de cámara, espacio de circulación y composición del primer entorno sin confundir un vehículo provisional con una variante porteña de 1978.

## Activos entregados

| ID | Archivo | Envolvente nominal provisional | Uso |
|---|---|---:|---|
| VEH-PROXY-001 | Generic Sedan | 4,70 × 1,82 × 1,48 m | Probar cámara, rueda, giro y estacionamiento |
| VEH-PROXY-002 | Generic City Bus | 10,50 × 2,48 × 3,10 m | Probar gálibo, carril, radio de giro aproximado y escala urbana |

Los bounds medidos de los GLB pueden diferir levemente de las envolventes nominales por ruedas, accesorios y geometría. El manifiesto acompaña los valores medidos del archivo exportado.

**Restricción histórica:** VEH-PROXY-001 no es un Ford Falcon. VEH-PROXY-002 no es un Mercedes-Benz LO 1114 ni representa una carrocería concreta. Las dimensiones son placeholders artísticos; no usar para definir medidas históricas de calles, vehículos de fábrica o circulación real.

## Archivos y reproducción

- Generador: [`scripts/generate_vehicle_proxies.py`](../../scripts/generate_vehicle_proxies.py)
- Dependencia gratuita: Python 3.10+ y `trimesh`.
- Comando: `python scripts/generate_vehicle_proxies.py`
- Salida local: `Build/3D/Vehicles/`
- Formato: GLB, dos escenas con mallas separadas por componente.
- Materiales: colores planos de blockout; sin texturas, marcas ni logos.
- Paquete de entrega: lote 01, dos GLB, script, README y manifiesto.

## Validaciones realizadas

1. Se generaron dos archivos GLB.
2. Se reabrieron con el lector glTF de trimesh.
3. Ambos contienen 11 geometrías/componentes.
4. Ambos tienen bounds finitos y positivos.
5. El ZIP de entrega pasó la prueba de integridad.

No se validaron todavía colisiones físicas, UVs, LODs, pivotes definitivos, rig de ruedas, suspensión, conducción ni importación Unreal.

## Próximo paso: Falcon histórico

El primer vehículo real a modelar será CAR-001 Ford Falcon sedán. Antes de sustituir el proxy se deben reunir referencias frontal, lateral, trasera y tres cuartos de una variante identificada, además de cotas fiables y licencia compatible. No se inferirá la variante exacta solo por el nombre Falcon.

## Criterios para aprobar en Unreal

- Importación a escala métrica sin corrección manual arbitraria.
- Ejes locales y orientación documentados.
- Colisiones simples separadas de la malla visual.
- Ruedas con pivotes independientes y rotación de prueba.
- Prueba de cámara y visibilidad en el entorno modular.
- Perfil de polígonos/materiales adecuado al hardware objetivo.
- Registro de resultados reproducibles; no declarar conducción funcional hasta implementar y probar física.



## Extensión del lote 01 — concepto Ford Falcon Standard 1978

Se agregó el modelo conceptual `CAR-001_Ford_Falcon_1978_Standard_Concept.glb`, generado con geometría original a partir de las dimensiones publicadas del folleto de Ford Motor Argentina y los rasgos descriptivos de la variante Standard 1978.

- Generador reproducible: `scripts/generate_falcon_1978_standard.py`.
- 62 componentes geométricos low-poly.
- Largo visual: 4,73 m; ancho de carrocería nominal: 1,79 m; altura nominal: 1,40 m.
- Distancia entre ejes: 2,78 m; trochas: 1,41/1,38 m.
- El ancho total de bounds incluye espejos; no debe confundirse con el ancho de carrocería publicado.
- Rasgos incorporados: parrilla vertical, faros circulares Standard, manijas embutidas, espejo cuadrado, ventilas verticales de parante trasero, luces traseras y paragolpes simplificados.

El modelo es una reconstrucción artística de baja poligonización, no una réplica exacta. El concepto no incluye logotipos ni texturas de referencia. Se registraron las fuentes y condiciones de uso en `Data/Templates/historical-evidence-register.csv` y en [la ficha específica del Falcon](falcon-1978-standard-modelo-conceptual.md).

**Pendiente:** revisar la silueta en Blender, mejorar superficies y piezas, separar elementos móviles, añadir UV/LOD/colisiones, e importar a Unreal. La variante Standard no se debe mezclar con faros rectangulares de Deluxe/Futura/Sprint. El taxi y el patrullero se derivarán como variantes separadas solo con evidencia de su equipamiento.
