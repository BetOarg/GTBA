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


## Evidencia y cronología — LO 1114 en 1977–1979

El LO 1114 tiene una base técnica nacional documentada y aparece asociado a carrocerías argentinas en registros de flotas metropolitanas del período. Para el escenario de 1978, las mejores pistas actuales son:

- Línea 67, Transportes del Tejar: LO 1114/483 con La Favorita (carrocería 1973) en una foto datada aproximadamente 1978–1979; también existe un registro de LO 1114/483 con ALA 1978–1979 para la misma empresa y línea, aunque la fotografía no está fechada.
- Línea 152, Cooperativa T.T.A. Centenario: LO 1114/483 con El Detalle (carrocería 1977), registro fechado tentativamente en octubre de 1977 y con localidad incierta.
- Línea 87: LO 1114/483 con Alcorta AL 615, modelo de carrocería 1978, en una fotografía registrada en San Pedro; no es prueba directa de circulación en CABA.

La dirección asistida desde 1978 y las tres batallas indicadas por una fuente secundaria se mantienen como hipótesis técnica de trabajo, pendientes de documentación de fábrica. La opción de caja automática se documenta para 1982, no para el modelo base de 1978.

**Exclusión cronológica:** el Mercedes-Benz OC 1214 frontal se registra como lanzamiento de 1979; no tratarlo como colectivo habitual de 1978. El modelo de referencia para el tránsito porteño de ese año sigue siendo el colectivo convencional con trompa.

Consultar el dossier técnico [BUS-001 — Mercedes-Benz LO 1114](BUS-001_Mercedes-Benz-LO1114/README.md) y la biblioteca de [carrocerías](../Bodies/README.md) para las fuentes y limitaciones completas.
