# Blockout del mapa piloto — Palermo / Avenida del Libertador

**Estado:** especificación de nivel. No es un mapa 3D implementado ni una exportación GIS validada.

## 1. Objetivo

Construir un tramo urbano pequeño que permita validar conducción, tránsito y escala visual antes de extender el mundo hacia San Telmo, Retiro, Recoleta, Belgrano y Núñez.

El escenario debe ser reconocible como Palermo de fines de los años 70, pero no necesita exactitud cartográfica parcela por parcela. La prioridad es conservar relaciones espaciales, ejes viales, parques, arbolado, edificios y elementos urbanos característicos.

## 2. Límites funcionales del primer mapa

El primer bloque incluye:
- un tramo principal de avenida;
- una intersección semaforizada;
- una o dos calles secundarias;
- veredas y esquinas;
- una parada de colectivo;
- un pequeño conjunto de edificios de volumen simple;
- arbolado y mobiliario;
- una zona segura de spawn y reinicio del Falcon.

No incluir todavía todo el Bosque, lagos, Rosedal ni Costanera como área explorable completa. Se representarán en etapas siguientes, manteniendo sus conexiones en el plan maestro.

## 3. Geometría y circulación

- Definir sentidos de circulación de cada tramo.
- Modelar carriles, veredas, cordones, esquinas y radios de giro.
- Separar malla visual de colisión.
- Definir carriles NPC como splines o segmentos explícitos.
- Reservar puntos de control para semáforos, parada y cruces peatonales.
- Evitar intersecciones donde el tráfico pueda quedar bloqueado sin salida.
- Documentar escala y dimensiones aproximadas del blockout.

Las dimensiones deben derivarse de datos urbanos o referencias disponibles y quedar marcadas como medidas, estimaciones o decisiones artísticas. No usar una escala arbitraria sin documentarla.

## 4. Ambientación histórica

Elementos a investigar y recrear:
- luminarias y postes de época;
- carteles y señalización vial;
- refugio/parada de colectivos;
- veredas, cordones y pavimento;
- fachadas y medianeras;
- arbolado y parques;
- mobiliario urbano;
- cartelería comercial sin copiar marcas protegidas;
- vehículos estacionados;
- cables, columnas y elementos urbanos si las fuentes los respaldan.

No colocar edificios actuales o mobiliario moderno como si fueran de 1978 sin verificar. Las referencias actuales sirven para geometría general, no para afirmar apariencia histórica.

## 5. Capas de construcción

1. **Blockout:** calzadas, veredas, edificios caja, parque y límites.
2. **Circulación:** carriles, semáforo, parada y puntos de spawn.
3. **Arte modular:** fachadas, medianeras, postes, luminarias, carteles y mobiliario.
4. **Vegetación:** árboles y arbustos de bajo costo.
5. **Materiales:** asfalto, hormigón, adoquín donde corresponda, pintura vial y fachadas.
6. **Iluminación:** preset día y preset noche.
7. **Optimización:** colisiones simples, LOD, culling y materiales compartidos.

## 6. Día y noche

Crear dos presets de iluminación para la misma geometría:
- **Día:** sol, cielo y sombras conservadoras; legibilidad de señalética y vehículos.
- **Noche:** iluminación urbana localizada, faros, luces traseras, semáforo y reflejos moderados.

No duplicar el mapa para crear las dos variantes. Mantener una sola escena y cambiar el perfil ambiental.

## 7. Validación de escala

Antes de detallar edificios:
- colocar un Falcon blockout;
- colocar un LO 1114 blockout;
- verificar ancho de carriles, radio de giro y parada;
- probar el paso de colectivo por intersección;
- comprobar visibilidad del semáforo;
- comprobar distancia de frenado y línea de visión;
- validar altura de vereda y acceso a parada.

## 8. Integración GIS posterior

El primer blockout puede realizarse manualmente mientras no estén descargados los datos. Cuando se disponga de capas:
- verificar CRS y metadatos;
- fijar origen local medido;
- importar solo geometría simplificada;
- comparar puntos de control;
- ajustar el blockout a la referencia;
- no sustituir el diseño histórico por la cartografía contemporánea sin revisión.

## 9. Criterios de aceptación

- El Falcon circula sin quedar atascado.
- El colectivo puede girar y detenerse en la parada.
- El semáforo es visible desde distancias de aproximación.
- Las rutas NPC tienen continuidad.
- El mapa permite pruebas diurnas y nocturnas.
- El sector es lo bastante pequeño para perfilar memoria y rendimiento.
- Todas las medidas aproximadas están documentadas.
