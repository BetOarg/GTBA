# Carrocerías de colectivos — Biblioteca GTBA

## Criterio vigente de inclusión

No se exige una prueba individual de circulación en CABA/AMBA para incorporar un modelo de época al archivo. Los vehículos correspondientes a la época y al mercado argentino son candidatos válidos para reconstruir el parque de Buenos Aires. La prioridad es la industria nacional, incluyendo fabricación, ensamble/licencia, carrozado y transformación local. La evidencia de una unidad porteña concreta es complementaria y no bloquea la inclusión del modelo.

Distinguir siempre la existencia del modelo, su cronología, origen industrial, variante técnica y carrocería de la presencia documentada de una unidad específica. No inventar detalles de diseño, pero tampoco descartar un modelo por falta de fotografía o patentamiento porteño. Los estados `needs_1978_evidence`, `local_circulation_pending` y similares deben leerse como falta de documentación de una unidad concreta o de una afirmación local, no como prohibición de incluir el modelo de época.


**Registros actuales:** 23. Fuente de verdad: [catálogo maestro](../../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| BUS-002 | El Detalle | LO1114_compatible_variants | P1 | `backlog` | `needs_bodybuilder_year_validation` |
| BUS-003 | La Favorita | LO1114_compatible_variants | P1 | `backlog` | `needs_bodybuilder_year_validation` |
| BUS-004 | ALA | LO1114_compatible_variants | P1 | `backlog` | `needs_bodybuilder_year_validation` |
| BUS-005 | La Union | LO1114_compatible_variants | P1 | `backlog` | `needs_bodybuilder_year_validation` |
| BUS-006 | San Juan | LO1114_compatible_variants | P1 | `backlog` | `needs_bodybuilder_year_validation` |
| BUS-007 | El Indio | LO1114_compatible_variants | P1 | `backlog` | `needs_bodybuilder_year_validation` |
| BUS-008 | DIC | LO1114_compatible_variants | P1 | `backlog` | `needs_bodybuilder_year_validation` |
| BUS-021 | CEAP | LO1114_and_period_chassis_variants | P2 | `research` | `DNRPA_bodybuilder_registry_and_period_fleet_examples` |
| BUS-022 | Ottaviano | LO1114_and_period_chassis_variants | P2 | `research` | `DNRPA_bodybuilder_registry_and_period_fleet_examples` |
| BUS-023 | Eivar | LO1114_and_period_chassis_variants | P2 | `research` | `DNRPA_bodybuilder_registry` |
| BUS-024 | Splendid | LO1114_and_period_chassis_variants | P2 | `research` | `DNRPA_bodybuilder_registry_and_period_fleet_examples` |
| BUS-025 | Gonzalez | period_bus_body_variants | P3 | `research` | `DNRPA_bodybuilder_registry` |
| BUS-026 | Bi-Met | period_bus_body_variants | P3 | `research` | `DNRPA_bodybuilder_registry` |
| BUS-027 | Bus Carrocerias | period_bus_body_variants | P3 | `research` | `DNRPA_bodybuilder_registry` |
| BUS-028 | Suyai | period_bus_body_variants | P2 | `research` | `DNRPA_bodybuilder_registry_and_period_fleet_examples` |
| BUS-029 | La Buena Estrella | period_bus_body_variants | P3 | `research` | `DNRPA_bodybuilder_registry` |
| BUS-030 | Limetal | period_bus_body_variants | P3 | `research` | `DNRPA_bodybuilder_registry` |
| BUS-031 | Industrias Alcar | period_bus_body_variants | P3 | `research` | `DNRPA_bodybuilder_registry` |
| BUS-032 | El Diseño | period_bus_body_variants | P2 | `research` | `DNRPA_bodybuilder_registry_and_period_fleet_examples` |

| BUS-035 | El Condor | Mercedes_Benz_LO1114_1978_line_65_and_102 | P1 | `research` | `period_line_fleet_documentation_1978` |
| BUS-036 | Fram | period_LO1114_variants | P2 | `research` | `period_line_identity_documented_exact_year_pending` |
| BUS-037 | Crovara | period_LO1114_variants | P2 | `research` | `period_line_identity_documented_exact_year_pending` |
| BUS-038 | Biglia | Mercedes_Benz_LO1114_1978_AMBA | P2 | `research` | `period_unit_1978_and_AMBA_operator_history` |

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


## Evidencia nueva consultada — Buenos Aires y AMBA, 1977–1979

### Combinaciones documentadas o candidatas

| Chasis | Carrocería | Línea / unidad | Fecha y lugar publicados | Evaluación para GTBA |
|---|---|---|---|---|
| Mercedes-Benz LO 1114/483 | La Favorita (1973, 21 asientos) | Transportes del Tejar, línea 67, interno 19 | Capital Federal; fecha estimada 1978–1979 | **Evidencia metropolitana fuerte**, pero fecha aproximada y no prueba de circulación durante todo 1978. Referencia principal para cotejo visual. |
| Mercedes-Benz LO 1114/483 | ALA (1978–1979, 21 asientos) | Transportes del Tejar, línea 67, interno 7 | Foto de archivo sin fecha original confirmada; el registro del modelo de carrocería indica 1978–1979 | Confirma la variante de carrocería y su asociación con la empresa/línea; falta datar la fotografía. No usar como unidad 1978 confirmada. |
| Mercedes-Benz LO 1114/483 | El Detalle (1977, 21 asientos) | Cooperativa T.T.A. Centenario, línea 152, interno 33 | Martínez/Buenos Aires?; octubre de 1977? | Carrocería y chasis identificados, pero lugar y mes/año aparecen con interrogantes. Mantener como candidato metropolitano. |
| Mercedes-Benz LO 1114/483 | Alcorta AL 615 (1978, 21 asientos) | Cía. de Transportes La Argentina, línea 87, interno 6 | Registro fotográfico: San Pedro, 1978 | Útil para estudiar la carrocería exacta de 1978. No demuestra presencia de esa unidad en CABA; la línea se identifica como nacional metropolitana, pero la localización publicada exige aclaración. |

Fuentes de los registros individuales:
- [BusAmerica — LO 1114 La Favorita, línea 67, interno 19](https://bus-america.com/galeria/displayimage.php?album=831&pid=48262).
- [BusAmerica — LO 1114 ALA, línea 67, interno 7](https://bus-america.com/galeria/displayimage.php?album=154&pid=63368).
- [BusAmerica — LO 1114 El Detalle, línea 152, interno 33](https://bus-america.com/galeria/displayimage.php?pid=5476).
- [BusAmerica — LO 1114 Alcorta AL 615, línea 87, interno 6](https://bus-america.com/galeria/displayimage.php?pid=11708).

### Carroceros activos en el período

Suplementos dominicales del diario *La Prensa* del **9 de octubre de 1977** y **24 de septiembre de 1978** reproducen avisos de CEAP, DIC, El Detalle, El Indio, ALA y San Miguel. Esto respalda actividad comercial de esos carroceros en el período, pero no demuestra por sí solo qué líneas porteñas tenían unidades de cada uno en servicio en 1978.

- [Archivo de autos — Carrocerías para colectivos a finales de los años setenta](https://archivodeautos.blogspot.com/2020/12/carrocerias-para-colectivos-finales-de.html).

### Criterios de representación

- No combinar automáticamente cualquier carrocería con cualquier chasis. La tabla anterior registra asociaciones concretas; cada combinación nueva requiere fuente.
- La configuración de 21 asientos aparece en varios de los registros, pero no debe convertirse en regla universal para todas las carrocerías, batallas o servicios.
- La referencia de línea 67 es especialmente útil para representar una flota con más de un carrocero sobre LO 1114; todavía falta reconstruir proporciones y libreas completas con fotos originales.
- Las fotos y escaneos de BusAmerica/CEAP son referencias de investigación; su publicación no equivale a autorización para redistribuirlas dentro del juego.
- No se agregaron filas nuevas al catálogo: los carroceros ya están registrados como BUS-002 a BUS-008 y BUS-021 en adelante. Esta actualización mejora la evidencia de algunos registros existentes.
