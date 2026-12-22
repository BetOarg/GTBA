# Registro de activos 3D — GTBA / Buenos Aires 1978

**Estado general: PENDIENTE.** Este documento define qué producir y cómo validar los activos. No afirma que existan modelos 3D terminados ni que las referencias fotográficas tengan permiso de reutilización.

## Principios

1. La silueta y los detalles identificatorios de cada modelo deben ser reconocibles.
2. Separar modelo base, variante de año, carrocería y configuración de servicio.
3. Un chasis de colectivo no define por sí solo el vehículo: cada carrocería requiere una variante visual separada.
4. No usar modelos genéricos gratuitos como sustitutos finales de Falcon, Torino, Chevy, LO 1114, etc. Pueden servir para probar escala, cámara, tráfico y rendimiento.
5. No descargar ni integrar modelos, fotografías, logotipos o sonidos sin verificar licencia y derechos de uso comercial.
6. El año de referencia es 1978; modelos antiguos solo como vehículos veteranos supervivientes.
7. Priorizar modelado propio en Blender, con referencias históricas y revisión visual.

## Niveles de producción

| Nivel | Uso | Requisitos |
|---|---|---|
| P0 — Jugador | Vehículo que conduce el usuario | Exterior completo, interior, tablero, ruedas, luces, daños básicos, colisiones, física y audio |
| P1 — Tráfico cercano | Vehículos que comparten escena de conducción | Exterior reconocible, ruedas animadas, luces, colisión simplificada y audio por capas |
| P2 — Tráfico lejano | Fondo urbano y densidad | Malla optimizada, materiales simples, animación básica, sin física completa |
| P3 — Estático | Estacionados, patios, depósitos | Silueta y materiales; sin rig de conducción |

## Registro inicial de familias

Las filas son unidades de trabajo. Cada una debe convertirse en una ficha individual con año, variante, referencia, licencia y estado.

| ID | Familia / activo | Variantes a investigar | Nivel inicial | Prioridad |
|---|---|---|---|---|
| CAR-001 | Ford Falcon | sedán; Rural; Sprint; detalles de año | P0 | Máxima |
| CAR-002 | Peugeot 504 | sedán; taxi; variantes locales | P1 | Alta |
| CAR-003 | Fiat 128 | primera serie; Europa; IAVA con año validado | P1 | Alta |
| BUS-001 | Mercedes-Benz LO 1114 | chasis y carrocerías argentinas independientes | P1 | Máxima |
| BUS-002 | Chevrolet C-60 Bedford | chasis/motor y carrocería documentados | P2 | Media |
| BUS-003 | Mercedes-Benz LO 1112 | unidad veterana y carrocería fechada | P2 | Media |
| BUS-004 | Mercedes-Benz LO 911 | unidad veterana y carrocería fechada | P2 | Baja |
| TAX-001 | Taxi porteño | Peugeot 404; negro/amarillo; taxímetro y cartel | P1 | Alta |
| TAX-002 | Taxi veterano | SIAM Di Tella 1500 | P2 | Baja |
| TRK-001 | Mercedes-Benz L 1114 | camión/caja y configuración de ejes | P2 | Alta |
| TRK-002 | Ford F-600 / F-700 | cabina, caja, chasis y ejes | P2 | Media |
| TRK-003 | Fiat 619 | N1/T1; tractor o rígido según variante | P2 | Media |
| UTL-001 | Ford F-100 | Punta de Diamante / La Loba, años por validar | P1 | Media |
| UTL-002 | Rastrojero Diesel | pick-up y furgón | P2 | Media |
| UTL-003 | Chevrolet C-10 Brava | versiones de época | P2 | Media |
| CAR-003 | Chevrolet Chevy | sedán y Coupé como activos separados | P1 | Alta |
| CAR-004 | Torino | sedán y coupé; 380/TS/GS/Grand Routier según año | P1 | Alta |
| CAR-005 | Dodge | Polara/Coronado/GTX/RT como variantes separadas | P1/P2 | Alta |
| CAR-006 | Fiat 600 | E/R/S según año | P2 | Media |
| CAR-007 | Renault 12 | variante local de 1978 | P2 | Media |
| CAR-008 | Dodge 1500 | variante local de 1978 | P2 | Media |
| CAR-009 | Chevrolet 400 | veterano, uso taxi/particular | P2 | Baja |
| UTL-004 | Peugeot 404 Pick-up T4B | caja y detalles locales | P2 | Media |
| UTL-005 | IKA Estanciera / Gladiator | rural, furgón y pick-up según modelo | P2 | Baja |
| TRK-004 | Scania L 110 / L 111 | trompudo; cabina y configuración local | P2 | Media |
| TRK-005 | Mercedes-Benz L 608 D | reparto liviano | P2 | Media |
| TRK-006 | Fiat 697 / MB L 1514-1521 | pesado, puerto y larga distancia | P3 | Baja |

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
- Estado de circulación en 1978: contemporáneo / veterano superviviente / no válido.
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
