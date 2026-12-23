# Contrato de blockout modular — Unreal Engine 5

**Estado:** especificación técnica para preparar el greybox. No representa un relevamiento métrico de Buenos Aires de 1978. Las dimensiones urbanas históricas siguen pendientes de fuentes verificables.

## 1. Objetivo

Definir un contrato común entre módulos de calle, vereda, esquina, edificio y red vial para que el blockout pueda modificarse sin rehacer el sistema de tráfico. El contrato prioriza iteración rápida, colisiones previsibles y bajo costo de renderizado.

## 2. Sistemas de coordenadas y unidades

- Unreal: centímetros; ejes X = avance longitudinal, Y = derecha, Z = arriba.
- Blender: trabajar en metros o centímetros, pero fijar una sola convención por archivo y documentar la escala de exportación.
- Origen local de cada tramo vial: centro del comienzo del tramo sobre el plano de rodadura.
- Orientación local: X sigue el sentido geométrico del tramo; Y define el lado derecho; Z es vertical.
- El grafo de tráfico conserva su propio sentido dirigido. La orientación de una malla no determina por sí sola el sentido legal de circulación.
- Usar una retícula de trabajo configurable. La retícula es una ayuda de modelado, no una afirmación sobre dimensiones históricas.

## 3. Parámetros del blockout

Los siguientes valores deben vivir en una hoja de parámetros del sector o en assets de datos, no dispersos como números mágicos en mallas o blueprints:

| Parámetro | Significado | Estado inicial |
|---|---|---|
| GRID_UNIT | módulo de ajuste del blockout | configurable |
| ROAD_WIDTH | ancho total de calzada del tramo | PENDIENTE |
| LANE_WIDTH | ancho de carril | PENDIENTE |
| SIDEWALK_WIDTH | ancho de vereda | PENDIENTE |
| CURB_HEIGHT | altura de cordón | PENDIENTE |
| CORNER_RADIUS | radio de giro de esquina | PENDIENTE |
| STOP_LINE_OFFSET | separación de línea de detención respecto del nodo | PENDIENTE |
| CROSSWALK_WIDTH | ancho de cruce peatonal | PENDIENTE |
| BUILDING_SETBACK | retiro del frente edilicio | PENDIENTE |

**Regla:** no completar los parámetros PENDIENTE con valores presentados como históricos. Para el primer greybox se podrán introducir valores ARTISTICOS, versionados y claramente etiquetados, una vez que se fije la escala del vehículo de prueba.

## 4. Contrato de sockets y continuidad

Cada módulo vial debe exponer puntos de conexión lógicos:

- `IN`: inicio geométrico del tramo.
- `OUT`: final geométrico del tramo.
- `SIDE_L` y `SIDE_R`: referencias de borde para conectar veredas y módulos laterales.
- `CENTERLINE`: spline o polilínea de referencia visual; no sustituye los carriles dirigidos del grafo.

Criterios:
1. Los módulos conectados comparten posición y orientación de socket dentro de una tolerancia definida por el proyecto.
2. Las uniones no deben crear escalones, huecos ni solapes de colisión.
3. La geometría de la calzada puede ser continua aunque el grafo contenga varios segmentos.
4. Una intersección se modela como pieza/área propia; no se simula cruzando cuatro tramos rectos con colisiones superpuestas.
5. Los movimientos permitidos se declaran en el grafo, no se deducen de la forma visual de la intersección.

## 5. Separación entre representación y circulación

Mantener cuatro capas independientes:

1. **Render:** malla visible de calzada, cordones, pintura y decoración.
2. **Colisión:** proxies simples, sin detalles de pintura ni geometría innecesaria.
3. **Navegación vehicular:** carriles dirigidos, nodos, conexiones y zonas de detención.
4. **Navegación peatonal:** cruces y áreas transitables, inicialmente simplificadas.

Una modificación visual no debe alterar silenciosamente el grafo. Una modificación del grafo debe validarse con los vehículos de prueba.

## 6. Envolventes de vehículos y validación de giros

El Falcon jugador y el colectivo LO 1114 son los dos vehículos de control geométrico:

- Registrar largo, ancho, alto, distancia entre ejes, voladizos y radio de giro cuando se disponga de referencias fiables.
- Mantener dimensiones separadas por nivel de evidencia: VERIFICADO, APROXIMADO o ARTISTICO.
- Generar una envolvente de colisión conservadora y otra envolvente de barrido para ensayar giros.
- Validar entrada, giro, salida, cruce con vereda, detención en semáforo y aproximación a parada.
- No declarar que una esquina admite al LO 1114 solo porque el Falcon pueda recorrerla.

Cuando falten dimensiones verificables, las pruebas sirven para detectar errores del blockout, no para demostrar fidelidad histórica.

## 7. Colisiones

- Calzada: sin colisión compleja cuando no sea necesaria para el jugador.
- Cordones: colisión simple continua, evitando bordes finos que enganchen ruedas.
- Edificios: cajas o convexos simples.
- Mobiliario: colisión solo cuando pueda interferir con conducción o peatones.
- Vegetación decorativa: sin colisión por defecto.
- Intersecciones: evitar que dos proxies coplanares o solapados generen superficies de contacto ambiguas.

## 8. Convenciones de nombres

- Mallas: `SM_Road_Straight_A`, `SM_Sidewalk_Straight_A`, `SM_Intersection_Cross_A`.
- Blueprints: `BP_RoadModule_Base`, `BP_IntersectionModule_Base`.
- Datos: `DA_Sector_Palermo_Blockout`, `DA_RoadProfile_Palermo_Test`.
- Sockets: `IN`, `OUT`, `SIDE_L`, `SIDE_R`.
- Colisión exportada desde Blender: `UCX_<MeshName>_<Index>`.

## 9. Secuencia de construcción

1. Crear un módulo recto de calzada sin dimensiones históricas atribuidas.
2. Crear dos veredas y un módulo de esquina.
3. Montar una intersección de prueba con sockets coincidentes.
4. Añadir proxies de edificios fuera de la envolvente de circulación.
5. Importar el blockout del Falcon y validar la escala.
6. Incorporar una envolvente provisional del LO 1114 y validar el giro.
7. Congelar una revisión del blockout para conectar el grafo vial.
8. Añadir línea de detención, cruce y parada como elementos separados.
9. Ejecutar las pruebas de conducción y registrar fallos antes de decorar.

## 10. Criterios de aceptación

- Convención de ejes y unidades documentada en cada asset de prueba.
- Sockets alineados y continuidad geométrica sin huecos visibles.
- Colisiones separadas de la malla visual y sin enganches evidentes.
- La red vial no depende de la cantidad de módulos visuales.
- Falcon y LO 1114 se prueban con envolventes propias.
- Cada dimensión conserva su nivel de evidencia y fuente.
- No se atribuyen dimensiones históricas a parámetros artísticos.
- No se declara rendimiento ni jugabilidad validada hasta ejecutar Unreal en el hardware objetivo.

## 11. Pendientes bloqueantes para implementación en motor

- Versión exacta de Unreal Engine 5 y toolchain.
- Dimensiones verificables de Falcon y LO 1114 o decisión explícita de blockout artístico.
- Medidas y sentidos del tramo piloto con fuentes/licencias registradas.
- Prueba real de importación Blender → Unreal.
