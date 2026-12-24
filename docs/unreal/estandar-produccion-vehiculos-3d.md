# Estándar de producción 3D de vehículos — GTBA

**Estado:** estándar de trabajo aprobado para la biblioteca. No acredita que se haya construido ningún vehículo nuevo.

## 1. Principio de producción

Cada vehículo histórico se construye primero como **maestro editable y detallado** en Blender. El juego recibe derivados optimizados. No se sacrifica el archivo maestro para cumplir límites de rendimiento en tiempo real.

El objetivo visual es reproducir una unidad histórica concreta, no una mezcla de piezas de varios años. Cuando no exista evidencia suficiente, la decisión se marca como pendiente o hipótesis y no se disfraza de certeza.

## 2. Primera tanda prioritaria

| Orden | ID | Variante | Resultado objetivo |
|---:|---|---|---|
| 1 | CAR-006 | Chevrolet Chevy Coupé Serie 2 Opus 78 | Maestro detallado; primer patrón de calidad |
| 2 | CAR-010 | Dodge GTX Coupé V8 318, 1978 | Maestro detallado |
| 3 | CAR-007 | IKA-Renault Torino TSX Coupé, 1978 | Maestro detallado |
| 4 | CAR-003 | Ford Falcon Sprint, modelo 1973 | Maestro detallado |

El Dodge 1500 no integra esta primera tanda. Los proxies y el concepto Ford Falcon Standard existentes se mantienen como material técnico anterior, no como sustitutos de las variantes prioritarias.

## 3. Expediente obligatorio antes del modelado final

Cada modelo debe tener:

- Identificación de fabricante, modelo, variante, año-modelo y carrocería.
- Unidad patrón elegida; si no hay unidad preservada, explicar qué fuentes se combinan.
- Vistas frontal, trasera, ambos laterales, 3/4 delantero y trasero.
- Vistas interiores: tablero completo, instrumental, volante, consola, asientos delanteros y traseros, paneles de puerta, techo y piso cuando haya referencias.
- Vano motor, motor, transmisión y trenes cuando existan referencias fiables.
- Cotas principales: largo, ancho de carrocería, ancho total, alto, batalla, trochas, voladizos, diámetro de rueda y medidas de neumáticos.
- Para cada cota: documento, página, variante a la que corresponde, fecha, unidad, método y margen de error.
- Registro de procedencia y derechos de uso de cada fotografía, plano, manual o folleto.

No se requiere que cada vista provenga de la misma fotografía o fuente, pero sí que la combinación sea compatible con la misma variante. No usar una imagen de un modelo posterior para completar detalles de una versión anterior sin marcar la inferencia.

## 4. Criterio de dimensiones

Orden de preferencia:

1. Manual, plano o folleto técnico original del fabricante correspondiente a la variante.
2. Ficha técnica contemporánea de fuente reconocida, con identificación inequívoca de versión.
3. Medición documentada de una unidad preservada y verificable.
4. Fuente secundaria consistente, señalada como tal.
5. Estimación proporcional a partir de imágenes, solo para blockout y con margen de error declarado.

Las cotas de una carrocería no deben confundirse con las dimensiones totales incluyendo espejos, paragolpes o accesorios. Registrar las discrepancias; no promediar valores incompatibles sin explicación.

## 5. Despiece mínimo del maestro

### Exterior

- Carrocería principal y paneles.
- Capó, baúl, puertas, tapas y portezuelas.
- Parrilla, emblemas físicos, molduras y paragolpes.
- Ópticas principales, auxiliares, giros, posición, cola, freno y reversa.
- Parabrisas, luneta, ventanillas, marcos, burletes y mecanismos visibles.
- Espejos, manijas, limpiaparabrisas, antenas y accesorios de la unidad patrón.
- Llantas, tazas, neumáticos y válvulas visibles.

### Interior

- Tablero y consola específicos de la variante.
- Instrumental con disposición, escalas y tipografía basadas en referencias.
- Volante, columna, palanca, pedales y controles.
- Butacas delanteras, asiento trasero, apoyacabezas si corresponde.
- Paneles de puerta, manijas, levantavidrios y apoyabrazos.
- Tapizados, techo, alfombras y terminaciones visibles.
- Cinturones y otros elementos de seguridad solo según la época y evidencia.

### Mecánica visible

- Motor y accesorios del vano.
- Caja de cambios y túnel.
- Cardán, diferencial y escape.
- Suspensión delantera y trasera.
- Dirección, frenos y ruedas.
- Chasis o estructura inferior cuando sea visible en una inspección o animación.

El detalle interno no visible en gameplay puede simplificarse en los derivados, pero el maestro debe permitir inspección visual razonable del vehículo completo.

## 6. Geometría y acabado

- La silueta, proporciones, líneas de panel y superficies de chapa son prioritarias.
- Evitar planos duros en guardabarros, techo y capó cuando la superficie original sea continua.
- Modelar espesores donde se vean: bordes de puertas, guardabarros, marcos, paragolpes y paneles.
- Separar componentes que abren, giran, reciben materiales distintos o deben reemplazarse.
- Mantener topología limpia, normales coherentes y geometría sin intersecciones accidentales visibles.
- No inventar huecos, molduras, nervaduras, emblemas ni accesorios para “embellecer” una variante.

## 7. Convenciones Blender

- Unidades métricas; documentar escala de escena.
- Blender local: +X longitudinal hacia el frente, +Y transversal hacia la izquierda, +Z arriba.
- Origen raíz en el centro del eje trasero y plano del suelo.
- Pivote de cada rueda en su centro de rotación.
- Nombres legibles con prefijo de familia/función y lado/posición.
- Colecciones separadas para carrocería, interior, mecánica, ruedas, luces, cristales y colisiones.
- Aplicar transformaciones antes de exportar.
- El preset de ejes para Unreal se versiona y prueba con una pieza de calibración; no corregir errores mediante escalas manuales no documentadas.

## 8. Materiales y derechos

Materiales base separados: pintura, metal pintado, cromado, vidrio, goma, plástico, vinilo, tela, cuero y superficies del vano motor. Los valores de color y brillo deben apoyarse en referencias; si no, son decisiones artísticas registradas.

No extraer fotos de terceros para texturas, ni copiar planos, escaneos, logotipos o manuales protegidos dentro de los activos sin permiso. La referencia puede enlazarse para consulta sin redistribuir su contenido. La licencia del modelo original creado por el proyecto debe registrarse por separado de la licencia de sus referencias.

## 9. Preparación para animación y juego

- Ruedas separadas con pivotes individuales.
- Dirección delantera y volante preparados para animación.
- Luces separadas por función.
- Puertas, capó y baúl separados si se prevé interacción.
- Puntos de anclaje para cámara, audio y efectos.
- Colisión de carrocería simple y colisiones de ruedas separadas si el sistema lo requiere.
- La geometría del motor, caja y suspensión no se usa como colisión compleja.
- La simulación de conducción en Unreal se resuelve con física simplificada y componentes adecuados; no se simula cada pieza mecánica real.

## 10. Derivados para Unreal

- Maestro detallado en Blender.
- LOD0 para proximidad, LOD1 y LOD2 para distancias medias/lejos; umbrales definidos por pruebas.
- Reducción de interior y detalles no visibles en LOD lejanos.
- Materiales compartidos cuando no afecten la identidad histórica.
- Colisiones simples separadas.
- Exportación con escala, orientación, pivotes, nombres y materiales revisados.
- Importación comprobada en la versión de Unreal realmente instalada.
- No activar Nanite ni Lumen por defecto para vehículos; medir antes de adoptar.
- No fijar presupuestos arbitrarios de polígonos, draw calls o FPS sin medición.

## 11. Perfil de rendimiento del proyecto

Hardware objetivo de referencia: Windows 11, Ryzen 3 3200, 8 GB RAM y GPU AMD con 3 GB de VRAM. Diseñar con prudencia: geometría eficiente, materiales moderados, texturas comprimidas, culling, LOD, pooling y física completa solo en el vehículo del jugador y NPC cercanos.

La aceptación final requiere medir en el equipo objetivo o en un perfil claramente identificado. Registrar versión del motor, resolución, calidad, escena, duración, FPS, memoria y limitaciones.

## 12. Puertas de aceptación

Un vehículo no avanza de etapa sin evidencia:

1. **Research:** variante y fuentes identificadas.
2. **Reference ready:** vistas y procedencia suficientes.
3. **Dimensions ready:** cotas cotejadas o incertidumbre explícita.
4. **Blockout:** proporciones aprobadas.
5. **Modeling:** exterior, interior y mecánica visible terminados al nivel acordado.
6. **Source complete:** .blend editable organizado y reabrible.
7. **Exported:** exportación reabrible, escala y pivotes correctos.
8. **Unreal imported:** importación verificada en motor identificado.
9. **QA passed:** fidelidad visual, funcionalidad y rendimiento comprobados.

No marcar una etapa como completada por una descripción, imagen conceptual, proxy genérico o archivo que no haya sido inspeccionado.

## 13. Registro de entrega

Cada entrega debe informar:

- ID y variante exacta.
- Archivos creados y hashes.
- Versión Blender y exportador.
- Fuentes y licencias revisadas.
- Cotas usadas y discrepancias.
- Componentes terminados y simplificados.
- Pruebas ejecutadas y resultados.
- Pendientes y riesgos.
- Estado actualizado del catálogo.

Este estándar aplica a automóviles, colectivos, camiones, utilitarios, motocicletas y vehículos especiales, adaptando el despiece a cada categoría.
