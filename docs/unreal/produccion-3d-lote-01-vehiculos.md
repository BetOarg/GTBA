# Producción 3D — lote 01: proxies y conceptos vehiculares existentes

**Estado:** existen dos proxies genéricos GLB y un concepto low-poly de Ford Falcon Standard 1978. Ninguno constituye un vehículo histórico final ni reemplaza la primera tanda acordada.

## 1. Activos existentes

| ID | Archivo/activo | Envolvente nominal provisional | Uso |
|---|---|---:|---|
| VEH-PROXY-001 | Generic Sedan | 4,70 × 1,82 × 1,48 m | Probar cámara, rueda, giro y estacionamiento |
| VEH-PROXY-002 | Generic City Bus | 10,50 × 2,48 × 3,10 m | Probar gálibo, carril, radio de giro aproximado y escala urbana |
| CAR-001 | Ford Falcon Standard 1978 — concepto low-poly | dimensiones de referencia documentadas en su ficha | Antecedente para evaluar el pipeline y la convención de piezas |

Los bounds de los GLB pueden diferir levemente de las envolventes nominales por ruedas, accesorios y geometría. El manifiesto acompaña los valores medidos del archivo exportado.

**Restricción histórica:** VEH-PROXY-001 no es un Ford Falcon. VEH-PROXY-002 no es un Mercedes-Benz LO 1114 ni representa una carrocería concreta. El concepto CAR-001 no es el Ford Falcon Sprint 1973 y no debe reutilizarse como si lo fuera. Las dimensiones de los proxies son placeholders artísticos.

## 2. Archivos y reproducción de proxies

- Generador: [scripts/generate_vehicle_proxies.py](../../scripts/generate_vehicle_proxies.py)
- Dependencia gratuita: Python 3.10+ y `trimesh`.
- Comando: `python scripts/generate_vehicle_proxies.py`
- Salida local: `Build/3D/Vehicles/`
- Formato: GLB, dos escenas con mallas separadas por componente.
- Materiales: colores planos de blockout; sin texturas, marcas ni logos.
- La generación local debe repetirse y verificarse en el entorno de trabajo; no se presupone que los binarios estén versionados.

## 3. Validaciones históricas y técnicas

Los proxies fueron documentados como dos GLB con 11 geometrías/componentes cada uno, bounds finitos y positivos y ZIP de entrega íntegro. Esas validaciones estructurales no prueban colisiones, UVs, LODs, pivotes definitivos, rig de ruedas, suspensión, conducción ni importación Unreal.

El concepto CAR-001 se documentó con 62 componentes geométricos low-poly y rasgos de Falcon Standard 1978. Es una reconstrucción artística, no una réplica exacta. Su ficha específica mantiene las fuentes y las limitaciones.

## 4. Primera tanda de producción histórica

Orden acordado, sin cambios:

1. **CAR-006 — Chevrolet Chevy Coupé Serie 2 Opus 78.**
2. **CAR-010 — Dodge GTX Coupé V8 318, 1978.**
3. **CAR-007 — IKA-Renault Torino TSX Coupé, 1978.**
4. **CAR-003 — Ford Falcon Sprint, modelo 1973.**

La Chevy es el primer vehículo patrón. Antes de construir geometría final se deben cerrar las referencias de una unidad Opus 78 concreta, cotejar las cotas preliminares de su dossier y registrar qué elementos son estándar u opcionales. El dossier actual sirve de base de investigación, pero todavía deja pendientes dimensiones primarias, frecuencia local y derechos de referencias visuales.

El maestro detallado de cada automóvil se conservará en Blender. De él se derivarán exportaciones optimizadas para Unreal. La calidad del maestro no se limita por los presupuestos de rendimiento del juego.

## 5. Criterios para cerrar el primer vehículo

- Variante exacta y unidad patrón aprobadas.
- Referencias suficientes de exterior, interior y vano motor, con procedencia y derechos revisados.
- Dimensiones principales verificadas o marcadas expresamente como estimaciones.
- Blockout aprobado en vistas ortogonales y tres cuartos.
- Exterior e interior detallados; vano motor y componentes visibles.
- Piezas móviles, pivotes y materiales separados de forma coherente.
- Colisiones simples y LOD derivados.
- Archivo Blender editable y exportación reabierta correctamente.
- Importación Unreal validada en una versión de motor identificada.
- QA histórico y medición de rendimiento registrados.

## 6. Restricciones

No se declara un vehículo final por la existencia de un dossier, un proxy o una geometría conceptual. No se incorpora material de terceros sin licencia compatible. No se crea un proyecto Unreal compilable ni se afirma integración/build hasta que exista una ejecución verificable.
