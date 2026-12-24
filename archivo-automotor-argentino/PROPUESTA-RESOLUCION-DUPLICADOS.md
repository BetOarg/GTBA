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
| CAR-033 | Valiant II, III y IV en una sola fila. | Separar por generación con fechas y diferencias de carrocería; mantener el ID actual para la variante que se documente primero y asignar IDs nuevos a las otras. |
| TRK-004 | Mercedes-Benz L 1514, L 1517 y L 1521 agrupados. | Una fila por modelo/chasis y configuración; no asumir que comparten cabina, motor o ejes. |
| TRK-010 | Fiat 619 N1 y T1 agrupados. | Separar N1/T1 y rígido/tractor solo cuando la fuente confirme denominación y configuración. |
| TRK-024 | Ford F-350 y F-500 agrupados. | Separar por modelo y generación/cabina; validar años y motorizaciones locales. |
| MOT-010 | Vespa 150 y 150 GS agrupadas. | Separar si se confirman diferencias de carrocería, motor o serie; de lo contrario, usar una fila de familia con variantes documentadas, no dos activos geométricos. |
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

## 5. Criterio de cierre

Un caso se cierra solo con: decisión explícita, fuentes citadas, ID canónico, variantes/alias resueltos, índices sincronizados y validación automatizada. Hasta entonces permanece **PENDIENTE**, no se considera un duplicado eliminado.


## 6. Evidencia revisada y decisiones provisionales (23-12-2026)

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
- [S5] Archivo de autos, «Cupé Fiat 800»: https://archivodeautos.wordpress.com/2015/11/09/cupe-fiat-800/ ; Stellantis Media, «Fiat celebra sus 100 años de historia en el país»: https://www.media.stellantis.com/ar-es/fiat/press/fiat-celebra-sus-100-anos-de-historia-en-el-pais

