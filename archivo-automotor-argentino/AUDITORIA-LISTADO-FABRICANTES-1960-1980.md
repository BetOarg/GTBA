# Auditoría del listado de fabricantes y vehículos argentinos (1960–1980)

**Fecha de corte:** 26-12-2026  
**Repositorio:** `BetOarg/GTBA`  
**Rama:** `docs/national-industry-priority`  
**Base auditada antes de esta actualización:** 346 filas de catálogo, 346 IDs únicos.  
**Objetivo:** cotejar el listado de 16 grupos de fabricantes aportado por el usuario con el catálogo y las bibliotecas existentes, distinguir coincidencias de faltantes y registrar denominaciones dudosas sin perder historia.

## Criterios

- El listado recibido es una **lista de candidatos**, no una nómina oficial exhaustiva ni una fuente primaria.
- La ventana principal del Archivo Automotor Argentino es 1970–1979, incorporando modelos anteriores que pueden formar parte del parque de esa década. El extremo 1980 se registra como año de borde o apéndice cuando corresponda.
- Separar fabricación nacional, ensamblaje bajo licencia, desarrollo local, transformación/carrozado y producto importado.
- Un chasis de colectivo no es una carrocería completa. Una plataforma autoportante de ómnibus tampoco debe clasificarse automáticamente como chasis convencional.
- No exigir una prueba de circulación porteña por cada modelo. No afirmar presencia de una unidad concreta sin evidencia.
- No eliminar, fusionar, renumerar ni cambiar IDs. Los registros heredados se conservan; los errores de clasificación se corrigen de forma trazable.
- No crear modelos a partir de una denominación no corroborada. Dejarlos como PENDIENTE hasta obtener una fuente técnica o de época.

## Resultado ejecutivo

El catálogo ya contenía la mayor parte de las familias de automóviles, utilitarios y pick-ups del listado, además de buena parte de los camiones y chasis de colectivos. Los huecos principales no son una ausencia completa de marcas, sino **variantes de carrocería, submodelos industriales, denominaciones comerciales y chasis concretos**.

Dos faltantes sí quedaron incorporados en esta actualización:
- **SIAM Argenta segunda serie**, pick-up de desarrollo local (UTL-040), diferenciada de la primera serie Austin derivada. El ID heredado CAR-038 se conserva y se corrige su clasificación de sedán a pick-up para la primera serie.
- **Mercedes-Benz O 170** (BUS-046), plataforma autoportante de ómnibus fabricada desde 1977, distinta de los LO urbanos y del posterior OH urbano.

El inventario se amplió de 346 a **348 filas y 348 IDs únicos**. Los 346 IDs anteriores siguen presentes; CAR-038 conserva su identificador.

## 1. Ford Motor Argentina

| Elemento del listado | Situación en catálogo | Resultado |
|---|---|---|
| Falcon sedán y Rural | CAR-001/002; Sprint CAR-003; taxi TAX-003; Ranchero UTL-038 | Cubierto en familia; ya existe dossier completo 1962–1979. |
| Fairlane | CAR-035 | Existe; faltan versiones, motores y cronología de acabado. |
| Taunus sedán y Coupé GT/SP | CAR-034 y CAR-102 | Ambos registrados; falta cotejo completo de versiones GT/GXL/Ghia y transición GT SP 1979. |
| F-100 | UTL-001/002 | Dos generaciones/códigos visuales en revisión; ampliar años y motorizaciones. |
| F-150 / F-250 | F-250 incorporada como TRK-041; F-150 fuera de ventana | ADEFA registra F-250 como chasis de camión, con producción acumulada hasta 1978 y anual desde 1979; fuente secundaria sitúa fabricación local hacia 1977. F-150 aparece en ADEFA desde 1981, fuera del corte. |
| F-250 / F-350 / F-500 / F-600 | TRK-041 / TRK-024 / TRK-029 / TRK-005 | Cubiertos; completar generaciones, motores y cabinas. |
| F-700 / F-7000 | TRK-006 | F-700 presentado en 1968; F-7000 aparece en transición 1973 y línea desde 1974. Variantes por cabina y batalla pendientes. |
| Ranchero | UTL-038 | Cubierta, carrocería independiente. |
| B-600 / B-700 / B-7000 | BUS-012 (B-600 resuelto), BUS-033 (B-7000) | B-600 confirmado como chasis de colectivo por ADEFA; B-700 no está corroborado como modelo separado; B-7000 sí está registrado. |

**Pendientes principales:** documentar carrocerías y supervivencia del B-600, confirmar o descartar B-700 como denominación argentina independiente y completar las variantes locales del F-250. F-150 queda fuera de la ventana principal por comenzar producción argentina en 1981.

## 2. General Motors Argentina

| Elemento | Situación | Resultado |
|---|---|---|
| Chevrolet 400, SS y Rally Sport | CAR-004, CAR-104/105; taxi TAX-005 | Cubierto; falta completar acabados y motores por año. |
| Chevy sedán y Serie 2 | CAR-005/006 | Cubierto; ampliar variantes de sedán. |
| Opel K-180 | CAR-032 | Cubierto, incluidas Rally y LX. |
| C-10 Apache / Brava | UTL-003 | Brava registrada; Apache requiere aclarar si se trata de nombre comercial local, sobrenombre de generación o denominación importada. No duplicar sin cotejo. |
| C-20 / C-30 | Sin registro | No corroborados como pick-ups fabricadas localmente en la ventana. Dejar pendientes, no crear filas por analogía con la gama norteamericana. |
| C-50 / C-60 | BUS-039, BUS-011, TRK-007 | Familia cubierta parcialmente; BUS-011 combina Chevrolet/Bedford y debe precisarse por fabricante, modelo y carrocería. |
| Bedford J5 / J6 | TRK-009 solo J6 genérico | J5 falta; J6 necesita serie, motor y años. |
| Bedford J6LZ1 / SB colectivo | Sin ID específico | Pendiente de documentación técnica. No asumir que todo Bedford J6 camión es equivalente al chasis de ómnibus. |

**Pendiente principal:** separar Chevrolet C-50/C-60 y Bedford J5/J6 por identidad de fábrica y uso camión/colectivo. GM cesó producción local en 1978; no extender fabricación nacional más allá del cierre.

## 3. Chrysler Fevre Argentina — Dodge, Fargo y De Soto

| Elemento | Situación | Resultado |
|---|---|---|
| Valiant V-200 / II / III / IV | CAR-033 | Existe como paraguas; falta desglosar generaciones y cambios de carrocería. |
| Polara / Coronado / GTX / RT | CAR-008/009/010/011/103 | Cubiertos; ampliar acabados y años. |
| Dodge 1500 sedán y Rural | CAR-012/013 | Cubiertos; GT-100 documentado. |
| D-100 / D-200 | UTL-004 | Cubiertos como paraguas; separar generaciones y motores. |
| D-400 / DP-400 | TRK-023 | Cubiertos como familia. |
| D-500 / DP-500 | TRK-032 / TRK-028 | Cubiertos parcialmente; DP-500 tiene referencia de cisterna militar de 1978, falta ficha de fábrica. |
| DP-600 / DP-800 | TRK-008 | Cubiertos como paraguas; separar configuraciones. |
| DD-900 / DD-1000 | Sin registro específico | No corroborados todavía con documentación de producción nacional. |
| Chasis de colectivo D-400/DP-400 y D-500/DP-500 | Sin entradas de bus específicas | No crear hasta comprobar que las designaciones se comercializaron como chasis de ómnibus y no solo camiones adaptados. |

**Criterio de marca:** ADEFA y las fuentes históricas pueden agrupar producción de Dodge, Fargo y De Soto. La existencia de una marca comercial no demuestra que cada variante se fabricara en Argentina durante todos los años. Conservar el origen Chrysler y registrar el nombre de venta en la ficha.

## 4. IKA / IKA-Renault / Renault Argentina

| Elemento | Situación | Resultado |
|---|---|---|
| Carabela / Bergantín | CAR-041/042 | Cubiertos; completar versiones y supervivencia. |
| Rambler Classic / Ambassador / Cross Country | CAR-043/044/045 | Cubiertos; generaciones y carrocería rural identificadas. |
| Torino 300/380/TS/GS/ZX | CAR-040/048–059; CAR-007; CAR-060 | Cubiertos con registros por serie; ZX 1979–81 es posterior a la ventana principal en parte de su cronología. |
| Dauphine / Gordini / 850 | CAR-046/047/057 | Cubiertos. |
| Renault 4L / 4S | CAR-023 | Existe como paraguas; falta desglose de acabados. |
| Renault 6 | CAR-024 | Cubierto, incluido GTL 1978. |
| Renault 12 sedán / Break | CAR-022 / CAR-115 | Cubiertos; completar sedán por año. |
| Renault 18 | Sin registro | Modelo de borde 1980; mantener en apéndice 1980+, no como vehículo típico de los setenta. |
| Jeep corto/largo/Carguero | UTL-012/013; TRK-018 | Corto/largo y Carguero están parcialmente cubiertos; aclarar qué significa «Jeep Carguero» frente al camión IKA Carguero. |
| Estanciera / Baqueano / Gladiator | UTL-007/014/015 y UTL-008 | Cubiertos; mantener Rural, furgón y pick-up como carrocerías distintas. |
| Renault 4F | UTL-039 | Cubierto, incluida 4F6. |

## 5. Fiat Concord / Fiat Vehículos Industriales / IAVA

| Elemento | Situación | Resultado |
|---|---|---|
| Fiat 600 / 1100 / 1500 / 1600 / 125 / 128 / 133 | CAR-014/021/018/019/020/015–017/036 | Cubiertos; completar series y cambios anuales. |
| Fiat 1500 Familiar / Coupé | CAR-117 / CAR-095 | Cubiertos. |
| Fiat 1600 Sport / Fiat 125 Sport | CAR-096/097 | Cubiertos; carrocerías fastback independientes. |
| Fiat 125 Familiar | CAR-114 | Cubierto. |
| IAVA TV 1100 / TV 1300 / Europa | CAR-017 y CAR-107–109 | Cubiertos; resolver discrepancia de inicio del TV 1100. |
| 1500 / 1600 / 125 Multicarga | UTL-025/026/027 | Cubiertos. |
| Camiones 619 / 673 / 697 | TRK-010/033/034/011 | Cubiertos, con variantes rígidas y tractoras en parte separadas. |
| 130 AU / 150 NC / 160 NC | Sin registro | No se corroboran con las tablas ADEFA consultadas para 1973/1978. Mantener pendientes; no asumir que son designaciones locales de producción. |
| Chasis 314 / 341 A | BUS-040 solo 341 A | 341 A confirmado; 314 no corroborado. |
| Chasis 319 NA/NB / 391 | BUS-041/042/043 | Ya registrados, aunque no aparecían en el listado original. |
| 130 AU / 160 NC como colectivos | Sin registro | Requieren fuente de fábrica/anuario; no crear por inferencia. |

Los anuarios ADEFA de 1973 y 1978 identifican 619 N1/T1, 697 N/T/B/BN, 673 N/T y chasis de ómnibus 341 A, 319 NA/NB y 391. El catálogo ya recoge la mayor parte de esas denominaciones; no conviene duplicarlas con nombres genéricos.

## 6. Mercedes-Benz Argentina

| Elemento | Situación | Resultado |
|---|---|---|
| L 319 pick-up/furgón | Sin registro | Producción local no confirmada. La pick-up local registrada es la 220 D de transformación/carrocería El Detalle (UTL-031), que no es L 319. |
| L 311 / L 312 | TRK-025 | Cubiertos. |
| L 608 D | TRK-003 | Cubierto; ampliar carrocerías. |
| L 911 / L 1112 / L 1114 | TRK-002/030/001 | Cubiertos. |
| LA 1114 4×4 | TRK-026 | Cubierto. |
| L 1514 / L 1517 / L 1521 | TRK-004 | Registro agrupado; separar versiones en la investigación, no crear mallas hasta cotejar. |
| L 1518 | TRK-027 | Cubierto como modelo 1980. |
| LS 1526 | Sin registro | No corroborado para producción nacional 1960–1980; pendiente. |
| LO 312 / LO 911 / LO 1112 / LO 1114 | BUS-013/010/009/001 | Cubiertos. |
| OC 1214 | BUS-034 | Cubierto; inicio 1979. |
| O 120 / O 140 | BUS-014/015 | Cubiertos. |
| O 170 | BUS-046 | Incorporado en esta actualización; fabricación desde 1977, plataforma autoportante interurbana, motor trasero según ficha técnica secundaria. |
| L 914 / LO 914 | TRK-042 / BUS-047 | Incorporados por separado: L 914 camión mediano desde 1975; LO 914 chasis de colectivo desde 1977. |

**Corrección de alcance:** el O 170 no debe describirse como un chasis urbano delantero equivalente al LO 1114. Es una plataforma autoportante para ómnibus interurbano/excursión. El OH 1419 posterior corresponde a otra familia. La historia institucional de Mercedes-Benz registra el O 170 en 1977 y el OC 1214 en 1979.

## 7. IAME / DINFIA / IME

| Elemento | Situación | Resultado |
|---|---|---|
| Graciela / Graciela W | CAR-064 | Graciela cubierta; W necesita variante/serie exacta. |
| Conosur / S-73 | CAR-113 | Cubierto. |
| Rastrojero primera generación y Caburé | UTL-005/006/018/020 | Familia cubierta; faltan subvariantes P68/P69/P70, doble cabina, caja, furgón y chasis carrozable. |
| Rural / Gauchita | UTL-018/019 | Cubiertas como referencias; verificar producción y diferencias geométricas. |
| Frontalito F-71 | TRK-019 | Cubierto; carrocerías y configuraciones pendientes. |
| F-81 / SM-81 | TRK-021 | Cubiertos; separar evolución, años y sucesión de modelos. |
| M-91 | TRK-021 | Figura en el registro paraguas; su presentación en 1979 debe diferenciarse de fabricación/entregas posteriores. |

## 8. Peugeot — IAFA / SAFRAR

| Elemento | Situación | Resultado |
|---|---|---|
| 403 | CAR-027 | Cubierto; carrocería sedán. |
| 404 sedán | CAR-025 | Cubierto, con 404 S/D/Grand Prix. |
| 404 Rural | Sin registro separado | Falta verificar cronología local y producción; no confundir con rural importada ni con pick-up. |
| 404 Pick-up / T4B | UTL-010/032 | Ambas denominaciones tienen registros; cotejar relación histórica y distinguir carrocería/serie. |
| 504 | CAR-026/039 | Cubierto; línea X, TN, 2.0 y Diesel documentados. |
| 504 pick-up | Fuera del núcleo | La producción local conocida comienza en 1983; dejar en apéndice posterior. |

## 9. Citroën Argentina

| Elemento | Situación | Resultado |
|---|---|---|
| 2CV / 3CV / Ami 8 / Mehari | CAR-028/029/030/031 | Cubiertos; faltan variantes, años y origen de cada carrocería. |
| AZU / AK / AK 400 | UTL-029/009 | Cubiertos; distinguir furgoneta AK temprana, AK 400 regional y posteriores IES. |

## 10. SIAM Di Tella Automotores

| Elemento | Situación | Resultado |
|---|---|---|
| Di Tella 1500 / Magnette / Traveller | CAR-037/087/088/086; TAX-004 | Cubiertos. |
| Argenta primera serie | CAR-038 | Se conserva el ID; corregida su categoría a pick-up ensamblada, derivada de Austin A55/A50. |
| Argenta segunda serie | UTL-040 | Nuevo registro: pick-up de diseño local sobre plataforma Di Tella 1500, 1963–1966. |

La primera Argenta y la segunda no son la misma carrocería. La primera fue ensamblada bajo licencia; la segunda fue un desarrollo argentino. Se documentan dos variantes de caja, abierta y cerrada, para la segunda serie.

## 11. IASF / Auto Union / DKW

| Elemento | Situación | Resultado |
|---|---|---|
| Auto Union 1000 S / Universal / Fissore | CAR-071/073/072/094 | Cubiertos. |
| Furgón / pick-up / microómnibus Auto Union | UTL-023 | Cubierto como familia F-1000/frontal; carrocerías no desglosadas. |
| Jeep DKW | Sin registro específico | Pendiente: verificar si la unidad aludida fue fabricada/ensamblada localmente o importada. No confundir con DKW Munga importado. |

## 12. Borgward Argentina / Dinborg

| Elemento | Situación | Resultado |
|---|---|---|
| Isabella sedán / TS | CAR-076 | Isabella sedán cubierto; TS como acabado pendiente de ficha, no necesariamente nuevo ID. |
| Pick-up frontal B-611 | TRK-022 | Cubierto como camión liviano; completar carrocería y ficha. |

## 13. Deutz Argentina / Magirus-Deutz

| Elemento | Situación | Resultado |
|---|---|---|
| Magirus-Deutz 200 D / 232 D | Sin registros específicos | Pendiente de confirmar modelos, años y fabricación/ensamble argentino. |
| Deutz DD 1000 | Sin registro específico | Pendiente de comprobar denominación y cronología. |
| Magirus-Deutz 200 RS 12 / Deutz 280 RS | Sin registros específicos | Pendiente de documentación de chasis de ómnibus, producción local y relación entre marcas. |
| Deutz A-110/A-130 | TRK-014 | Existe registro de familia, no sustituye a los modelos anteriores sin cotejo. |

## 14. Saab-Scania Argentina

| Elemento | Situación | Resultado |
|---|---|---|
| L 111 | TRK-013 y TRK-039 | Ambos IDs se conservan; posible solapamiento familia/configuración. |
| LS 111 | Sin registro independiente | Pendiente de comprobar si es variante tractora comercializada/fabricada localmente y cómo se distingue del LT 111. |
| LT 111 | TRK-040 | Cubierto. |
| BR 116 | BUS-045 | Cubierto como chasis interurbano desde 1978. |

## 15. Microautos y series cortas (1960–1965)

| Fabricante/modelo | Situación | Resultado |
|---|---|---|
| De Carlo 600 / 700 | CAR-065/066 | Cubiertos; Glamour como versión/acabado pendiente. |
| Isard 300 / 400 / K-700 / Royal T-700 | CAR-067/068/024/069; UTL-024 | Cubiertos. |
| NSU Prinz | CAR-075 | Cubierto; atribución industrial exacta requiere cotejo. |
| NSU Sport Prinz | Sin registro | Pendiente. |
| Autoar rurales/utilitarios | UTL-021/022 | Cubiertos como familia; carrocerías por precisar. |
| Heinkel Kabine | CAR-106 | Cubierto. |
| Studebaker Lark / Transtar | Sin registro | No atribuir a Los Cedros sin prueba. Investigar como línea industrial separada; ADEFA/producción de camionetas registra modelos Studebaker 4E7 y 7E7/8E7, entre otros, durante los sesenta. |
| Goliath Hansa 1100 | CAR-077 | Cubierto. |
| Bambi microcupé / Sporty | CAR-078 / UTL-028 | Cubiertos. |
| Zunder 1500 | Sin registro | Candidato nacional de baja escala; requiere fuente de producción y ficha. |
| Dinarg D-200 | CAR-083 | Cubierto; serie exacta pendiente. |
| YAMA Joseso | Sin registro | Candidato pendiente de prueba de producción y fabricante. |
| Alcre 500 Susana / 700 Luis | CAR-079/080 | Cubiertos como registros de baja escala; producción exacta secundaria. |
| IPAM Leeds anfibio | Sin registro | Mantener como prototipo/serie experimental hasta comprobar unidades fabricadas. |

## 16. Constructores fuera de serie y deportivos nacionales

Andino GTA/GT, Crespi Tulia/Tulietta, Varela Berlinetta y Baufer/GPA no tienen registros específicos en el catálogo actual. Se mantienen como **bloque complementario de investigación**, por su producción corta, conversiones y posible mezcla entre prototipo, auto de competición y vehículo comercial. No se crean IDs hasta determinar fabricante, cantidad, cronología, base mecánica y si existió fabricación en serie.

## 17. Hallazgos transversales y denominaciones a corregir

1. **Ford F-150/F-250:** no añadir como producción nacional sin documentación local. Las series Ford argentinas ya identificadas son F-100, F-350, F-500, F-600, F-700/F-7000 y chasis B-600/B-7000 según época.
2. **Chevrolet C-20/C-30:** no confundir gama norteamericana con fabricación argentina; falta evidencia local.
3. **Bedford J5/J6:** separar camión de chasis de colectivo. BUS-011 no debe conservar indefinidamente la etiqueta combinada Chevrolet C-60/Bedford sin precisión.
4. **Fiat 314, 130 AU, 150 NC, 160 NC:** no aparecen en las tablas ADEFA consultadas para los años examinados; se requiere folleto o anuario que confirme su comercialización nacional.
5. **Mercedes-Benz O 170:** plataforma autoportante de ómnibus interurbano con motor trasero, no equivalente al LO 1114. BUS-046 creado.
6. **Mercedes-Benz L 914 / LO 914:** se incorporan separados como TRK-042 (camión desde 1975) y BUS-047 (chasis colectivo desde 1977).
7. **Ford F-250:** ADEFA lo identifica como chasis de camión nacional; TRK-041 incorporado. F-150 comienza producción argentina en 1981 y queda fuera del núcleo.
8. **Ford B-600:** BUS-012 se resuelve como chasis colectivo, distinto de F-600 camión TRK-005.
9. **Chevrolet 610/614/714/814:** TRK-035–038 se precisan como gama nacional de camiones 1975–1978, distinta de chasis colectivos C-50/C-60.
10. **Renault 18:** año de borde 1980, fuera del parque central de los setenta; reservar apéndice 1980+.
11. **SIAM Argenta:** dos generaciones de carrocería distintas. CAR-038 se conserva y se corrige como primera serie pick-up; UTL-040 representa segunda serie nacional.
12. **Studebaker:** la atribución a Heinkel/Los Cedros no está probada. Investigar como fabricante/línea separada, con ADEFA y producción de pick-ups.
13. **Deutz/Magirus:** no extrapolar la producción de tractores Deutz a camiones u ómnibus Magirus-Deutz. Cada producto necesita su propia evidencia.

## 18. Fuentes documentales de referencia

- ADEFA, *Industria Automotriz Argentina 1967*: producción por empresa y categorías de automóviles, comerciales y chasis de colectivos. https://www.adefa.org.ar/upload/anuarios/anuarios_old/1967.pdf
- ADEFA, *Industria Automotriz Argentina 1973*: tablas de Fiat Concord, chasis para camiones y ómnibus. https://www.adefa.org.ar/upload/anuarios/anuarios_old/1973.pdf
- ADEFA, *Industria Automotriz Argentina 1978*: tablas acumuladas por modelo 1959–1977 y producción anual. https://www.adefa.org.ar/upload/anuarios/anuarios_old/1978.pdf
- Daimler/Mercedes-Benz Argentina, historia industrial: L 311/312, L 1112/1114, L 608 D, L 1517, L 1514, O 120/O 140/O 170, OC 1214 y L 1521. https://www.daimlerchrysler.com.ar/argentina.html
- Centro Argentino de Ingenieros, historia de SIAM Argenta y datos de producción/carga: https://www.cai.org.ar/wp-content/uploads/actividades/2018/201801_SIDERURG.pdf#page=93
- Test del Ayer, prueba contemporánea de SIAM Argenta 1963, revista Parabrisas N.º 36: https://www.testdelayer.com.ar/pruebas/siam-di-tella-argenta-1963.htm
- Archivo de autos, primera serie Argenta y segunda serie nacional: https://archivodeautos.wordpress.com/2014/06/16/argenta-la-camioneta-de-siam/ ; https://archivodeautos.wordpress.com/2018/12/21/siam-argenta-argentina-de-1963/
- Camión Argentino, ficha técnica Mercedes-Benz O 170: https://camionargentino.blogspot.com/2012/01/mercedes-benz-o-170.html
- Fiat/ADEFA, tabla de chasis 619, 697, 673 y ómnibus 341 A/319 NA/319 NB/391: ver anuarios 1973 y 1978 enlazados arriba.
- World Bank, *Automotive Industries in Developing Countries* (1968), tabla de producción por firmas argentinas de 1965: https://documents1.worldbank.org/curated/en/574891468157524619/pdf/EC1620SR0Box360Developing0Countries.pdf#page=92

## 19. Próximas tandas de trabajo

### Prioridad alta — industria nacional de volumen
- Ford F-100 y F-350: generaciones, motores, cabinas y años.
- Chevrolet C-10 Brava/Apache y C-50/C-60/Bedford: separar identidad, chasis y carrocería.
- Chrysler D-100/D-200, D-400/DP-400, D-500/DP-500, DP-600/DP-800: cotejo de nombres y fichas.
- Fiat 619/673/697: completar variantes N/T/B y años.
- Mercedes L/LA/LS 1112/1114, L 1514/1517/1521, L 608 D: separar configuraciones.
- IAME/IME Rastrojero: P68/P69/P70, cabina simple/doble, Rural, F-71, F-81, SM-81 y carrocerías.

### Prioridad media — transporte colectivo
- LO 911/1112/1114 con carrocerías argentinas.
- Bedford J5/J6 y Chevrolet C-50/C-60 como chasis de colectivo.
- Fiat 341 A/319 NA/NB/391.
- Mercedes-Benz O 120/O 140/O 170 y LO 914.
- Scania L111/LS111/LT111 y BR116.

### Prioridad complementaria — series cortas
- Studebaker Lark/Transtar, Zunder 1500, YAMA Joseso, IPAM Leeds, NSU Sport Prinz.
- Andino, Crespi, Varela y Baufer/GPA.

### Pendiente de validación transversal
- Magirus-Deutz y Deutz DD 1000.
- Fiat 314/130 AU/150 NC/160 NC.
- Ford F-150/F-250 y Chevrolet C-20/C-30.
- Renault 18 (apéndice 1980).
- Denominaciones comerciales Fargo/De Soto frente a producción registrada bajo Chrysler/Dodge.

## Control de conservación de esta tanda

- Catálogo anterior: 346 filas / 346 IDs únicos.
- Catálogo actualizado: 348 filas / 348 IDs únicos.
- Los 346 IDs anteriores se conservan; cero IDs eliminados.
- CAR-038 mantiene su ID y se reclasifica de sedán a pick-up de primera serie, con explicación en el índice.
- Nuevos IDs: UTL-040 (Argenta segunda serie) y BUS-046 (Mercedes-Benz O 170).
- No se fusionaron registros ni se modificó `main`.


## 20. Ampliación industrial: Ford, Chevrolet y Mercedes-Benz (26-12-2026)

La revisión de documentación ADEFA y de historia industrial permitió resolver faltantes y corregir clasificaciones:

- **TRK-041 — Ford F-250:** se incorpora como chasis de camión nacional. ADEFA 1983 separa acumulado 1959–1978 y producción anual 1979–1983. La F-150 aparece en la misma tabla desde 1981, por lo que no se incorpora al corte 1960–1980. La fecha de lanzamiento local del F-250 (secundariamente ubicada hacia 1977) y sus variantes requieren cotejo de folletos.
- **TRK-042 — Mercedes-Benz L 914:** camión mediano fabricado en Argentina desde 1975 hasta 1981.
- **BUS-047 — Mercedes-Benz LO 914:** chasis de colectivo fabricado desde 1977; separado del camión L 914 y del ómnibus O 170.
- **BUS-012 — Ford B-600:** se resuelve la ambigüedad heredada B-600/F-600. ADEFA registra 156 unidades en 1966, 113 en 1968 y 12 en 1969. Es un chasis para colectivo; F-600 es un camión distinto (TRK-005).
- **TRK-006 — Ford F-700/F-7000:** cronología ampliada desde el lanzamiento del F-700 en 1968 y transición de denominación 1973–1974.
- **TRK-035–038 — Chevrolet 610/614/714/814:** se documenta la gama argentina 1975–1978 y sus relaciones con C-50/C-60/C-70 y motores Bedford 300/350H. Los chasis C-50/C-60 de colectivo permanecen separados.

**Control de conservación:** 348 filas antes de esta tanda; 351 después. Se agregan TRK-041, TRK-042 y BUS-047. No se elimina ningún ID anterior. BUS-012, TRK-006 y UTL-038 reciben precisión de clasificación/cronología sin cambio de identificador.
