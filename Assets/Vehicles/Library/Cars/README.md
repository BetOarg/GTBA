# Automóviles — Biblioteca GTBA

**Registros actuales:** 40. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| CAR-001 | Ford Falcon | sedan | P0 | `blockout` | `APPROXIMATED` |
| CAR-002 | Ford Falcon | Rural | P2 | `backlog` | `needs_variant_validation` |
| CAR-003 | Ford Falcon | Sprint 1973–1977 (pre-restyling 1978) | P2 | `research` | `launch_1973_confirmed` |
| CAR-004 | Chevrolet 400 | sedan | P2 | `backlog` | `needs_1978_evidence` |
| CAR-005 | Chevrolet Chevy | sedan | P1 | `backlog` | `needs_variant_validation` |
| CAR-006 | Chevrolet Chevy | Coupé Serie 2 Opus 78 | P1 | `research` | `1978_variant_documented_local_frequency_pending` |
| CAR-007 | IKA-Renault Torino | TSX coupé 1978 | P1 | `research` | `1978_variant_documented_local_frequency_pending` |
| CAR-008 | Dodge Polara | sedan | P2 | `backlog` | `needs_variant_validation` |
| CAR-009 | Dodge Coronado | sedan | P2 | `backlog` | `needs_variant_validation` |
| CAR-010 | Dodge GTX | Coupé V8 318 1978 | P1 | `research` | `1978_variant_documented_local_frequency_pending` |
| CAR-011 | Dodge RT | Coupe | P2 | `backlog` | `needs_variant_validation` |
| CAR-012 | Dodge 1500 | sedan_1978_redesign | P1 | `backlog` | `needs_1978_variant_confirmation` |
| CAR-013 | Dodge 1500 | Rural | P1 | `backlog` | `1978_period_test_confirmed_local_frequency_pending` |
| CAR-014 | Fiat 600 | E_R_S_by_year | P2 | `backlog` | `needs_variant_validation` |
| CAR-015 | Fiat 128 | first_series | P1 | `backlog` | `needs_variant_validation` |
| CAR-016 | Fiat 128 | Europa | P1 | `backlog` | `needs_1978_variant_confirmation` |
| CAR-017 | Fiat 128 IAVA | TV_or_Europa_by_year | P2 | `backlog` | `needs_exact_year` |
| CAR-018 | Fiat 1500 | sedan | P2 | `backlog` | `needs_1978_evidence` |
| CAR-019 | Fiat 1600 | sedan | P2 | `backlog` | `needs_1978_evidence` |
| CAR-020 | Fiat 125 | sedan | P2 | `backlog` | `needs_variant_validation` |
| CAR-021 | Fiat 1100 | sedan | P3 | `backlog` | `needs_1978_evidence` |
| CAR-022 | Renault 12 | sedan | P1 | `backlog` | `needs_variant_validation` |
| CAR-023 | Renault 4 | 4L_or_4S | P2 | `backlog` | `needs_variant_validation` |
| CAR-024 | Renault 6 | sedan | P3 | `backlog` | `needs_1978_evidence` |
| CAR-025 | Peugeot 404 | sedan | P1 | `backlog` | `needs_variant_validation` |
| CAR-026 | Peugeot 504 | sedan | P1 | `backlog` | `needs_variant_validation` |
| CAR-027 | Peugeot 403 | sedan | P3 | `backlog` | `needs_1978_evidence` |
| CAR-028 | Citroen 2CV | sedan | P2 | `backlog` | `needs_variant_validation` |
| CAR-029 | Citroen 3CV | sedan | P2 | `backlog` | `needs_variant_validation` |
| CAR-030 | Citroen Ami 8 | sedan | P3 | `backlog` | `needs_1978_evidence` |
| CAR-031 | Citroen Mehari | utility | P3 | `backlog` | `needs_1978_evidence` |
| CAR-032 | Opel K-180 | sedan | P2 | `backlog` | `needs_variant_validation` |
| CAR-033 | Valiant II_III_IV | sedan | P3 | `backlog` | `needs_1978_evidence` |
| CAR-034 | Ford Taunus | L_GXL_GT | P2 | `backlog` | `needs_variant_validation` |
| CAR-035 | Ford Fairlane | sedan | P3 | `backlog` | `needs_1978_evidence` |
| CAR-036 | Fiat 133 | sedan | P2 | `backlog` | `needs_variant_validation` |
| CAR-037 | SIAM Di Tella 1500 | sedan | P3 | `backlog` | `needs_1978_evidence` |
| CAR-038 | SIAM Argenta | sedan | P3 | `backlog` | `needs_1978_evidence` |
| CAR-039 | Peugeot 504 | TN_1978 | P1 | `backlog` | `1978_period_test_confirmed_local_frequency_pending` |
| CAR-040 | IKA Torino | 380 W Coupé 1966–1970 | P1 | `research` | `model_documented_1978_survival_pending` |

## Otras fichas en investigación

- [CAR-003 — Ford Falcon Sprint 1973](CAR-003_Ford-Falcon-Sprint-1973-1977/README.md)

La variante confirmada para este registro es Sprint 1973, primera etapa previa al restyling de 1978. No usar parrilla, faros ni detalles de Sprint 1978–1981.

## Modelos prioritarios y fichas individuales

- [CAR-006 — Chevrolet Chevy Coupé Serie 2 Opus 78](CAR-006_Chevrolet-Chevy-Serie-2-Opus-78/README.md)
- [CAR-010 — Dodge GTX Coupé V8 318 1978](CAR-010_Dodge-GTX-V8-318-1978/README.md)
- [CAR-040 — IKA Torino 380 W Coupé](CAR-040_IKA-Torino-380W/README.md)

CAR-007 queda reservado específicamente para Torino TSX 1978. CAR-040 es un modelo de producción anterior y solo podrá aparecer en 1978 como ejemplar superviviente, sujeto a evidencia local.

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
