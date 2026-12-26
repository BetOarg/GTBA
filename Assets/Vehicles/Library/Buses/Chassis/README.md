# Chasis de colectivos — Biblioteca GTBA

## Criterio vigente de inclusión

No se exige una prueba individual de circulación en CABA/AMBA para incorporar un modelo de época al archivo. Los vehículos correspondientes a la época y al mercado argentino son candidatos válidos para reconstruir el parque de Buenos Aires. La prioridad es la industria nacional, incluyendo fabricación, ensamble/licencia, carrozado y transformación local. La evidencia de una unidad porteña concreta es complementaria y no bloquea la inclusión del modelo.

Distinguir siempre la existencia del modelo, su cronología, origen industrial, variante técnica y carrocería de la presencia documentada de una unidad específica. No inventar detalles de diseño, pero tampoco descartar un modelo por falta de fotografía o patentamiento porteño. Los estados `needs_1978_evidence`, `local_circulation_pending` y similares deben leerse como falta de documentación de una unidad concreta o de una afirmación local, no como prohibición de incluir el modelo de época.


**Registros actuales:** 28. Fuente de verdad: [catálogo maestro](../../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| BUS-001 | Mercedes-Benz LO 1114 | local_chassis_variants | P0 | `blockout` | `ARTISTICO` |
| BUS-009 | Mercedes-Benz LO 1112 | period_body_variants | P2 | `research` | `manufacturer_and_ADEFA_model_family_documented` |
| BUS-010 | Mercedes-Benz LO 911 | period_body_variants | P3 | `research` | `manufacturer_and_ADEFA_model_family_documented` |
| BUS-011 | Chevrolet C-60 Bedford | local_body_variants | P2 | `research` | `local_chassis_J6LZ1_documented` |
| BUS-012 | Ford B-600 | chasis colectivo convencional 1966–1969; posible superviviente posterior | P3 | `research` | `ADEFA_model_table_1966_1969` |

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
| BUS-039 | Chevrolet C-50 | chasis convencional de colectivo, anterior al C-60 | P3 | `research` | `period_model_family_documented` |
| BUS-040 | Fiat 341 A | chasis de ómnibus de larga distancia, 1970–1971 | P3 | `research` | `adefa_model_table` |
| BUS-041 | Fiat 319 NA | chasis de ómnibus, producción 1972–1976 | P3 | `research` | `adefa_model_table` |
| BUS-042 | Fiat 319 NB | chasis de ómnibus, 18 unidades en 1973 | P3 | `research` | `adefa_model_table` |
| BUS-043 | Fiat 391 | chasis de ómnibus, producción 1975–1976 | P3 | `research` | `adefa_model_table` |
| BUS-044 | Mercedes-Benz O-6600 T | trolebús importado, servicio CABA 1952–1966 | P2 | `research` | `CABA_trolleybus_service_documented` |
| BUS-045 | Scania BR 116 | chasis nacional para ómnibus de larga distancia desde 1978 | P2 | `research` | `manufacturer_first_local_bus_chassis_1978` |
| BUS-046 | Mercedes-Benz O 170 | plataforma autoportante interurbana, motor trasero, desde 1977 | P2 | `research` | `manufacturer_history_1977_launch` |

| BUS-048 | Magirus-Deutz 150 L 12 | ómnibus autoportante, 1969–1974 | P3 | `research` | `ADEFA_1976_model_table_and_DECA_history` |
| BUS-049 | Magirus-Deutz 200 RS 12 | ómnibus autoportante V8, 1969–1978 | P2 | `research` | `ADEFA_1976_model_table_and_period_chassis_dimensions` |
| BUS-050 | Magirus-Deutz 210 EV 120 | chasis de ómnibus, producción 1973–1975 | P3 | `research` | `ADEFA_1976_and_1985_model_tables` |
| BUS-051 | Fiat 697 B | chasis de ómnibus identificado para 1972–1973; carrocería y carrocero desconocidos | P2 | `research` | `vehicle_identification_manual_and_ADEFA_1973` |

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


## Flota oficial del Mundial 1978 — EAM '78

Una publicidad publicada en *Clarín* el 3 de junio de 1978 documenta la provisión de vehículos de Mercedes-Benz Argentina para el Ente Autárquico Mundial '78. La reconstrucción publicada por Archivo de autos informa **70 ómnibus, minibuses y furgones de producción nacional**, además de **58 automóviles Mercedes-Benz importados desde Alemania**, destinados al traslado de delegaciones, autoridades y periodistas. La fuente identifica a YPF como proveedor de combustibles y lubricantes y a El Detalle como carrocera de los ómnibus y minibuses; no identifica el carrocero de los furgones.

### Cómo utilizar esta evidencia

- Es una flota real y fechada del evento de junio de 1978, apta como referencia para vehículos oficiales temporales y logística del Mundial.
- No significa que los 70 vehículos fueran colectivos de línea ni que los 58 automóviles fueran modelos fabricados localmente.
- La publicidad no precisa en el texto disponible los modelos de chasis, carrocerías individuales, matrículas, libreas completas ni itinerarios urbanos.
- Mantener como variantes pendientes de identificación: ómnibus Mercedes-Benz carrozados por El Detalle, minibuses Mercedes-Benz carrozados por El Detalle y furgones Mercedes-Benz de carrocería aún desconocida.
- No crear filas de catálogo duplicadas ni modelar una librea EAM definitiva hasta inspeccionar el aviso original y conseguir fotografías fechadas de las unidades.

**Contexto de escena:** la flota EAM debe aparecer como tráfico de servicio/evento concentrado en junio de 1978, no como flota regular durante todo el año. Las cifras y la asignación de roles proceden de una fuente secundaria que reproduce y comenta el aviso original; la publicidad original debe conservarse como fuente primaria a localizar.

- [Archivo de autos — Mercedes-Benz y los vehículos del EAM '78](https://archivodeautos.blogspot.com/2020/10/mercedes-benz-y-los-vehiculos-del-eam-78.html). Referencia de una publicidad de *Clarín*, 03-06-1978.
- [Archivo de autos — Terrabusi y sus Mercedes-Benz L 608 D de flota de 1978](https://archivodeautos.blogspot.com/2024/12/terrabusi-y-sus-mercedes-benz-l-608-d.html). Aviso de *Clarín*, 29-06-1978, útil como contraste de flota privada de reparto.

**Estado:** flota EAM documentada en términos generales; modelos exactos y decoración individual pendientes de fuente visual primaria verificable.


## Mercedes-Benz O 170 — separación respecto de O 140 y OH urbanos

Mercedes-Benz Argentina documenta el inicio de fabricación en 1977, como sucesor del O 140, con motor OM 352 A turboalimentado de 156 CV y ejes/suspensión reforzados. La ficha técnica secundaria consultada describe plataforma autoportante y motor trasero horizontal. Es un ómnibus interurbano/de excursión, también usado en transporte urbano y servicios del Mundial 1978; no confundir con LO 1114 ni con la posterior familia OH urbana. El O 170 queda registrado como BUS-046; geometría, cotas y carrocerías específicas permanecen pendientes.

Fuentes: [Mercedes-Benz Argentina, cronología institucional](https://www.daimlerchrysler.com.ar/argentina.html); [Camión Argentino, ficha técnica O 170](https://camionargentino.blogspot.com/2012/01/mercedes-benz-o-170.html).

| BUS-047 | Mercedes-Benz LO 914 | chasis de colectivo delantero fabricado desde 1977 | P2 | `research` | `manufacturer_history_1977_launch` |


## Ford B-600 — chasis de colectivo, no camión F-600

La identificación de BUS-012 queda resuelta: corresponde al **Ford B-600**, chasis para colectivo, y no al camión F-600. ADEFA registra 156 unidades en 1966, 113 en 1968 y 12 en 1969. La ausencia de producción posterior en la tabla indica que, si aparece en escenas de 1978, debe tratarse como superviviente de una serie anterior. El camión F-600 permanece separado en TRK-005; el chasis B-7000 de 1979 conserva BUS-033.

Fuente: [ADEFA, Anuario 1971, producción por modelo](https://www.adefa.org.ar/upload/anuarios/anuarios_old/1971.pdf#page=8).

## Mercedes-Benz LO 914 — chasis de colectivo desde 1977

Mercedes-Benz Argentina documenta el comienzo de fabricación del LO 914 en 1977, en paralelo con el camión L 1514 y el ómnibus O 170. Se incorpora como BUS-047. No confundir LO 914 (colectivo urbano de motor delantero) con L 914 (camión mediano, TRK-042) ni con O 170 (ómnibus autoportante).

Fuente: [Mercedes-Benz Argentina, historia industrial](https://www.daimlerchrysler.com.ar/argentina.html).


## Bedford J6LZ1 y chasis Mercedes-Benz anteriores — ampliación documental

Se precisó la producción nacional de la serie Bedford J6 (1960–1968) y la aplicación J6LZ1 como chasis de colectivo. BUS-011 permanece separado del camión J6 (TRK-009), del camión Chevrolet C-60 y de las carrocerías de terceros. También se ampliaron las relaciones entre LO 1112, LO 911, L 1112 y LA 1112. Fichas, cronología y fuentes: [investigación Mercedes-Benz y Bedford 1960–1980](../../../../../archivo-automotor-argentino/MERCEDES-BENZ-BEDFORD-ARGENTINA-1960-1980.md).

## Fiat 697 B — chasis de ómnibus 1972–1973

El manual técnico *Automotores: su identificación (1928–1997)* lista expresamente el **Fiat 697 B OMNIBUS** para 1972 y 1973. El texto indica que la unidad salía de fábrica como «chasis para ómnibus» y que el autor no había localizado un ejemplar carrozado ni identificado al carrocero. Por tanto, BUS-051 representa el chasis y no una carrocería terminada.

ADEFA 1973 registra 62 unidades (30 en 1971 y 32 en 1972), pero incluye la fila 697 B dentro del subtotal «chasis p/camiones», aunque el manual de identificación lo clasifica como ómnibus. Se conserva explícitamente esta discrepancia estadística; no se altera la tabla de producción ni se inventa una explicación. Separar BUS-051 del 697 N/T 6x4 y del 697 BN militar 6x6 (TRK-049).

**Pendiente:** folleto Fiat, dimensiones y batalla, ubicación del motor, capacidad y carrocerías compatibles, identificación de un chasis superviviente y carrocero.

Fuentes: [Diego P. Roda, *Automotores: su identificación (1928–1997)*, sección Fiat–Ómnibus](https://cidepasoc.wordpress.com/wp-content/uploads/2016/10/automotores-su-identificacion-1928-1997-1c2ba-parte1.pdf#page=47); [ADEFA, Anuario 1973, tabla Fiat Concord](https://www.adefa.org.ar/upload/anuarios/anuarios_old/1973.pdf#page=7).
