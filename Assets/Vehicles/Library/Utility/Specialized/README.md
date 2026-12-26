# Utilitarios — Biblioteca GTBA

**Registros actuales:** 24. Fuente de verdad: [catálogo maestro](../../../catalog.csv).

## Criterio vigente de inclusión

No se exige prueba individual de circulación en CABA/AMBA para incluir un modelo de época correspondiente al mercado argentino. La prioridad es la industria nacional; los importados se conservan como referencias secundarias. Las notas de presencia local pendiente no bloquean la inclusión del modelo, pero tampoco autorizan a afirmar que una unidad, variante, operador o decoración concreta está documentada. Para el modelado, seguir exigiendo referencias suficientes de identidad y geometría.

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| UTL-005 | IME Rastrojero Diesel | pickup | P2 | `backlog` | `needs_variant_validation` |
| UTL-006 | IME Rastrojero Diesel | van | P2 | `backlog` | `needs_variant_validation` |
| UTL-007 | IKA Estanciera | Rural pasajeros / Utilitario panel van | P2 | `research` | `needs_1978_survival_and_body_evidence` |
| UTL-009 | Citroën 3CV AK 400 | furgón 1978–1979, chasis/cabina argentinos y caja ensamblada en Uruguay | P2 | `research` | `argentina_chassis_cab_uruguay_body_1978` |
| UTL-011 | IES Carga | post_1983_model | PX | `excluded` | `confirmed_later_than_period` |
| UTL-015 | IKA Estanciera | Utilitario panel van | P3 | `backlog` | `needs_1978_survival_and_body_evidence` |
| UTL-016 | IAME Justicialista Chatita | pick-up 1953–1955 | P3 | `research` | `official_iame_family_documented` |
| UTL-017 | IAME Justicialista Multicarga | furgón/panel 1953–1955 | P3 | `research` | `official_iame_family_documented` |
| UTL-018 | DINFIA Rastrojero Rural R-63 | rural 1963 | P3 | `research` | `period_reference_secondary` |
| UTL-019 | IME Rastrojero Gauchita | rural, años 70 | P3 | `research` | `secondary_model_reference` |
| UTL-020 | IME Rastrojero X-78 | chasis con cabina 1974–1979 | P2 | `research` | `production_years_documented` |
| UTL-021 | Autoar Micropanoramico | minibús 1958–1962 | P3 | `research` | `secondary_history_only` |
| UTL-022 | Autoar Pickup and Rural | pick-up y rural, años 50 | P3 | `research` | `secondary_history_only` |
| UTL-023 | Auto Union F-1000 | furgón, pick-up y minibús | P2 | `research` | `IASFSA_market_exit_1969_documented_1979_end_date_contradicted` |
| UTL-028 | Bambi Pick-up | pick-up 1960–1963 | P3 | `research` | `20_units_secondary_1963` |
| UTL-029 | Citroen AZU and AK | furgones 2CV/3CV 1960–1979 | P2 | `research` | `adefa_model_table` |
| UTL-030 | Zanella Motocarga | triciclo de carga, años 70 | P3 | `research` | `argentina_product_line_documented_local_circulation_pending` |

| UTL-031 | Mercedes-Benz 220 D Pick-up | El Detalle 2/4 puertas, 1971 | P2 | `research` | `manufacturer_history_1971` |

| UTL-033 | Isard T-700 Kombi | rural_1961_1964 | P3 | `research` | `local_rural_variant_1961_secondary` |

| UTL-034 | DKW Moto-Furgón | 125cc_cargo_three_wheeler_or_motofurgon | P2 | `research` | `argentina_license_product_line_documented_body_variants_pending` |
| UTL-035 | DKW Moto-Furgón | 150cc_cargo_motofurgon_1962 | P2 | `research` | `1962_period_advertisement_350kg_payload_documented` |
| UTL-036 | Zanella Z-Carga | 175cc_motocarga_early_1970s | P2 | `research` | `1971_zero_km_price_listing_documented_exact_body_pending` |
| UTL-037 | Franbretta Motocarga | triciclo nacional con capacidad declarada de 500 kg; pick-up, furgón y carrocerías especiales | P2 | `research` | `period_model_family_documented` |
| UTL-039 | Renault 4F / 4F6 | furgón nacional, 1970–1985; 4F6 desde 1975 | P1 | `research` | `renault_official_history_local_furgon_production_documented` |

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
