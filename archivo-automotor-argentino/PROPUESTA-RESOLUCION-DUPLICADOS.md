# Propuesta de resolución de duplicados y registros mezclados

**Estado:** propuesta documental; no modifica ni elimina filas de `Assets/Vehicles/catalog.csv`.
**Regla:** conservar los IDs existentes. No reasignar un ID a otro vehículo. Crear IDs nuevos únicamente cuando se confirme una variante física independiente.

## 1. Solapamientos: decisión recomendada

| Registros | Diagnóstico | Resolución propuesta | Evidencia pendiente |
|---|---|---|---|
| MOT-002 / MOT-009 | Ambos registros describen la familia Siambretta, pero agrupan variantes de manera imprecisa. La fuente especializada distingue 125 D Standard, 125 LD De Lujo, 150 LD, 175 TV, 175 AV y 150 LI (esta última importada); también existieron 125/150 Motofurgón y Siambretta 48. | **No son dos activos geométricos válidos tal como están.** Mantener temporalmente MOT-002 como registro paraguas de familia, marcar MOT-009 como duplicado documental pendiente de retiro/alias y preparar IDs específicos para cada carrocería/variante con evidencia. No usar LI/TV como si fueran denominaciones locales sin aclarar el origen; la 150 LI fue importada y la 175 AV fue diseño argentino con diferencias visibles respecto de TV. | Verificar cada versión con folleto/fotos de época y decidir qué variantes tienen diferencias suficientes para mallas o interiores propios. La cronología especializada sitúa 125 D/LD hasta 1962, 175 TV desde 1963, 175 AV entre 1964–1966 y fin de producción SIAM en junio de 1966. [S1] |
| MOT-004 / MOT-055 / MOT-056 | MOT-004 representa la etapa de Ceccato 100 importada/armada por Zanella; MOT-055/056 son los modelos Zanella 100 Turismo y 100 Super Sport anunciados en 1961. La misma publicidad también anuncia las versiones 125 Turismo y 125 Super Sport, que no deben confundirse con las 100. | No fusionar automáticamente. MOT-004 debe quedar como familia histórica Ceccato, no como tercer modelo 3D definido. Mantener 055/056 como variantes 100 mientras se verifica si las diferencias de carrocería justifican dos mallas; crear registros nuevos para las Zanella 125 Turismo/Super Sport si la evidencia visual confirma diferencias. La nota de época diferencia el origen Ceccato 100 cc del desarrollo local Zanella 125 (123,6 cc). [S2] | Obtener el anuncio completo y fotografías de época de las 100 y 125; comparar tanque, asiento, horquilla, guardabarros, motor y escape. |
| UTL-030 / UTL-036 | Motocarga genérica frente a Z-Carga 175 documentada en lista de precios de 1971. | Mantener UTL-036 como modelo específico. UTL-030 queda como familia no modelable hasta identificar nombre comercial, número de ruedas y caja; no contarlo como segundo modelo confirmado. | Catálogo Zanella, fotografías y documentación de carrocería. |
| UTL-007 / UTL-015 | Ambos refieren a Estanciera, pero la Rural vidriada y el Furgón Utilitario tienen laterales traseros y acceso posterior distintos. La documentación describe al furgón con paneles laterales sin ventanas y puertas traseras de dos hojas; la Rural usa ventanillas laterales y portón dividido horizontalmente. [S4] | **Mantener separados.** UTL-007 = Rural pasajeros; UTL-015 = Furgón Utilitario panel. Comparten base/plataforma, pero requieren carrocerías y mallas diferenciadas. | Falta evidencia específica de unidades supervivientes en Buenos Aires en 1978; la existencia histórica y la diferencia de carrocería están documentadas. |
| UTL-009 / UTL-029 | UTL-009 identifica Citroën 3CV AK400; UTL-029 agrupa AZU, AK y AK400. La AK400 aparece en 1978 con caja de carga más alta que la AK anterior; la IES Carga de 1983 es posterior y además tiene caja más corta y cambios de ubicación de auxilio/tanque. [S3] | **Mantener UTL-009 para AK400 1978** y restringir UTL-029 a AZU/AK anteriores, sin AK400. No llamar IES Carga a la AK400 de 1978 ni mezclar su carrocería con la IES Carga de 1983. | Completar variantes AK/AKR y evidencia fotográfica de unidades porteñas; documentar el cambio de altura de caja AK→AK400. |
| CAR-098/099 / CAR-100/101 | Fiat 770 Coupé (1965) precedió al Fiat 800 Coupé y Spider (1966–1970). El 770 Spider no aparece en la cronología consultada; el Spider nace con el 800. El 800 Coupé incorpora motor 797 cc y tablero de cuatro relojes; el 770 utilizaba 767 cc y tablero más simple. [S5] | **Estructura recomendada:** CAR-098 como familia Coupé con variantes cronológicas 770/800 y diferencias de mecánica/interior; CAR-099 como Spider 800, geometría separada. CAR-100 debe quedar como alias/variante 770 Coupé, no segundo activo geométrico; CAR-101 debe quedar pendiente de baja documentada porque el 770 Spider no está respaldado. No eliminar ni reasignar IDs hasta migrar referencias y validar catálogo. | Comparar carrocería exterior 770 vs 800 con folletos/fotos de fábrica; confirmar si hay cambios de paneles. No dividir la cifra ADEFA de 7.807 unidades entre coupé y spider: la fuente no discrimina. |

## 2. Registros que mezclan modelos o versiones

No son duplicados exactos, pero cada fila debe dividirse antes de asignar producción 3D:

| Registro | Problema | Resolución |
|---|---|---|
| CAR-033 | Valiant II, III y IV en una sola fila. Valiant I/V-200 y II comparten carrocería Plymouth; III y IV derivan del Dodge Dart y comparten casco básico con cambios de trompa, cola, capot y baúl. [S6] | Separar en tres configuraciones históricas: II (misma carrocería que V-200, motor/cambio de 1963), III (nueva carrocería desde 1964) y IV (revisión de carrocería desde 1966). Reutilizar la estructura central III/IV, pero modelar paneles exteriores y detalles propios; mantener GT/Coronado como acabados/versiones sobre la base correspondiente. |
| TRK-004 | Mercedes-Benz L 1514, L 1517 y L 1521 agrupados. Las fuentes sitúan L 1517 desde 1974, L 1514 desde 1977 y L 1521 desde 1979; sus motores y transmisiones difieren. El L 1514 1978 ofrece variantes L/LK y tres batallas; el L 1517 recibe cabina nueva en 1979; L 1521 usa OM 355/5 de cinco cilindros. [S7] | Separar por modelo y año. Para 1978 priorizar L/LK 1514 y L 1517; registrar L 1521 como incorporación 1979, fuera del tráfico 1978 estricto. No tratar L 1518 (1980) como sinónimo: es una evolución del 1517. Las variantes L rígido y LK volcador comparten cabina pero requieren bastidor/caja y accesorios distintos. |
| TRK-010 | Fiat 619 N1 y T1 agrupados. Un documento oficial de 1972 distingue el 619 N1 como camión de dos ejes para caja de carga y acoplado, y el 619 T1 como tractor de dos ejes para semirremolque; ambos usan motor Fiat diésel de 260 CV en esa ficha. [S8] | Separar las configuraciones N1 y T1 en catálogo/activos. Reutilizar cabina y frente si la serie/año lo confirma; diferenciar chasis, quinta rueda, caja y equipamiento. No asumir que comparten batalla ni configuración exacta para 1978 sin folleto del año. |
| TRK-024 | Ford F-350 y F-500 agrupados. La F-350 local de la generación «Punta de diamante» se produjo desde 1968 hasta 1973 y recibió un restyling frontal en 1972; la documentación oficial de 1971 incluye F-350 y F-500 entre los camiones Ford. ADEFA registra F-500 nafta con 816 unidades acumuladas hasta 1978, pero no unidades nuevas en 1979–1983. [S10] | Mantener F-350 y F-500 como modelos separados hasta confirmar chasis, PBV, motor y cabina del F-500. No asignar al F-500 la carrocería/dimensiones del F-350 por semejanza. F-350: documentar carrocería/cabina 1968–1973 y cambios 1972. F-500: supervivencia posible, frecuencia muy baja; confirmar configuración exacta. |
| MOT-010 | Vespa 150 y 150 GS agrupadas. Las dos aparecen como modelos importados a Argentina por Juan Manuel Fangio desde 1956. La GS es una variante deportiva con carrocería/detalles de manillar, asiento, ruedas, motor y frenos diferentes según la evolución de serie. [S9] | Separar Vespa 150 estándar y Vespa 150 GS como variantes distintas; reutilizar componentes comunes solo tras cotejar la serie exacta. Mantener ambos como supervivientes históricos posibles, no tráfico frecuente sin evidencia porteña de 1978–1980. |
| MOT-078 | CZ 125 y 175 Trail agrupadas. | No asignar al parque local hasta demostrar importación/venta argentina anterior a 1981; luego separar variantes si difieren físicamente. |
| TAX-007 | «Fiat 1500 o 125» mezcla dos modelos. | No modelar como un taxi concreto. Buscar fotos/avisos de flota y crear una configuración taxi por modelo confirmado. |

## 3. Colisión de identificadores en el registro de activos 3D

`docs/registro-activos-3d.md` contenía IDs de catálogo reutilizados para modelos distintos (por ejemplo, CAR-010 asignado allí a Chevrolet Chevy, mientras el catálogo maestro asigna CAR-010 a Dodge GTX). La tabla inicial fue convertida a referencias descriptivas sin IDs. Desde ahora:

- `Assets/Vehicles/catalog.csv` es la única fuente de verdad de `asset_id`.
- Los prefijos `RES-*` del registro de reservas son claves de planificación, no IDs de activos ni sustitutos del catálogo.
- No copiar IDs entre documentos sin comprobar su fila actual en el catálogo.

## 4. Orden seguro de resolución

1. Cotejar fuentes primarias o contemporáneas de cada solapamiento.
2. Determinar si la diferencia cambia la geometría exterior, interior o los elementos funcionales.
3. Definir qué ID se conserva y documentar alias, variantes y período.
4. Actualizar índices y dossiers junto con el catálogo, en un único cambio revisado.
5. Ejecutar validador de catálogo, validador de biblioteca, lint y búsquedas de enlaces/IDs repetidos.
6. No borrar carpetas, referencias ni manifiestos hasta verificar que ningún otro documento los utiliza.


## 6. Colectivos: combinaciones chasis + carrocería con evidencia fechada

Para el colectivo no alcanza con catalogar la carrocera de forma aislada: el activo histórico debe ser la combinación de chasis, batalla, carrocería, distribución de asientos y año. Los siguientes registros sirven como referencias de configuración; no implican que todas las unidades fueran comunes en CABA.

| Configuración documentada | Evidencia disponible | Tratamiento |
|---|---|---|
| Mercedes-Benz LO 1114/483 + El Indio Campeón 78 10068 | Plano de carrocería presentado ante el M.O.S.P.; 1978, 21 asientos. La fuente muestra el plano, no una unidad de línea identificada. [S11] | Candidato fuerte de carrocería 1978; registrar como configuración de 21 asientos. La apertura de puerta eléctrica que aparece en el plano requiere confirmar si fue estándar o prototipo. |
| Mercedes-Benz LO 1114/483 + El Indio | Fotografía publicada en *El Transportista*; carrocería 1977, línea 39 de Buenos Aires, unidad urbana documentada en 1977. [S12] | Evidencia de uso en CABA antes del período; sirve como referencia visual de la generación, pero no es automáticamente el mismo Campeón 78. |
| Mercedes-Benz LO 1114/483 + El Detalle | Carrocería 1977, 21 asientos, línea 152, interno 33; ubicación indicada como Martínez y fecha probable octubre de 1977. [S13] | Referencia fechada de AMBA. No trasladar a CABA sin confirmar recorrido/fecha de la unidad. |
| Mercedes-Benz LO 1114/483 + La Favorita | Carrocería 1973, 21 asientos, línea 67, interno 19; la ficha del archivo propone 1978–1979 como fecha de la fotografía, con incertidumbre explícita. [S14] | Evidencia de una unidad porteña probable en el límite 1978–79; conservar como candidata y no como prueba definitiva de fecha. |
| Mercedes-Benz LO 1114/517 + C.E.A.P. | Ficha de archivo: 1978, 21 asientos, línea 273 de La Plata. En el debate técnico de la misma página hay discrepancia sobre la batalla efectiva y la distribución de ventanillas. [S15] | No fijar la geometría del bastidor ni la batalla usando solo la ficha. Solicitar plano/foto ortogonal o ficha Mercedes del chasis. |
| Mercedes-Benz LO 1114 + El Cóndor | Catálogo de colectivos restaurados identifica unidades de líneas 102 y 175 como El Cóndor 1978; falta aún localizar una ficha individual con número de chasis, batalla y carrocería. [S16] | Pista de combinación 1978 CABA; no elevar a configuración cerrada hasta recuperar foto/registro individual. |

### Consecuencia para el catálogo

- Mantener BUS-001 como familia de chasis LO 1114, pero no usar su GLB proxy como modelo histórico.
- Las filas BUS-002 a BUS-008, BUS-021 a BUS-032 y BUS-035 en adelante identifican carrocerías/fabricantes, no vehículos completos intercambiables.
- Para producción 3D, abrir un dossier por combinación comprobada (por ejemplo, LO1114-483_ElIndio_Campeon78_21p) y documentar en él el chasis, la batalla, la carrocera, los asientos, las puertas y la unidad de referencia. No inventar una combinación solo porque la carrocera aparece en el catálogo.
- Las imágenes de archivo se usan como referencias de investigación; no se incorporan al juego ni al repositorio como texturas sin licencia.

### Fuentes

- [S11] Bus América, «Mercedes-Benz LO1114 - El Indio Campeón 78 10068»: https://bus-america.com/galeria/displayimage.php?album=5&pid=4643
- [S12] Bus América, «Mercedes-Benz LO 1114/483 - El Indio» (línea 39, 1977): https://bus-america.com/galeria/displayimage.php?pid=12234
- [S13] Bus América, «Mercedes-Benz LO 1114 - El Detalle - Centenario» (línea 152, 1977): https://bus-america.com/galeria/displayimage.php?pid=5476
- [S14] Bus América, «Mercedes-Benz LO 1114 - La Favorita - Transp. Del Tejar» (línea 67, fecha propuesta 1978–1979): https://bus-america.com/galeria/displayimage.php?album=831&pid=48262
- [S15] Bus América, «C.E.A.P. - Distancia entre ejes» (LO 1114/517, línea 273, 1978): https://bus-america.com/galeria/displayimage.php?album=247&pid=13863
- [S16] Revista Colectibondi, «Galería con todos los colectivos restaurados hasta la fecha»: https://revistacolectibondi.com.ar/2019/02/03/para-fanaticos-la-galeria-con-todos-los-colectivos-restaurados-hasta-la-fecha-2/


## 7. Taxis porteños: separar modelo base de configuración de servicio

| Modelo | Evidencia de uso como taxi | Decisión |
|---|---|---|
| Ford Falcon | Una tabla oficial de valuación fiscal publicada en el Boletín Oficial de CABA identifica explícitamente Ford Falcon TAXI para años modelo 1977, 1978, 1979 y 1980. [S17] | TAX-003 queda confirmado como configuración de taxi para el período. El modelo base debe usar la variante de carrocería/año correspondiente; no convertir todas las unidades Falcon en taxis. |
| SIAM Di Tella 1500 | De las primeras 14.500 unidades producidas, 3.870 se destinaron a taxis. Fuentes históricas lo sitúan como taxi porteño característico de los años 60 y comienzos de los 70; la producción terminó en 1967. [S18] | TAX-004 se mantiene como taxi histórico/superviviente excepcional, no como taxi común de 1978. La combinación negra/techo amarillo fue reglamentada para CABA en 1966 según la fuente histórica consultada. |
| Renault 12 | Fuentes históricas confirman que el R12 fue usado como taxi y que la marca ofreció una variante más rudimentaria destinada a ese servicio; falta fechar con precisión su incorporación a la flota porteña. [S19] | No crear todavía una fila de taxi nueva ni asignarlo masivamente a 1978. Mantener la carrocería estándar y taxi como configuración pendiente de evidencia fechada. |
| Peugeot 504 | La evidencia consultada sitúa su popularización como taxi más adelante; no prueba una flota común en 1978. [S20] | Mantener TAX-002 como pendiente para 1978; no inferir frecuencia por su popularidad posterior. |
| Fiat 1500 / 125 | No apareció evidencia suficiente que confirme cuál de los dos modelos corresponde al registro TAX-007 ni su presencia como taxi porteño de 1978. | Mantener TAX-007 bloqueado para modelado hasta identificar modelo exacto y foto/registro de unidad. |

La librea negra con techo amarillo identifica el servicio porteño, pero no es una carrocería distinta. Debe implementarse como configuración/material y equipamiento del vehículo base (cartel, taxímetro, interiores y detalles), no como un segundo modelo geométrico salvo que la versión de fábrica tenga diferencias físicas.

### Fuentes

- [S17] Boletín Oficial de la Ciudad de Buenos Aires, tabla de valuación fiscal con Ford Falcon TAXI para años 1977–1985: https://documentosboletinoficial.buenosaires.gob.ar/publico/20160211ax.pdf
- [S18] Centro Argentino de Ingenieros, informe histórico SIAM Di Tella; y Autocosmos, «SIAM Di Tella»: https://www.cai.org.ar/wp-content/uploads/actividades/2018/201801_SIDERURG.pdf ; https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2025/04/25/autos-clasicos-de-argentina-siam-di-tella
- [S19] Clarín, «Renault 12: un clásico que conquistó a las familias argentinas»: https://www.clarin.com/autos/renault-12-clasico-conquisto-familias-argentinas_0_dOf4T9c5M.html
- [S20] Clarín, «Peugeot 504: el auto para la clase alta que supo popularizarse»: https://www.clarin.com/autos/peugeot-504-auto-clase-alta-supo-popularizarse_0_ejCgvACLt.amp.html

## 8. Criterio de cierre

Un caso se cierra solo con: decisión explícita, fuentes citadas, ID canónico, variantes/alias resueltos, índices sincronizados y validación automatizada. Hasta entonces permanece **PENDIENTE**, no se considera un duplicado eliminado.


## 5. Evidencia revisada y decisiones provisionales (23-12-2026)

Esta actualización no modifica el catálogo maestro. Eleva algunos casos desde hipótesis genérica a decisión documental provisional, y deja explícitos los límites:

- **Siambretta:** la historia especializada documenta versiones locales 125 D/LD, 150 LD, 175 TV y 175 AV, además de 150 LI importada, 48 y motofurgones. La 175 AV es una carrocería argentina con rasgos propios; la 150 LI fue importada y no debe confundirse con una fabricación local. [S1]
- **Zanella/Ceccato:** la fuente distingue las Ceccato 100 cc importadas/armadas desde 1957 de la Zanella 125 de desarrollo local, 123,6 cc. La publicidad de febrero de 1961 ofrecía Turismo y Super Sport tanto en 100 como en 125 cc; no usar la ficha de la 125 para completar los registros 100. [S2]
- **Citroën:** la AK400 corresponde al ciclo 1978 y su caja de carga es más alta que la AK anterior. IES Carga es un nombre de 1983 y su carrocería fue modificada; no trasladar ese nombre ni esas dimensiones a 1978. [S3]
- **Estanciera:** Rural y Furgón Utilitario tienen carrocerías distinguibles; el furgón conserva la estructura general, pero elimina las ventanillas laterales traseras y cambia el acceso posterior. Mantener ambos activos separados. [S4]
- **Fiat 770/800:** 770 Coupé fue el modelo inicial de 1965; 800 Coupé y Spider se lanzaron en 1966. El 770 Spider no está respaldado. La cifra de 7.807 unidades publicada para la serie 770/800 no discrimina cantidades por carrocería. [S5]

### Fuentes

- [S1] El Siambrettista, «La Historia de la Siambretta» y «Siambretta 175 AV en Revista Parabrisas»: https://www.elsiambrettista.com.ar/nota/historia-de-la-siambretta ; https://www.elsiambrettista.com.ar/nota/siambretta-175av-revista-parabrisas
- [S2] Archivo de autos, «Zanella 125 Turismo y Super Sport del año 1961»: https://archivodeautos.wordpress.com/2022/08/26/zanella-125-turismo-y-super-sport-del-ano-1961-de-zanella-hnos/
- [S3] Citroën Club Buenos Aires, «Historia Argentina»: https://www.citroclub.com.ar/historia.htm ; Archivo de autos, «IES Carga 1983»: https://archivodeautos.blogspot.com/2019/11/ies-carga-1983.html
- [S4] Uno Cuarenta y Tres Ortúzar, «IKA Estanciera – Servicio IKA – 1965»: https://unocuarentaytresortuzar.blog/2022/08/14/ika-estanciera-servicio-ika-1965/

- [S6] Archivo de autos, «Los diferentes Valiant argentinos»: https://archivodeautos.wordpress.com/2014/12/28/los-diferentes-valiant-argentinos/ ; Clarín, «Valiant, el auto con alas»: https://www.clarin.com/autos/valiant-auto-alas-cautivo-diseno-vanguardia_0_POkIcOk61Y.html
- [S7] Archivo de autos, «Mercedes-Benz L/LK 1514 1978» (fuente: folleto Mercedes-Benz Argentina 1978): https://archivodeautos.wordpress.com/2020/11/11/mercedes-benz-l-lk-1514-1978/ ; Daimler Chrysler Argentina, cronología histórica: https://www.daimlerchrysler.com.ar/argentina.html

- [S9] El Siambrettista, PDF «12 Horas en Motoneta» (lista de marcas/modelos introducidos en el mercado argentino y representantes desde 1956): https://www.elsiambrettista.com.ar/wp-content/uploads/2019/02/1_Horas_en_Motoneta.pdf ; Carburando, «Vespa GS, la moto preferida por Juan Manuel Fangio»: https://www.carburando.com/notas/vespa-gs-la-moto-preferida-por-juan-manuel-fangio ; Museo Piaggio, historia de la Vespa 150: https://www.museopiaggio.it/it/collezioni/1-vespa/10-150-struzzo-vl3t
- [S10] Ministerio de Hacienda y Finanzas, *Información Económica de la Argentina*, n.º 53, septiembre de 1972, sección Ford Motor Argentina: https://cdi.mecon.gob.ar/greenstone/collect/informac/index/assoc/HASH01dc/aeed8f33.dir/doc.pdf ; Camión Argentino, «Ford F-350 Nafta y Diesel (1968–1974)»: https://camionargentino.blogspot.com/2012/06/ford-f-350-nafta-y-diesel-1968-1972.html ; ADEFA, *Anuario 1983*, tabla de producción 1959–1983: https://www.adefa.org.ar/upload/anuarios/anuarios_old/1983.pdf

- [S8] Ministerio de Hacienda y Finanzas, *Argentina en cifras*, n.º 52, agosto de 1972, sección Fiat Concord, pp. 15–18: https://cdi.mecon.gob.ar/greenstone/collect/informac/index/assoc/HASH01dc/8eed4f32.dir/doc.pdf
- [S5] Archivo de autos, «Cupé Fiat 800»: https://archivodeautos.wordpress.com/2015/11/09/cupe-fiat-800/ ; Stellantis Media, «Fiat celebra sus 100 años de historia en el país»: https://www.media.stellantis.com/ar-es/fiat/press/fiat-celebra-sus-100-anos-de-historia-en-el-pais



## 9. Vehículos municipales y recolección de residuos en Buenos Aires (1978)

La documentación histórica del Corralón Municipal de Floresta permite separar tres hechos que no deben confundirse:

1. **Dodge compactadores anaranjados:** la historia oral/barrial sitúa su circulación desde los años sesenta. La misma investigación advierte que durante los años setenta coexistían recorridos municipales y concesionados a la empresa Maipú. También relata que camiones Dodge municipales fueron abandonados durante una nueva tentativa de reprivatización, y que los trabajadores ocuparon el Corralón para sostener la municipalización de su servicio.
2. **Reorganización institucional:** la fuente fecha en agosto de 1977 la ratificación del convenio que creó CEAMSE y la delegación del servicio de limpieza por la ex Municipalidad. Las ordenanzas de 1979 consolidaron el marco de tercerización; la prestación exclusiva de MANLIBA corresponde a partir de los años ochenta.
3. **Compactador Sucken:** la Disposición municipal 166-DTOV-78, fechada el 20-09-1978 y publicada el 16-11-1978, aprobó para su uso un equipo compactador de residuos marca Sucken, fabricado en Argentina por Carlos Manuel Casal. El acto administrativo no identifica el camión portador ni un operador o recorrido.

### Decisión para el inventario y el juego

- No identificar los Dodge municipales como DP-600, DP-800 o Dodge 800 sin documento de chasis/fotografía inequívoca.
- No asumir que los Dodge anaranjados continuaban circulando normalmente en 1978: la investigación describe abandono de unidades durante la década y no fecha su eventual retorno ni identifica vehículos operativos concretos.
- No modelar el compactador Sucken como un camión completo ni asociarlo a un Dodge. Es un equipo carrozador aprobado, independiente del chasis portador.
- Para tráfico activo de 1978, exigir evidencia de unidad operativa y recorrido porteño. Mientras tanto, Dodge compactador queda como candidato de escena estática/depot; Sucken como equipo industrial/compactador documentado pero sin portador identificado.
- No crear un ID nuevo de vehículo hasta identificar el chasis. Si se confirma una combinación, registrar el camión base y el equipo de compactación como componentes/configuración vinculados, no como un modelo genérico ambiguo.

### Fuentes

- Mabel Sampaolo, «El Corralón», investigación de historia barrial de Floresta, reproducida digitalmente: https://studylib.es/doc/3351325/trabajo-de-investigaci%C3%B3n-realizado-por-mabel-sampaolo-sob...
- Asamblea de Floresta, «El Corralón Municipal del barrio de Floresta»: https://www.la-floresta.com.ar/corralon.htm
- Boletín Municipal de la Ciudad de Buenos Aires, 16-11-1978, pág. 39.484, Disposición 166-DTOV-78, aprobación del compactador Sucken: https://boletinoficialpdf.buenosaires.gob.ar/util/imagen.php?idf=1&idn=315037#page=3

**Estado:** investigación documental ampliada; chasis portador, carrocería completa, operador y circulación efectiva en 1978 siguen PENDIENTES.


### Inventario municipal posterior: Dodge DP-800 y Mercedes-Benz 1112 (1996)

La Ordenanza 50.877, publicada el 05-11-1996, identifica dos vehículos compactadores pertenecientes a la Ciudad y donados a la Municipalidad de Colonia, Córdoba: Dodge DP-800 (motor PA6.646.488, chasis 88D00142F, dominio C-888.680) y Mercedes-Benz 1112 (motor 341911-10-000774, chasis 341005-10-008717, dominio C-256.901), además de una caja compactadora. Es evidencia primaria de que esas dos configuraciones formaban parte del patrimonio municipal porteño en 1996, pero queda fuera del corte histórico 1978 y no fecha su adquisición. No permite afirmar que fueran los camiones Dodge de los años sesenta ni que circularan en 1978.

- Boletín Oficial de la Ciudad de Buenos Aires, 05-11-1996, Ordenanza 50.877, pág. 543: https://documentosboletinoficial.buenosaires.gob.ar/publico/19961105.pdf#page=3

**Decisión:** no modificar TRK-008 ni crear un modelo de tráfico 1978 a partir de este documento. Usar números de motor/chasis para buscar legajos y fotografías originales.

