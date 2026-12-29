# Kit modular de entorno — vertical slice Palermo–Libertador

**Estado:** especificación de producción. Las dimensiones que se definan como bloqueos de juego serán aproximadas/artísticas hasta contrastarlas con una fuente métrica. No se presenta como relevamiento histórico.

## Objetivo

Construir el primer entorno con un conjunto pequeño de piezas reutilizables, en lugar de modelar cada esquina y edificio como un asset único. El kit debe permitir iterar el blockout, mantener coherencia visual y reducir llamadas de dibujo y memoria.

## Reglas de diseño

1. Separar geometría jugable (calzada, vereda, esquinas, colisiones) de decoración.
2. Usar módulos repetibles con pivotes y dimensiones documentadas.
3. Mantener colisiones simples y separadas de la malla visual cuando sea conveniente.
4. Evitar materiales únicos por objeto; priorizar materiales maestros y variantes parametrizadas.
5. No modelar fachadas interiores ni detalles que no se vean desde la calle en el primer corte.
6. Registrar procedencia y licencia de cada textura, fotografía, modelo, audio o referencia externa.
7. Los edificios de fondo pueden ser volúmenes simplificados; no requieren interiores.
8. Ningún asset histórico de terceros se incorpora solo por estar disponible para consulta.

## Familias de módulos

| Familia | Piezas iniciales | Uso | Prioridad |
|---|---|---|---|
| Calle | tramo recto, tramo con mediana, transición de borde | superficie de circulación | P0 |
| Vereda | recta, esquina, rebaje, acceso | límites peatonales | P0 |
| Intersección | esquina modular, línea de detención, cruce peatonal | prueba de maniobras | P0 |
| Separadores | cordón, cantero, guardarraíl | división física | P1 |
| Señalización | poste, semáforo, cartel genérico, nomenclador | lectura vial | P1 |
| Alumbrado | columna, luminaria, cableado opcional | noche | P1 |
| Vegetación | árbol urbano, grupo de arbustos, césped | identidad Palermo | P1 |
| Mobiliario | banco, cesto, refugio/parada simplificada | ambientación | P2 |
| Edificios | esquina baja, frente residencial, bloque de fondo | escala urbana | P0/P1 |

Las piezas no fijan por sí mismas el aspecto histórico de toda la década de 1970. El diseño final de carteles, refugios, luminarias y mobiliario debe apoyarse en fotografías con derechos compatibles o quedar como interpretación artística.

## Convenciones de modelado

- Unidades de trabajo: centímetros en Blender/Unreal cuando se prepare el asset; conservar un documento de conversión y origen.
- Pivote: esquina inferior o centro funcional repetible, según la familia; documentar cada excepción.
- Orientación: eje longitudinal consistente; no rotar la malla para corregir una convención rota.
- Nombres: `SM_Street_Straight_A`, `SM_Sidewalk_Straight_A`, `SM_Corner_90_A`, `SM_Tree_Street_A`.
- Colisiones: prefijo `UCX_` si se exportan colisiones convexas desde Blender; preferir cajas/primitivas simples para mobiliario y edificios de fondo.
- UV: canal 0 para material; canal de lightmap solo si la configuración de iluminación elegida lo requiere.
- Escala: aplicar transformaciones antes de exportar y revisar normales, pivotes y colisiones con una pieza de control.
- Texturas: evitar resoluciones superiores a lo que justifique la distancia de cámara; reutilizar atlas/materiales cuando no comprometa legibilidad.

## Estrategia de niveles de detalle

- **LOD0:** silueta y elementos que se leen desde la cámara de conducción.
- **LOD1:** reducción de geometría y elementos secundarios.
- **LOD2:** silueta simplificada para distancia media/lejana.
- **Cull:** objetos pequeños que dejan de aportar información se ocultan por distancia o tamaño en pantalla.
- Los umbrales se ajustan en Unreal con pruebas visuales; no fijar números globales sin observar escala y cámara reales.
- Los árboles y postes repetidos pueden evaluarse con instancing. HISM/ISM no se selecciona por dogma: la elección depende de movilidad, cantidad de instancias y costo medido en el hardware objetivo.

## Rendimiento y restricciones de hardware

El perfil inicial debe priorizar:
- escena compacta y sin streaming complejo;
- materiales compartidos y pocos slots por malla;
- LODs y culling para vegetación, mobiliario y fachadas;
- colisiones primitivas;
- instancing para elementos repetidos estáticos cuando las mediciones lo justifiquen;
- tráfico lejano simplificado y sin física completa;
- texturas comprimidas y moderadas;
- iluminación sencilla; Lumen y Nanite desactivados inicialmente hasta probar compatibilidad y costo.

La documentación oficial de Unreal recomienda reducir mallas/materiales únicos, usar culling y LOD/HLOD según el caso, y medir en el hardware real. Las instancias estáticas pueden reducir el costo frente a actores duplicados, pero HISM/ISM tiene diferencias que requieren pruebas específicas. Fuentes: [Optimización de renderizado](https://dev.epicgames.com/documentation/unreal-engine/guidelines-for-optimizing-rendering-for-realtime-in-unreal-engine), [Scalability](https://dev.epicgames.com/documentation/unreal-engine/scalability-reference-for-unreal-engine), [LOD](https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-and-using-lods), [Instanced Static Mesh](https://dev.epicgames.com/documentation/unreal-engine/instanced-static-mesh-component-in-unreal-engine).

## Orden de producción

1. Greybox de calzada, veredas, esquinas y colisiones.
2. Probar radios de giro del Falcon y LO 1114 con cajas de colisión provisionales.
3. Congelar el módulo vial mínimo para evitar rehacer el grafo.
4. Crear un frente de edificio y un bloque de fondo como prueba de escala.
5. Añadir señalización genérica y alumbrado.
6. Añadir árboles y mobiliario con instancing donde corresponda.
7. Crear LODs y perfiles de culling.
8. Medir escena diurna y nocturna en el equipo objetivo.
9. Aumentar densidad visual solo si el perfil de rendimiento lo permite.

## Criterios de aceptación

- Cada módulo tiene nombre, pivote, dimensiones de blockout, colisión y licencia/procedencia.
- El conjunto permite construir un tramo, dos esquinas y un cruce sin mallas únicas improvisadas.
- El Falcon y el LO 1114 pueden recorrer el blockout sin colisiones falsas causadas por piezas solapadas.
- Los objetos repetidos no generan miles de actores independientes si una solución instanciada es más eficiente.
- Los perfiles de LOD/culling se verifican desde la cámara del juego.
- No se informa rendimiento hasta registrar hardware, versión de Unreal, resolución, preset, escena y duración de la medición.

## Pendientes

- Versión exacta de Unreal y toolchain.
- Dimensiones reales del tramo piloto y su sistema de coordenadas.
- Referencias visuales reutilizables para mobiliario, señalética y fachadas porteñas fechadas durante la década de 1970.
- Prueba de rendimiento real en el equipo objetivo.
