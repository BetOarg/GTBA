# Chasis de colectivos — Biblioteca GTBA

**Registros actuales:** 5. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| BUS-001 | Mercedes-Benz LO 1114 | local_chassis_variants | P0 | `blockout` | `ARTISTICO` |
| BUS-009 | Mercedes-Benz LO 1112 | period_body_variants | P2 | `backlog` | `needs_1978_survival_evidence` |
| BUS-010 | Mercedes-Benz LO 911 | period_body_variants | P3 | `backlog` | `needs_1978_survival_evidence` |
| BUS-011 | Chevrolet C-60 Bedford | local_body_variants | P2 | `backlog` | `needs_exact_chassis_and_body` |
| BUS-012 | Ford B-600_or_F-600 | local_body_variants | P3 | `backlog` | `needs_exact_model_confirmation` |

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
