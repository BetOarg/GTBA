# Pick-ups — Biblioteca GTBA

**Registros actuales:** 17. Fuente de verdad: [catálogo maestro](../../../catalog.csv).

## Criterio vigente de inclusión

No se exige prueba individual de circulación en CABA/AMBA para incluir un modelo de época correspondiente al mercado argentino. La prioridad es la industria nacional; los importados se conservan como referencias secundarias. Las notas de presencia local pendiente no bloquean la inclusión del modelo, pero tampoco autorizan a afirmar que una unidad, variante, operador o decoración concreta está documentada. Para el modelado, seguir exigiendo referencias suficientes de identidad y geometría.

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| UTL-001 | Ford F-100 | Punta_de_Diamante | P2 | `backlog` | `needs_year_confirmation` |
| UTL-002 | Ford F-100 | La Loba | P2 | `backlog` | `needs_year_confirmation` |
| UTL-003 | Chevrolet C-10 Brava | local_pickup | P2 | `backlog` | `needs_variant_validation` |
| UTL-004 | Dodge D-100 / D-200 | D-100/DP-100 750 kg; D-200/DP-200 1.000 kg; versiones nafta/diésel | P2 | `research` | `ADEFA_1978_model_table_and_factory_brochure_1968_1969` |
| UTL-008 | Jeep IKA Gladiator | T80 / T-1000, nafta y diésel | P2 | `research` | `needs_1978_exact_variant_and_visual_confirmation` |
| UTL-010 | Peugeot 404 Pick-up | pick-up nacional 1973–1981, nafta/diésel; 10.494 unidades ADEFA | P2 | `research` | `ADEFA_1985_AND_PERIOD_MODEL_HISTORY` |
| UTL-012 | Jeep IKA corto | JA-3UA 4x4 / JA-3UB 4x2; Petitero JA-3CB | P2 | `research` | `needs_1978_exact_variant_evidence` |
| UTL-013 | Jeep IKA largo | JA-2PA 4x4 / JA-2PB 4x2 pickup | P3 | `backlog` | `needs_1978_exact_variant_evidence` |
| UTL-014 | IKA Baqueano | pickup derivada de Estanciera, 1961–1963 aprox. | P3 | `backlog` | `needs_exact_production_year_and_1978_survival` |

| UTL-024 | Isard K-700 | pick-up 1962–1964 | P3 | `research` | `local_production_documented` |
| UTL-025 | Fiat 1500 Multicarga | pick-up 1964–1972 | P2 | `research` | `adefa_model_table` |
| UTL-026 | Fiat 1600 Multicarga | pick-up 1969–1973 | P3 | `research` | `adefa_model_table` |
| UTL-027 | Fiat 125 Multicarga | pick-up 1972–1979 | P2 | `research` | `adefa_model_table` |
| CAR-038 | SIAM Argenta | primera serie Austin A55 derivada, ensamblada 1961–1963 | P3 | `research` | `period_model_and_assembly_documented` |
| UTL-040 | SIAM Argenta | segunda serie de diseño local sobre plataforma Di Tella 1500, 1963–1966 | P2 | `research` | `period_test_and_local_design_documented` |
| UTL-032 | Peugeot T4B | pick-up 403/404, cabina simple/doble, 1967–1973; 15.878 unidades | P2 | `research` | `ADEFA_1978_AND_1985_AND_1967_PERIOD_TEST` |
| UTL-038 | Ford Falcon Ranchero | pick-up 1973–1979, Standard/Deluxe, liviana/pesada; restyling 1978 | P2 | `research` | `1973_launch_and_1978_restyle_documented` |

## Ford Falcon Ranchero — ópticas y carrocería\n\nLa Ranchero comparte el frente de Taxi/Standard del Falcon en 1973–1977. En 1978–1979 ambas terminaciones Standard y Deluxe mantienen las ópticas redondas tradicionales bajo cubreópticas cuadrados de plástico; no llevan el frente rectangular del sedán Deluxe/Futura. La caja y el panel trasero son específicos de Ranchero. Véase [dossier Ford Falcon 1962–1979](../../../../../archivo-automotor-argentino/FORD-FALCON-ARGENTINA-1962-1979.md).\n\n## Carpeta individual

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


## SIAM Argenta — dos generaciones, dos carrocerías

La primera serie (ID permanente `CAR-038`, antes clasificada erróneamente como sedán) deriva de Austin A55/A50 y fue ensamblada localmente bajo licencia BMC. La segunda serie (UTL-040) fue un desarrollo local sobre plataforma SIAM Di Tella 1500, presentado en 1963. No comparten la misma carrocería ni deben usar una malla única. El cambio de categoría de CAR-038 no altera su identificador ni elimina el registro.

Fuentes: [Parabrisas 1963, prueba contemporánea](https://www.testdelayer.com.ar/pruebas/siam-di-tella-argenta-1963.htm); [Archivo de autos, primera serie 1961](https://archivodeautos.wordpress.com/2014/06/16/argenta-la-camioneta-de-siam/); [Archivo de autos, segunda serie nacional](https://archivodeautos.wordpress.com/2018/12/21/siam-argenta-argentina-de-1963/); [Centro Argentino de Ingenieros, historia y datos técnicos](https://www.cai.org.ar/wp-content/uploads/actividades/2018/201801_SIDERURG.pdf#page=93).


## Dodge D-100 / D-200 — versiones nafteras y diésel

Chrysler-Fevre produjo las D-100 y D-200 en San Justo desde 1960. La D-100 se ofrecía para 750 kg y la D-200 para 1.000 kg, con batallas de 2,90 y 3,25 m. Las versiones diésel se identificaban DP-100 y DP-200; ADEFA las desglosa por separado. En los primeros años aparecen insignias De Soto, Dodge y Fargo; desde 1967 se unificó la comercialización bajo Dodge. La gama incluyó motores nafteros Slant Work de seis cilindros y V8 S18, y diésel Perkins 4-203 según versión.

Fuentes:
- [UNLa, folleto histórico Chrysler-Fevre, seis versiones D-100/D-200](https://institutodehistoria.unlam.edu.ar/upload/adjuntos/articulo/105_Banners.pdf#page=2).
- [ADEFA, Anuario 1978, producción por modelo de D-100/DP-100/D-200/DP-200](https://adefa.org.ar/upload/anuarios/anuarios_old/1978.pdf#page=7).
- [Autocosmos, historia argentina de Dodge D-100 y D-200](https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2025/01/30/autos-clasicos-de-argentina-dodge-d-100).


## Peugeot T4B — pick-up derivada del 403 (1967–1973)

La T4B es una pick-up argentina de SAFRAR, presentada a la prensa en agosto de 1967. Su cabina y sector delantero conservan la identidad visual del Peugeot 403, mientras que el motor y la caja proceden del 404. No es una 403 sedán modificada ni debe compartir sin ajustes la geometría de la Peugeot 404 Pick-up (UTL-010).

**Variantes de carrocería**
- Cabina simple: configuración de trabajo, dos o tres plazas según la ficha contemporánea.
- Doble cabina: variante posterior de cuatro puertas, descrita por fuentes especializadas como exclusiva de Argentina. Mantenerla como configuración diferenciada dentro de UTL-032; no crear otro ID hasta establecer si hay diferencias estructurales y cronológicas suficientes para una ficha independiente.
- No transferir las dimensiones publicadas para la cabina simple a la doble cabina.

**Ficha técnica de época para la cabina simple**
- Motor Peugeot XC6-B, naftero, cuatro cilindros, 1.618 cm³; 76 HP SAE a 5.500 rpm (cifra que otras fuentes expresan como aproximadamente 65 CV).
- Tracción trasera; caja C3 de cuatro marchas sincronizadas, con palanca en la columna.
- Suspensión delantera similar a la del 403, con elástico transversal; eje trasero rígido y elásticos semielípticos.
- Frenos hidráulicos a tambor en las cuatro ruedas.
- Batalla 2.900 mm; largo 4.630 mm; ancho 1.680 mm; alto 1.510 mm.
- Trochas: 1.340 mm delante y 1.320 mm detrás.
- Caja de carga: 2.020 × 1.380 × 410 mm.
- Carga útil declarada: 850 kg; peso en orden de marcha 1.250 kg; peso total autorizado 2.100 kg.

**Producción y cronología**
- Presentación documentada en agosto de 1967; ADEFA registra 811 unidades para 1967.
- Producción total 1967–1973: 15.878 unidades, cifra atribuida a ADEFA por fuentes históricas especializadas.
- Discontinuada en 1973 y sucedida por la Peugeot 404 Pick-up.

**Fuentes**
- [Test del Ayer — presentación y prueba contemporánea, Automundo N.º 117, agosto de 1967](https://www.testdelayer.com.ar/industria/peugeot-t4b/peugeot-t4b.htm).
- [ADEFA — Anuario 1968, tabla de producción, fila T4B-5821](https://adefa.org.ar/upload/anuarios/anuarios_old/1968.pdf#page=9).
- [Autocosmos — Peugeot 403 y T4B, variante doble cabina y transición a 404 Pick-up](https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2025/10/02/autos-clasicos-de-argentina-peugeot-403).
- [Autoweb — producción nacional Peugeot, totales ADEFA](https://test.autoweb.com.ar/2024/04/26/2008-nacional-todos-los-peugeot-que-se-hicieron-en-la-argentina/).

**Conservación:** se mantiene el ID UTL-032. La Peugeot 404 Pick-up continúa separada en UTL-010.
