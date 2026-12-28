# Utilitarios — Biblioteca GTBA

**Registros actuales:** 27. Fuente de verdad: [catálogo maestro](../../../catalog.csv).

## Criterio vigente de inclusión

No se exige prueba individual de circulación en CABA/AMBA para incluir un modelo de época correspondiente al mercado argentino. La prioridad es la industria nacional; los importados se conservan como referencias secundarias. Las notas de presencia local pendiente no bloquean la inclusión del modelo, pero tampoco autorizan a afirmar que una unidad, variante, operador o decoración concreta está documentada. Para el modelado, seguir exigiendo referencias suficientes de identidad y geometría.

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| UTL-005 | IME Rastrojero Diesel | P-68 caja metálica / P-70 caja de madera / P-69 chasis / C-76 doble cabina | P2 | `research` | `period_manual_and_factory_variant_documentation` |
| UTL-006 | IME Rastrojero Diesel | furgón integral derivado de P-68; carrocería cerrada distinta de pickup | P2 | `research` | `period_manual_and_factory_variant_documentation` |
| UTL-007 | IKA Estanciera | Rural pasajeros / Utilitario panel van | P2 | `research` | `needs_1978_survival_and_body_evidence` |
| UTL-009 | Citroën 3CV AK 400 | furgón 1978–1979, chasis/cabina argentinos y caja ensamblada en Uruguay | P2 | `research` | `argentina_chassis_cab_uruguay_body_1978` |
| UTL-011 | IES Carga | post_1983_model | PX | `excluded` | `confirmed_later_than_period` |
| UTL-015 | IKA Estanciera | Utilitario panel van | P3 | `backlog` | `needs_1978_survival_and_body_evidence` |
| UTL-016 | IAME Justicialista Chatita | pick-up 1953–1955 | P3 | `research` | `official_iame_family_documented` |
| UTL-017 | IAME Justicialista Multicarga | furgón/panel 1953–1955 | P3 | `research` | `official_iame_family_documented` |
| UTL-018 | DINFIA Rastrojero Rural R-63 | rural 1963; carrocería distinta de pickup/van | P3 | `research` | `period_reference_secondary` |
| UTL-019 | IME Rastrojero Gauchita | rural de los años 70; serie y carrocero pendientes | P3 | `research` | `secondary_model_reference` |
| UTL-020 | IME Rastrojero X-78 | chasis-cabina para carrozar, 1969–1980 | P2 | `research` | `production_years_documented` |
| UTL-021 | Autoar Micropanoramico | minibús 1958–1962 | P3 | `research` | `secondary_history_only` |
| UTL-022 | Autoar Pickup and Rural | pick-up y rural, años 50 | P3 | `research` | `secondary_history_only` |
| UTL-023 | Auto Union F-1000 | furgón, pick-up y minibús | P2 | `research` | `IASFSA_market_exit_1969_documented_1979_end_date_contradicted` |
| UTL-028 | Bambi Pick-up | pick-up 1960–1963 | P3 | `research` | `20_units_secondary_1963` |
| UTL-029 | Citroën AZU / AK / AKR | furgones 2CV/AZU/AZUB 1960–1970 y 3CV/AK/AKR 1969–1979 | P2 | `research` | `CITROEN_ARGENTINA_FURGONETTE_PRODUCTION_AND_MODEL_CHRONOLOGY` |
| UTL-030 | Zanella Motocarga | triciclo de carga, años 70 | P3 | `research` | `argentina_product_line_documented_local_circulation_pending` |

| UTL-031 | Mercedes-Benz 220 D Pick-up | El Detalle 2/4 puertas, 1971 | P2 | `research` | `manufacturer_history_1971` |

| UTL-033 | Isard T-700 Kombi | rural_1961_1964 | P3 | `research` | `local_rural_variant_1961_secondary` |

| UTL-034 | DKW Moto-Furgón | 125cc_cargo_three_wheeler_or_motofurgon | P2 | `research` | `argentina_license_product_line_documented_body_variants_pending` |
| UTL-035 | DKW Moto-Furgón | 150cc_cargo_motofurgon_1962 | P2 | `research` | `1962_period_advertisement_350kg_payload_documented` |
| UTL-036 | Zanella Z-Carga | 175cc_motocarga_early_1970s | P2 | `research` | `1971_zero_km_price_listing_documented_exact_body_pending` |
| UTL-037 | Franbretta Motocarga | triciclo nacional; furgón y pick-up documentados en avisos de 1978–1979 | P2 | `research` | `1978_1979_Clarín_ads_and_CABA_dealer_documented_exact_specs_pending` |
| UTL-042 | SIAM Siambretta Motofurgón 125 | triciclo de carga FD; caja abierta, furgón cerrado o cabina/caja | P2 | `research` | `argentina_product_family_and_three_body_configurations_documented` |
| UTL-043 | SIAM Siambretta Motofurgón 150 | derivado 150 cc del FD; tres configuraciones de carrocería | P2 | `research` | `argentina_150cc_derivative_and_body_family_documented` |
| UTL-039 | Renault 4F / 4F6 | furgoneta nacional desde 1964; 4F6 de plataforma larga desde 1975 | P1 | `research` | `RENAULT_ARGENTINA_FACTORY_HISTORY_AND_ADEFA` |
| UTL-041 | Piaggio Apecar P.2 | triciclo importado; caja abierta o furgón, oferta CABA en 1980 | P2 | `research` | `1980_Clarín_launch_ad_and_CABA_showrooms_documented_local_frequency_pending` |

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


## Citroën — evolución de furgones nacionales

- **2CV AZU/AZUB:** furgonetas de primera etapa, ensambladas inicialmente en Jeppener y producidas hasta marzo de 1970.
- **3CV AK/AKR:** nueva familia comercial desde 1969, con variantes de panel cerrado y vidrios laterales; producción hasta 1979.
- **AK 400:** variante posterior con configuración diferenciada; conservar en UTL-009 para el periodo 1978–79.
- **IES Carga:** modelo posterior a 1983, fuera del periodo del archivo; se conserva como registro excluido y no se mezcla con la producción Citroën.

Fuentes:
- [Clarín — cronología de 2CV, AZU/AZUB y 3CV AK](https://www.clarin.com/autos/citroen-cumple-100-anos-auto-mafalda-todavia-sigue-vivo_0_GuNZvdVDd.html).
- [Citroën Club Buenos Aires — producción anual de AZU/AK/AK 400](https://www.citroclub.com.ar/historia.htm).
- [MECON — historia industrial Citroën Argentina](https://cdi.mecon.gob.ar/greenstone/collect/informac/index/assoc/HASH5d4e.dir/doc.pdf#page=18).

## Renault 4 Furgoneta / 4F / 4F6 — variantes comerciales nacionales

- La furgoneta nacional se fabricó desde febrero de 1964. Se ofrecía como furgón de carga con laterales cerrados o como break con asientos traseros y ventanillas.
- IKA también desarrolló una ambulancia Renault 4F, transformación especial que debe distinguirse de las carrocerías de serie.
- En 1970 la denominación comercial de la variante de carga pasó a 4F. En 1971 el motor de 747 cm³ fue reemplazado por uno de 782 cm³; también se ofreció el motor de 845 cm³ en la F4.
- En 1975 la 4F6 incorporó una plataforma 80 mm más larga. La fuente de fábrica indica cargas útiles de 400 o 440 kg según motor.
- Renault informa 9.145 unidades comerciales dentro del total argentino de la familia R4, cifra que incluye 173 pickups. No usarla como total exclusivo de furgones.
- La pickup internacional sobre base 4F6 presentada en 1978 se fabricaba en Auvergne; la pickup ensamblada localmente por VEFRA con CKD uruguayo llegó en 1985. Mantenerlas separadas.
- No confundir UTL-039 con el R4 de pasajeros CAR-023 ni con otros utilitarios derivados.

Fuentes:
- [Renault Argentina — Historia del Renault 4](https://prensa.renault.com.ar/comunicado/historia-del-renault-4-en-argentina).
- [Renault Classic — Renault 4 en Sudamérica](https://cdn.group.renault.com/ren/master/renault-classic/tools-and-services/Renault4T2.pdf#page=12).
- [MotorDigital — dossier Renault 4, datos técnicos F4/4F6](https://motordigital.com.ar/revista/009.pdf#page=34).
- [MotorMagazine — 60 años del Renault 4 en Argentina](https://motormagazine.com.ar/renault-celebro-el-60-aniversario-de-fabricacion-del-r4-en-argentina/).

## Peugeot — pick-ups nacionales T4B y 404

### UTL-032 — Peugeot T4B (1967–1973)
- La T4B es una pick-up nacional basada en estructura/carrocería 403 con mecánica 1.6 de la familia 404. No es una 404 Pick-up.
- ADEFA acumula 15.878 unidades hasta 1973. En 1973 figuran 54 unidades adicionales.
- Se ofreció cabina simple y doble cabina; esta última es una configuración singular del mercado argentino. Las cotas conocidas de la cabina simple no deben aplicarse a la doble.
- La documentación de época informa motor XC6-B 1.618 cm³, 76 HP SAE a 5.500 rpm, caja C3 de cuatro marchas, tracción trasera y carga útil de 850 kg.

### UTL-010 — Peugeot 404 Pick-up (1973–1981)
- Sucesora de la T4B, con versiones nafteras y diésel. ADEFA 1985 registra 7.248 nafteras y 3.246 diésel, total 10.494 unidades.
- El 404 D emplea motor diésel 1.9 L de la familia. Mantener separados bastidor, caja de carga y detalles frontales de la T4B.
- No confundir con la Peugeot 504 Pick-up nacional, cuya producción comenzó en 1983.

Fuentes:
- [ADEFA — Anuario 1978, producción T4B y 404 Pick-up](https://www.adefa.org.ar/upload/anuarios/anuarios_old/1978.pdf#page=8).
- [ADEFA — Anuario 1985, acumulados de pick-ups 404](https://www.adefa.org.ar/upload/anuarios/anuarios_old/1985.pdf#page=10).
- [Autocosmos — historia de la T4B](https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2025/10/02/autos-clasicos-de-argentina-peugeot-403).
- [Autocosmos — Peugeot 404, motores y Pick-up](https://noticias.autocosmos.com.ar/2025/02/20/autos-clasicos-de-argentina-peugeot-404).
- [AUTOWEB — Peugeot nacionales y años de fabricación](https://test.autoweb.com.ar/2024/04/26/2008-nacional-todos-los-peugeot-que-se-hicieron-en-la-argentina/).

## IME Rastrojero Diesel — separar variantes de carrocería

La familia Rastrojero Diesel no debe tratarse como una única pickup genérica. La documentación técnica distingue P-68 con caja metálica, P-70 con caja de madera, P-69 sin caja para carrozar y C-76 doble cabina. Sobre la base P-68 también se construyeron furgón integral, rural y ambulancia; son carrocerías específicas. El X-78 (UTL-020) es chasis-cabina para carrozar, distinto de las versiones P-69 y de la pickup terminada.

Fuentes:
- [Test del Ayer, prueba técnica Rastrojero Diesel Indenor](https://www.testdelayer.com.ar/pruebas/rastrojero/rastrojero-diesel.htm).
- [Archivo de autos, variantes de Rastrojero Diesel desde 1972](https://archivodeautos.wordpress.com/2023/05/22/rastrojero-diesel-y-las-versiones-que-ofrecia-ime-desde-el-ano-1972/).
- [FAdeA, ficha técnica Rastrojero P-68](https://www.fadeasa.com.ar/documentos/30/Libro_versi%C3%B3n_web_COMPRIMIDO.pdf#page=96).

## IME Frontalito y camiones frontales medianos

El Frontalito F-71 es el camión frontal más pequeño de la gama y no debe confundirse con el O-68/F-81, de mayor porte. La familia mediana evolucionó de O-68 a F-81; SM-81 y M-91 corresponden a camiones frontales posteriores, con el M-91 de 3,5 toneladas y motor Indenor de seis cilindros. No reutilizar la cabina o el bastidor de F-71 para todas las familias sin cotejar planos.

Fuentes:
- [Archivo de autos, Frontalito F-71 y Frontal O-68/F-81](https://archivodeautos.blogspot.com/2021/11/frontalito-y-frontal-dos-camiones.html).
- [Archivo de autos, línea IME de 1979](https://archivodeautos.blogspot.com/2011/12/la-linea-de-ime-de-1979.html).
- [Archivo de autos, ficha de variantes Rastrojero y camiones IME 1979](https://archivodeautos.blogspot.com/2011/12/la-linea-de-ime-de-1979.html).


## SIAM Siambretta Motofurgón — 125 y 150

Los Motofurgones son triciclos comerciales derivados de la familia Siambretta, no scooters de pasajeros ni equivalentes a la posterior Franbretta. El 125 se ofreció con caja abierta, furgón cerrado y cabina cerrada con caja abierta. El 150 se comercializó entre 1962 y 1965 con el mismo abanico general de carrocerías; hay indicios de una variante de horquilla reforzada. No trasladar motor, transmisión, cotas ni carga útil de Franbretta UTL-037. Fuente argentina especializada: [El Siambrettista — historia de la Siambretta](https://www.elsiambrettista.com.ar/nota/historia-de-la-siambretta).
