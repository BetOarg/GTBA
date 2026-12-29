# Registro de activos 3D — GTBA / Buenos Aires, década de 1970

**Estado general: PENDIENTE.** Este documento define qué producir y cómo validar los activos. No afirma que existan modelos 3D terminados ni que las referencias fotográficas tengan permiso de reutilización.

## Principios

1. La silueta y los detalles identificatorios de cada modelo deben ser reconocibles.
2. Separar modelo base, variante de año, carrocería y configuración de servicio.
3. Un chasis de colectivo no define por sí solo el vehículo: cada carrocería requiere una variante visual separada.
4. No usar modelos genéricos gratuitos como sustitutos finales de Falcon, Torino, Chevy, LO 1114, etc. Pueden servir para probar escala, cámara, tráfico y rendimiento.
5. No descargar ni integrar modelos, fotografías, logotipos o sonidos sin verificar licencia y derechos de uso comercial.
6. El marco temporal es la década de 1970; cada modelo conserva su cronología y variante documentadas, y también se consideran vehículos anteriores que formaban parte del parque de la época.
7. Priorizar modelado propio en Blender, con referencias históricas y revisión visual.

## Niveles de producción

| Nivel | Uso | Requisitos |
|---|---|---|
| P0 — Jugador | Vehículo que conduce el usuario | Exterior completo, interior, tablero, ruedas, luces, daños básicos, colisiones, física y audio |
| P1 — Tráfico cercano | Vehículos que comparten escena de conducción | Exterior reconocible, ruedas animadas, luces, colisión simplificada y audio por capas |
| P2 — Tráfico lejano | Fondo urbano y densidad | Malla optimizada, materiales simples, animación básica, sin física completa |
| P3 — Estático | Estacionados, patios, depósitos | Silueta y materiales; sin rig de conducción |

## Registro inicial de familias

**Identificadores:** el único origen de los IDs de activos es `Assets/Vehicles/catalog.csv`. Esta tabla se mantiene deliberadamente sin IDs para evitar colisiones y referencias obsoletas; antes de producir, resolver cada familia contra el catálogo maestro.

| Familia / activo | Variantes a investigar | Nivel inicial | Prioridad |
|---|---|---|---|
| Ford Falcon | sedán; Rural; Sprint; detalles de año | P0 | Máxima |
| Peugeot 504 | sedán; taxi; variantes locales | P1 | Alta |
| Fiat 128 | primera serie; Europa; IAVA con año validado | P1 | Alta |
| Mercedes-Benz LO 1114 | chasis y carrocerías argentinas independientes | P1 | Máxima |
| Chevrolet C-60 / Bedford | chasis/motor y carrocería documentados | P2 | Media |
| Mercedes-Benz LO 1112 | unidad veterana y carrocería fechada | P2 | Media |
| Mercedes-Benz LO 911 | unidad veterana y carrocería fechada | P2 | Baja |
| Taxi Peugeot 404 | negro/amarillo; taxímetro y cartel | P1 | Alta |
| Taxi SIAM Di Tella 1500 | configuración veterana | P2 | Baja |
| Mercedes-Benz L 1114 | camión/caja y configuración de ejes | P2 | Alta |
| Ford F-600 / F-700 | cabina, caja, chasis y ejes por variante | P2 | Media |
| Fiat 619 | N1/T1; tractor o rígido según variante | P2 | Media |
| Ford F-100 | Punta de Diamante / La Loba, años por validar | P1 | Media |
| Rastrojero Diesel | pick-up y furgón | P2 | Media |
| Chevrolet C-10 Brava | versiones de época | P2 | Media |
| Chevrolet Chevy | sedán y Coupé como activos separados | P1 | Alta |
| IKA-Renault Torino | 380W, TSX, ZX y sedanes por año | P1 | Alta |
| Dodge | Polara/Coronado/GTX/RT como variantes separadas | P1/P2 | Alta |
| Fiat 600 | E/R/S según año | P2 | Media |
| Renault 12 | variante local de 1978 | P2 | Media |
| Dodge 1500 | variante local de 1978 | P2 | Media |
| Chevrolet 400 | veterano, uso taxi/particular | P2 | Baja |
| Peugeot 404 Pick-up / T4B | distinguir 404 Pick-up y T4B según catálogo | P2 | Media |
| IKA Estanciera / Gladiator | rural, furgón y pick-up según modelo | P2 | Baja |
| Scania L 110 / L 111 | cabina y configuración local | P2 | Media |
| Mercedes-Benz L 608 D | reparto liviano | P2 | Media |
| Fiat 697 / Mercedes-Benz L 1514–1521 | pesados, puerto y larga distancia | P3 | Baja |

La tabla no es un ranking de abundancia histórica. Es una secuencia de producción recomendada para una primera versión y se debe corregir con evidencia.

## Colectivos: separar chasis y carrocería

Crear un activo modular compuesto por:
- Chasis: marca/modelo, batalla, ejes, ruedas, suspensión, posición de motor y transmisión.
- Carrocería: fabricante, año/diseño, frente, luneta, ventanas, puerta, techo, pasarruedas, paragolpes, molduras y cartelera.
- Interior: distribución de asientos, pasamanos, puesto de conducción, tablero y puertas.
- Identidad de línea: colores, número de línea, interno, destino, filetes y tipografía.

### Carrocerías para investigación prioritaria

- El Detalle.
- La Favorita.
- A.L.A.
- La Unión.
- San Juan.
- El Indio.
- D.I.C.
- Otras que surjan de fotografías porteñas fechadas entre 1976 y 1979.

**Regla:** no asignar una carrocería a una línea, interno o chasis sin fuente. Las fotos de Bus América y colecciones de aficionados son referencias de investigación; sus imágenes no se incorporan a los assets sin permiso.

## Ficha obligatoria por activo

Copiar esta plantilla para cada modelo o variante:

### [ID] — [Marca y modelo / variante]

- Estado: PENDIENTE / INVESTIGANDO / BLOCKOUT / MODELADO / TEXTURAS / RIG-FÍSICA / AUDIO / VALIDADO.
- Año/intervalo de producción:
- Año/variante representada:
- Relación temporal con la década: contemporáneo / modelo anterior aún pertinente / fuera de período / pendiente.
- Tipo: automóvil / taxi / colectivo / camión / utilitario / pick-up / otro.
- Chasis:
- Carrocería:
- Dimensiones verificadas (largo, ancho, alto, batalla):
- Referencias visuales: frontal / trasera / lateral / 3/4 / interior.
- Fuente y fecha de cada referencia:
- Detalles confirmados:
- Detalles inferidos:
- Licencia del modelo:
- Licencia de texturas:
- Licencia de audio:
- Uso comercial permitido: sí / no / pendiente.
- Blender source:
- Unreal asset:
- LODs:
- Colisión:
- Física:
- Audio:
- Revisión histórica:
- Revisión técnica:
- Observaciones:

## Reglas de modelado y optimización

- Unidades métricas en Blender; aplicar transformaciones y documentar escala.
- Origen/pivote coherente: centro del eje delantero o punto técnico definido por familia.
- Ruedas, dirección, puertas y partes móviles como objetos separados cuando sean funcionales.
- Colisiones simples y estables; no usar la malla visual como colisión compleja de tráfico.
- Materiales PBR económicos, texturas compartidas y atlas cuando sea posible.
- LOD0/LOD1/LOD2 para vehículos visibles; impostor o malla muy reducida para tráfico distante.
- Instanciar piezas repetidas y compartir materiales sin borrar diferencias de modelo.
- Guardar fuente editable .blend y exportaciones versionadas; nunca conservar solo FBX/GLB final.
- No simular deformación compleja ni física completa en cada vehículo de tráfico.
- El vehículo del jugador sí tendrá física, suspensión, dirección, transmisión, frenos y audio específicos.

## Primer lote de producción

1. Ford Falcon P0 (jugador).
2. Mercedes-Benz LO 1114 + una carrocería porteña documentada P1.
3. Peugeot 504 configurado como particular y como taxi, compartiendo geometría base solo donde la variante lo permita.
4. Fiat 128 P1.
5. Chevrolet Chevy Coupé P1.
6. Camión Mercedes-Benz L 1114 P2.
7. Ford F-100 P2.

La primera escena de prueba será un tramo compacto de Palermo/Libertador con un Falcon conducible, tráfico mixto, una parada de colectivo y taxi. No producir la flota completa antes de validar importación, física, IA y rendimiento en el hardware objetivo.

## Fuentes para investigación visual

- Bus América — archivo de carrocerías argentinas y fichas de chasis/carrocería: https://bus-america.com/galeria/
- Bus América — ejemplo LO 1114 carrocería San Juan, con ficha de chasis y carrocería: https://bus-america.com/galeria/displayimage.php?pid=20428
- Bus América — postal de Retiro con varias líneas y carrocerías en década de 1970: https://bus-america.com/galeria/displayimage.php?album=279&pid=34372
- Jupa Colectivos — fotos del recuerdo con identificación de chasis, carrocería y año: https://jupacolectivos.blogspot.com/2011/12/fotos-de-colectivos-del-recuerdo.html
- Revista Colectibondi — galería de colectivos restaurados y carrocerías: https://revistacolectibondi.com.ar/2019/02/03/para-fanaticos-la-galeria-con-todos-los-colectivos-restaurados-hasta-la-fecha-2/
- ADEFA — Anuario de la Industria Automotriz 1978: https://adefa.org.ar/upload/anuarios/anuarios_old/1978.pdf

### Recursos 3D genéricos para pruebas técnicas (no son vehículos históricos GTBA)

- Kenney Car Kit (CC0; útil para probar importación, materiales, colisiones y tráfico genérico): https://kenney.nl/assets/car-kit
- Kenney Vehicle Kit (CC0; verificar paquete y contenido en la ficha oficial): https://kenney.nl/assets/vehicle-kit
- Low Poly Vehicles Pack (uso comercial permitido según ficha del autor; no redistribuir el paquete): https://reodesuxz.itch.io/low-poly-vehicles-pack

No usar estos packs para representar Falcon, Chevy, Torino, colectivos argentinos ni camiones históricos. Sirven únicamente como prototipos temporales. Para el juego final, modelado propio o activos con licencia compatible y correspondencia histórica demostrable.

## Investigación complementaria de flota especial

Consultar [Investigación de vehículos de emergencia](investigacion-vehiculos-emergencia.md). La evidencia disponible confirma antecedentes de Falcon patrullero en Buenos Aires, Rambler Cross Country ambulancia en Argentina y autobombas MAN-Metz en el entorno metropolitano; no confirma por sí sola las variantes exactas en servicio durante toda la década de 1970.

## Criterios de aceptación de un activo

- Variante y año aprobados por evidencia.
- Silueta, proporciones y rasgos distintivos reconocibles.
- Dimensiones contrastadas con al menos una fuente fiable.
- Referencias visuales registradas y uso permitido.
- Archivo fuente editable conservado.
- Importación Unreal comprobada.
- Escala, pivote, ruedas, colisiones y LOD verificados.
- Presupuesto de polígonos/texturas adecuado a distancia de cámara.
- Sin marcas, fotografías, sonidos o diseños protegidos reutilizados sin permiso.


---

## Registro maestro de vehículos reservados para etapas posteriores

**Regla de alcance:** esta sección conserva todos los modelos y variantes aportados para el proyecto, aunque no estén en el primer lote de producción. Que un vehículo figure aquí significa que no se pierde del plan; no significa que ya esté modelado, que su presencia exacta en Buenos Aires durante toda la década de 1970 esté probada ni que deba aparecer con alta frecuencia.

**Estados de evidencia:**
- **Candidato de la década de 1970:** compatible con el período, variante local aún por cerrar.
- **Veterano a documentar:** modelo anterior; requiere prueba de circulación en 1978.
- **Servicio especial:** patrullero, ambulancia o bomberos; requiere referencias de flota, decoración y equipamiento.
- **Validación pendiente:** año, denominación, variante o presencia local por confirmar.
- Todos los activos comienzan en **PENDIENTE**; ningún activo de esta lista se considera producido.

### A. Automóviles particulares, deportivos y veteranos

| ID | Vehículo / familia | Variantes que se preservan | Tratamiento / etapa |
|---|---|---|---|
| RES-CAR-001 | Ford Falcon | sedán, Rural, Sprint | Candidato 1978; Falcon sedán es prioridad de jugador |
| RES-CAR-002 | Chevrolet 400 | sedán | Veterano a documentar |
| RES-CAR-003 | Chevrolet Chevy | sedán, Coupé | Candidato; Coupé separada |
| RES-CAR-004 | IKA-Renault Torino | 380, TS, GS, Grand Routier; sedán y coupé | Validar variante y año |
| RES-CAR-005 | Dodge grandes | Polara, Coronado, GTX, RT | Separar sedanes y coupés |
| RES-CAR-006 | Dodge 1500 | sedán; Rural si corresponde al año | Candidato 1978; validar rediseño local |
| RES-CAR-007 | Fiat 600 | E, R, S | Variantes por año |
| RES-CAR-008 | Fiat 128 | primera serie, Europa, IAVA TV/Europa | Separar variantes por año |
| RES-CAR-009 | Fiat 1500 | sedán | Candidato/veterano según variante |
| RES-CAR-010 | Fiat 1600 | sedán | Validar año y presencia |
| RES-CAR-011 | Fiat 125 | sedán | Candidato |
| RES-CAR-012 | Fiat 1100 | sedán | Veterano a documentar |
| RES-CAR-013 | Renault 12 | sedán | Candidato 1978 |
| RES-CAR-014 | Renault 4 | 4L, 4S | Validar variantes argentinas |
| RES-CAR-015 | Renault 6 | sedán | Validar presencia local |
| RES-CAR-016 | Peugeot 404 | sedán | Particular y taxi; separar configuración taxi |
| RES-CAR-017 | Peugeot 504 | sedán | Particular y taxi; prioridad alta |
| RES-CAR-018 | Peugeot 403 | sedán | Veterano a documentar |
| RES-CAR-019 | Citroën | 2CV, 3CV, Ami 8, Méhari | Separar carrocerías y variantes locales |
| RES-CAR-020 | Opel K-180 | sedán | Candidato 1978 |
| RES-CAR-021 | Valiant | II, III, IV | Veteranos a documentar |
| RES-CAR-022 | Ford Taunus | L, GXL, GT | Validar facelift/año; no incluir SP como 1978 |
| RES-CAR-023 | Ford Fairlane | sedán | Candidato de frecuencia baja |
| RES-CAR-024 | Fiat 133 | sedán | Candidato 1978 |
| RES-CAR-025 | SIAM Di Tella 1500 | sedán | Veterano; taxi potencial con evidencia |
| RES-CAR-026 | Siam Argenta | sedán | Veterano superviviente; no novedad 1978 |

### B. Taxis

| ID | Vehículo / familia | Configuración reservada | Tratamiento / etapa |
|---|---|---|---|
| RES-TAX-001 | Peugeot 404 | taxi negro con techo amarillo | Prioridad alta; validar presencia |
| RES-TAX-002 | Peugeot 504 | taxi negro con techo amarillo | Prioridad alta |
| RES-TAX-003 | Ford Falcon | taxi negro con techo amarillo | Configuración independiente del Falcon particular |
| RES-TAX-004 | SIAM Di Tella 1500 | taxi veterano | Frecuencia baja y evidencia |
| RES-TAX-005 | Chevrolet 400 | taxi veterano | Evidencia pendiente |
| RES-TAX-006 | Dodge 1500 | taxi | Evidencia pendiente |
| RES-TAX-007 | Fiat 1500 / Fiat 125 | taxi | Evidencia pendiente |

Todo taxi debe tener una variante de servicio: taxímetro, cartel, accesorios interiores y señalización de época. No reutilizar automáticamente un único set de accesorios para todos los modelos.

### C. Colectivos, chasis y carrocerías

| ID | Chasis / familia | Carrocerías y variantes a investigar | Tratamiento / etapa |
|---|---|---|---|
| RES-BUS-001 | Mercedes-Benz LO 1114 | El Detalle, La Favorita, A.L.A., La Unión, San Juan, El Indio, D.I.C. y otras documentadas | Prioridad máxima; cada carrocería es variante separada |
| RES-BUS-002 | Mercedes-Benz LO 1112 | Carrocerías de época por identificar | Veterano a documentar |
| RES-BUS-003 | Mercedes-Benz LO 911 | Carrocerías de época por identificar | Veterano a documentar |
| RES-BUS-004 | Chevrolet C-60 / Bedford | Carrocerías argentinas por identificar | Validar denominación y supervivencia |
| RES-BUS-005 | Ford B-600 / F-600 | Carrocerías argentinas por identificar | Validar unidades y año |
| RES-BUS-006 | Otros chasis antiguos de colectivo | Bedford y otros solo con fotografía fechada | Reserva de investigación |

No se da por confirmada ninguna combinación chasis/carrocería/línea/interno sin fuente visual o documental que la sostenga.

### D. Camiones, reparto, puerto y larga distancia

| ID | Vehículo / familia | Variantes reservadas | Tratamiento / etapa |
|---|---|---|---|
| RES-TRK-001 | Mercedes-Benz L 1114 | caja, playo, volcador y configuraciones verificadas | Candidato 1978 |
| RES-TRK-002 | Mercedes-Benz L 911 | camión de trabajo | Veterano a documentar |
| RES-TRK-003 | Mercedes-Benz L 608 D | frontal liviano, carrocerías de reparto | Confirmar variante local |
| RES-TRK-004 | Mercedes-Benz L 1514 / L 1517 / L 1521 | pesados, rígidos y tractores según versión | Validar año/variante |
| RES-TRK-005 | Ford F-600 | caja, volcador, auxilio | Candidato |
| RES-TRK-006 | Ford F-700 / F-7000 | caja y carga | Validar nomenclatura local |
| RES-TRK-007 | Chevrolet C-60 / C-70 | caja y carga | Validar variante |
| RES-TRK-008 | Dodge DP-600 / DP-800 | caja y carga | Validar año/variante |
| RES-TRK-009 | Bedford J6 | camión de trabajo | Veterano a documentar |
| RES-TRK-010 | Fiat 619 | N1, T1; rígido y tractor según configuración | Validar nomenclatura y año |
| RES-TRK-011 | Fiat 697 | pesado | Validar variante local |
| RES-TRK-012 | Scania L 110 / L 111 | cabina trompuda, rígido/tractor | L 111 desde 1976; variante exacta pendiente |
| RES-TRK-013 | Deutz A-110 / A-130 | camiones de trabajo | Validar modelo y presencia local |
| RES-TRK-014 | Mack | importados veteranos | Solo con evidencia |
| RES-TRK-015 | Leyland | importados veteranos | Solo con evidencia |
| RES-TRK-016 | International | importados veteranos | Solo con evidencia |

### E. Pick-ups, rurales y utilitarios

| ID | Vehículo / familia | Variantes reservadas | Tratamiento / etapa |
|---|---|---|---|
| RES-UTL-001 | Ford F-100 | Punta de Diamante; La Loba | Separar generaciones |
| RES-UTL-002 | Chevrolet C-10 Brava | pick-up | Candidato; variante local |
| RES-UTL-003 | Dodge D-100 / D-200 | pick-up | Validar año y presencia |
| RES-UTL-004 | IME Rastrojero Diesel | pick-up y furgón | Separar carrocerías |
| RES-UTL-005 | IKA Estanciera | rural/utilitario | Candidato/veterano |
| RES-UTL-006 | IKA Gladiator | pick-up | Candidato/veterano |
| RES-UTL-007 | Citroën 3CV AK | furgón de carga | Confirmar denominación y variante |
| RES-UTL-008 | Peugeot 404 Pick-up (la T4B es un modelo distinto: catálogo UTL-032) | pick-up | Validar año y carrocería |
| RES-UTL-009 | SIAM Argenta | utilitario/sedán de uso de trabajo si se documenta | Veterano |
| RES-UTL-010 | IES Carga | No producir como vehículo de 1978 | Excluido temporalmente: posterior a 1978 |

### F. Vehículos de emergencia y servicios públicos — nuevos activos solicitados

| ID | Vehículo / familia | Configuración reservada | Estado histórico |
|---|---|---|---|
| RES-EMG-001 | Ford Falcon patrullero | Sedán de Policía; pintura, escudos, balizas/sirena y accesorios de época | **Servicio especial; variante y organismo porteño/provincial por documentar** |
| RES-EMG-002 | Rambler Classic Cross Country ambulancia | Rural adaptada; camilla, división interior, identificación sanitaria, luces y sirena de época | **Servicio especial; candidato documentado en Argentina, confirmar unidad y decoración** |
| RES-EMG-003 | MAN autobomba | Camión MAN con cabina, carrozado de bomberos, bomba, tanque, mangueras, escaleras/equipos según unidad | **Servicio especial; modelo, carrocería y cuerpo de bomberos de Buenos Aires 1978 pendientes** |
| RES-EMG-004 | Vehículo de apoyo de bomberos | Camioneta o unidad de rescate, solo si se encuentra evidencia local fechada | Reserva |
| RES-EMG-005 | Ambulancia adicional | Estanciera, Rambler u otro modelo según archivos fotográficos locales | Reserva |
| RES-EMG-006 | Patrullero adicional | Otros modelos de flota policial de la época | Reserva |

#### Requisitos particulares de los vehículos de emergencia

**Falcon patrullero**
- No crear una decoración policial genérica y presentarla como histórica.
- Investigar si corresponde Policía Federal, Policía de la Provincia de Buenos Aires u otra fuerza; sus identificaciones no son intercambiables.
- Registrar escudos, tipografía, número de móvil, colores, balizas, sirena, antenas y equipamiento interior.
- El modelo base comparte geometría con el Falcon civil solo donde la variante de año coincida.

**Rambler Cross Country ambulancia**
- La base debe ser una Rambler Cross Country argentina de generación y año identificados; no mezclar las líneas de 1962, 1963 y 1965.
- La conversión ambulancia será un asset de servicio separado: pintura, cruz/identificación, camilla, interior y señalización.
- Hay documentación histórica que describe Rambler Cross Country utilizadas como ambulancias y una unidad comunitaria antes de 1978. Esto acredita el uso en Argentina, pero no prueba por sí solo una unidad concreta de Buenos Aires en 1978.
- Mantenerla como vehículo de emergencia veterano y de baja frecuencia hasta reunir evidencia porteña.

**MAN autobomba**
- Separar el camión base MAN del módulo de carrocería de bomberos.
- Modelar cabina, tanque, bomba, persianas/compartimentos, mangueras, escalera y accesorios según la unidad documentada.
- No fijar todavía un modelo MAN concreto ni una librea de cuartel porteño: la documentación localizada confirma familias MAN con capot en la década de 1970 y unidades de bomberos MAN en Argentina, pero no identifica de forma suficiente una autobomba porteña exacta en servicio en 1978.
- No usar una MAN moderna como referencia directa de diseño para 1978.

### G. Reglas de conservación del catálogo

1. No borrar activos del registro porque no entren en el primer prototipo.
2. Si se descarta una variante, conservarla con estado **EXCLUIDO** y motivo, sin reutilizar su ID.
3. Cada variante física importante recibe un ID propio; una decoración de servicio puede ser una configuración derivada del modelo base.
4. Los vehículos de emergencia no se mezclan con tráfico civil aleatorio: se activan por perfiles de servicio, eventos o presencia estática.
5. El catálogo es una lista de producción escalonada, no una afirmación estadística sobre el parque automotor.
6. Actualizar este registro antes de comenzar una nueva familia de modelado, para evitar pérdidas de requisitos.



### Fuentes adicionales de investigación — emergencias

- Rambler Classic Cross Country 660, ficha y uso como ambulancia/carroza fúnebre en Argentina: https://archivodeautos.blogspot.com/2012/03/rambler-classic-cross-country-660-1967.html
- Historia de Rambler Cross Country y su uso como ambulancia: https://archivodeautos.blogspot.com/2013/10/la-rural-de-rambler.html
- Testimonio histórico local sobre una Rambler Cross Country utilizada como ambulancia comunitaria antes de 1978: https://www.avataresletras.com/marta-mutti/huellas-vivencias.pdf#page=81
- Registro de identificación de camiones MAN y antecedentes de unidades en el cuerpo de Bomberos de la Policía de la Provincia de Buenos Aires; requiere contrastar el modelo exacto y la fecha de cada unidad: https://cidepasoc.wordpress.com/wp-content/uploads/2016/10/automotores-su-identificacion-1928-1997-1c2ba-parte1.pdf#page=71
- Referencia técnica de una autobomba MAN argentina (moderna; útil solo para entender la arquitectura funcional de una autobomba, no como modelo visual de 1978): https://rephip.unr.edu.ar/server/api/core/bitstreams/9c400ee1-fc66-43ec-9ebe-70e0b5d00ef2/content#page=55

**Nota de verificación:** la evidencia disponible respalda el uso argentino de Rambler Cross Country como ambulancia y la existencia de camiones MAN vinculados a cuerpos de bomberos. Todavía no alcanza para fijar la unidad exacta, carrocería, insignias ni cuartel de Buenos Aires en 1978.


## Biblioteca por familias

La biblioteca organizada por familias se encuentra en `Assets/Vehicles/Library/`. Cada índice enumera los IDs existentes y conserva el estado del catálogo. Al iniciar un modelo, crear su carpeta individual con ficha técnica, referencias/licencias, fuente Blender y exportaciones separadas.

Los niveles A/B/C se asignan según función (conducible, tráfico cercano, fondo/estático), no automáticamente por prioridad P0–P3. La aceptación exige verificación histórica, fuente editable, exportación e importación comprobadas y QA de rendimiento.
