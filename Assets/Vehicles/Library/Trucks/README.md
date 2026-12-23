# Camiones — Biblioteca GTBA

**Registros actuales:** 18. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| TRK-001 | Mercedes-Benz L 1114 | box_flatbed_or_tipper | P1 | `backlog` | `needs_variant_validation` |
| TRK-002 | Mercedes-Benz L 911 | rigid_truck | P2 | `backlog` | `needs_1978_evidence` |
| TRK-003 | Mercedes-Benz L 608 D | light_delivery | P2 | `backlog` | `needs_local_variant_confirmation` |
| TRK-004 | Mercedes-Benz L 1514_L1517_L1521 | rigid_or_tractor | P3 | `backlog` | `needs_model_year_validation` |
| TRK-005 | Ford F-600 | box_tipper_or_recovery | P2 | `backlog` | `needs_variant_validation` |
| TRK-006 | Ford F-700_F-7000 | cargo_body | P3 | `backlog` | `needs_model_year_validation` |
| TRK-007 | Chevrolet C-60_C-70 | cargo_body | P2 | `backlog` | `needs_variant_validation` |
| TRK-008 | Dodge DP-600_DP-800 | cargo_body | P3 | `backlog` | `needs_model_year_validation` |
| TRK-009 | Bedford J6 | rigid_truck | P3 | `backlog` | `needs_1978_evidence` |
| TRK-010 | Fiat 619 | N1_T1_rigid_or_tractor | P2 | `backlog` | `needs_exact_variant_validation` |
| TRK-011 | Fiat 697 | heavy_rigid_or_tractor | P3 | `backlog` | `needs_model_year_validation` |
| TRK-012 | Scania L 110 | tractor_or_rigid | P3 | `backlog` | `needs_model_year_validation` |
| TRK-013 | Scania L 111 | tractor_or_rigid | P2 | `backlog` | `needs_variant_validation` |
| TRK-014 | Deutz A-110_A-130 | truck_variant | P3 | `backlog` | `needs_model_year_validation` |
| TRK-015 | Mack | imported_older_models | P3 | `backlog` | `needs_specific_unit_evidence` |
| TRK-016 | Leyland | imported_older_models | P3 | `backlog` | `needs_specific_unit_evidence` |
| TRK-017 | International | imported_older_models | P3 | `backlog` | `needs_specific_unit_evidence` |
| TRK-018 | IKA Carguero | one_ton_truck_1960s | P3 | `backlog` | `needs_1978_unit_evidence` |

## Carpeta individual

Al iniciar el modelado, crear `<ID>_<modelo>_<año>/` y su ficha `README.md`. Mantener dentro `Source/`, `Exports/GLB/`, `Exports/Unreal/` y `References/` cuando existan archivos reales.

## Ficha mínima obligatoria

- Año y variante exactos.
- Cotas verificadas, batalla, trochas y configuración mecánica.
- Vistas frontal, trasera, lateral, tres cuartos e interior.
- Fuentes fechadas y licencia/procedencia.
- Exterior, interior, ruedas, luces, materiales y partes móviles.
- Archivo Blender, exportaciones, escala, pivote, colisiones y LOD.
- Estado de importación Unreal, QA histórico y rendimiento.

No asumir detalles ausentes: dejarlos como pendientes. No marcar como modelado ni validado sin comprobación.
