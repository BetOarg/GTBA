# Emergencias — Biblioteca GTBA

**Registros actuales:** 6. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| EMG-001 | Ford Falcon | police_patrol_variant | P1 | `backlog` | `needs_force_and_livery_evidence` |
| EMG-002 | Rambler Classic Cross Country 660 (base 1967) | ambulancia convertida, configuración pendiente | P2 | `research` | `needs_specific_unit_and_livery_evidence` |
| EMG-003 | MAN-Metz | fire_engine_pumper | P2 | `backlog` | `needs_exact_model_body_and_fire_department_evidence` |
| EMG-004 | other_fire_support | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |
| EMG-005 | other_ambulance | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |
| EMG-006 | other_police_vehicle | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |

## Ficha individual — EMG-002

- [Rambler Cross Country ambulancia — dossier de investigación](EMG-002_Rambler-Cross-Country-Ambulance/README.md)

La fuente histórica consultada documenta el uso de Cross Country como ambulancia y carroza fúnebre, pero no identifica por sí sola una unidad de Buenos Aires en 1978, organismo, taller de conversión ni librea. No crear insignias ni equipamiento médico específico sin referencia.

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
