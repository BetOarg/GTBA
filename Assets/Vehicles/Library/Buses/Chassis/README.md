# Chasis de colectivos — Biblioteca GTBA

**Registros actuales:** 13. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| BUS-001 | Mercedes-Benz LO 1114 | local_chassis_variants | P0 | `blockout` | `ARTISTICO` |
| BUS-009 | Mercedes-Benz LO 1112 | period_body_variants | P2 | `backlog` | `needs_1978_survival_evidence` |
| BUS-010 | Mercedes-Benz LO 911 | period_body_variants | P3 | `backlog` | `needs_1978_survival_evidence` |
| BUS-011 | Chevrolet C-60 Bedford | local_body_variants | P2 | `backlog` | `needs_exact_chassis_and_body` |
| BUS-012 | Ford B-600_or_F-600 | local_body_variants | P3 | `backlog` | `needs_exact_model_confirmation` |

| BUS-013 | Mercedes-Benz LO-311 / LO-312 | chasis colectivo 1959–1965 | P3 | `research` | `manufacturer_history_documented` |
| BUS-014 | Mercedes-Benz O-120 | ómnibus integral años 60 | P3 | `research` | `manufacturer_history_documented` |
| BUS-015 | Mercedes-Benz O-140 | ómnibus integral 1968–1979 | P2 | `research` | `manufacturer_history_documented` |
| BUS-016 | Leyland Olympic | MCW integral; líneas 30 y 31, 1962 | P2 | `research` | `CABA_service_documented_1962` |
| BUS-017 | Leyland Royal Tiger Worldmaster | Marshall / MCW; líneas 30 y 31 | P2 | `research` | `CABA_service_documented_1962` |
| BUS-018 | MAN | trolebús porteño, 1953–1966 | P2 | `research` | `CABA_trolleybus_service_documented` |
| BUS-019 | Henschel | trolebús Drauz, línea 303, 1964 | P3 | `research` | `CABA_line_303_unit_documented_1964` |
| BUS-020 | Mercedes-Benz O-6600 | ómnibus de época; servicio por verificar | P3 | `research` | `period_unit_documented_needs_route_history` |

| BUS-033 | Ford B-7000 | chasis colectivo 1979 | P2 | `research` | `period_transport_history_1979_example` |
| BUS-034 | Mercedes-Benz OC 1214 | chasis frontal 1979–1980 | P2 | `research` | `period_transport_history_1979_launch` |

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
