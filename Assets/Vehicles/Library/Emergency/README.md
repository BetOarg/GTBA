# Emergencias — Biblioteca GTBA

**Registros actuales:** 6. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| EMG-001 | Ford Falcon | police_patrol_variant | P1 | `backlog` | `needs_force_and_livery_evidence` |
| EMG-002 | Rambler Classic Cross Country | ambulance_conversion_vintage | P2 | `backlog` | `needs_specific_unit_and_livery_evidence` |
| EMG-003 | MAN-Metz | fire_engine_pumper | P2 | `backlog` | `needs_exact_model_body_and_fire_department_evidence` |
| EMG-004 | other_fire_support | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |
| EMG-005 | other_ambulance | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |
| EMG-006 | other_police_vehicle | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |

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
