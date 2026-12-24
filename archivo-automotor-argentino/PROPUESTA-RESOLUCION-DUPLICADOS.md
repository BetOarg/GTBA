# Propuesta de resolución de duplicados y registros mezclados

**Estado:** propuesta documental; no modifica ni elimina filas de `Assets/Vehicles/catalog.csv`.
**Regla:** conservar los IDs existentes. No reasignar un ID a otro vehículo. Crear IDs nuevos únicamente cuando se confirme una variante física independiente.

## 1. Solapamientos: decisión recomendada

| Registros | Diagnóstico | Resolución propuesta | Evidencia pendiente |
|---|---|---|---|
| MOT-002 / MOT-009 | Solapamiento amplio de Siambretta 125/150/175; MOT-009 usa denominaciones italianas LI/TV que no están confirmadas como nombres argentinos. | No fusionar todavía. Mantener MOT-002 como familia histórica provisional; reconstruir MOT-009 con denominaciones locales (125 Standard, 125 De Luxe, 175 AV) y decidir si representa modelos con geometría diferenciada. Si no aporta variante propia, convertirlo en alias/notas y retirar su condición de activo separado mediante cambio documentado. | Catálogos SIAM, folletos, avisos y diferencias de carrocería por modelo. |
| MOT-004 / MOT-055 / MOT-056 | MOT-004 es una familia Ceccato/Zanella genérica; MOT-055 y MOT-056 son 100 Turismo y 100 Super Sport de 1961. | No fusionar. Mantener 055 y 056 separados si la carrocería/equipamiento visible difiere; MOT-004 debe quedar como familia de investigación, no tercer modelo modelable hasta identificar versión. | Folletos/avisos completos, fotos de ambos modelos y diferencias de tanque, asiento, guardabarros y escape. |
| UTL-030 / UTL-036 | Motocarga genérica frente a Z-Carga 175 documentada en lista de precios de 1971. | Mantener UTL-036 como modelo específico. UTL-030 queda como familia no modelable hasta identificar nombre comercial, número de ruedas y caja; no contarlo como segundo modelo confirmado. | Catálogo Zanella, fotografías y documentación de carrocería. |
| UTL-007 / UTL-015 | Ambos refieren a Estanciera; UTL-015 identifica el furgón utilitario. | Mantener ambos: UTL-007 debe quedar restringido a rural/pasajeros y UTL-015 a furgón panel. Son carrocerías distintas. | Fotografías de cada carrocería y evidencia de supervivencia en Buenos Aires en 1978. |
| UTL-009 / UTL-029 | UTL-009 identifica Citroën 3CV AK400; UTL-029 agrupa AZU, AK y AK400. | No fusionar a ciegas. Desglosar UTL-029 por AZU/AK según año y dejar UTL-009 para AK400 únicamente, si se confirma que es una carrocería/año distinto. | Catálogos Citroën Argentina, dimensiones y cambios de carrocería. |
| CAR-098/099 / CAR-100/101 | Fiat 800 Coupé/Spider y Fiat 770 Coupé/Spider: posible cambio de denominación 770→800, con Coupé y Spider como carrocerías diferentes. | Mantener Coupé y Spider separadas. No mantener cuatro IDs de modelo si se demuestra que 770 y 800 son el mismo diseño renombrado sin cambio geométrico; en ese caso conservar un ID por carrocería y registrar 770 como denominación anterior/variante cronológica. | Cronología de lanzamiento, catálogos de fábrica y comparación de paneles/frente/cola por año. |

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
