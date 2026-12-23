# Blockout del mapa piloto — Palermo / Avenida del Libertador

**Estado:** especificación de nivel. No es un mapa 3D implementado ni una exportación GIS validada.

## 1. Objetivo

Construir un tramo urbano pequeño que permita validar conducción, tránsito y escala visual antes de extender el mundo hacia San Telmo, Retiro, Recoleta, Belgrano y Núñez.

El escenario debe ser reconocible como Palermo de fines de los años 70, pero no necesita exactitud cartográfica parcela por parcela. La prioridad es conservar relaciones espaciales, ejes viales, parques, arbolado, edificios y elementos urbanos característicos.

## 2. Límites funcionales del primer mapa

El primer bloque jugable incluye:
- un tramo principal de Avenida del Libertador;
- una intersección semaforizada;
- una o dos calles secundarias;
- veredas y esquinas;
- una parada de colectivo;
- un pequeño conjunto de edificios de volumen simple;
- arbolado y mobiliario;
- una zona segura de spawn y reinicio del Falcon.

El primer recorrido debe ser compacto para permitir validar conducción y rendimiento. En paralelo, el blockout de fondo debe reservar la continuidad visual y espacial hacia Parque 3 de Febrero/Bosques de Palermo, Hipódromo, lagos, Rosedal y Aeroparque. Esos hitos no se eliminan del mapa maestro: se incorporan como áreas reconocibles y luego se amplían a zonas explorables.

## 3. Evidencia histórica disponible para Palermo

La fuente primaria localizada es el Tomo II del Censo 1970 del INDEC. Su lámina **Distrito Escolar IX**, página impresa 10, muestra directamente:
- Parque 3 de Febrero / Bosques de Palermo;
- Hipódromo;
- Aeroparque de la Ciudad de Buenos Aires;
- lagos y espacios verdes del conjunto de Palermo;
- trama urbana de manzanas en el entorno del parque.

La lámina sirve como referencia morfológica previa a 1978 y confirma la relación espacial de esos grandes hitos. No demuestra por sí sola el estado exacto en 1978 ni aporta geometría vial de carriles, sentidos o semáforos.

**Restricción de derechos:** el escaneo incluye la nota “Prohibida la reproducción parcial o total”. No copiar ni vectorizar la lámina para incluirla en el juego distribuido sin autorización escrita. Se utiliza como referencia de investigación; el inventario de hitos no reproduce la imagen ni sus trazados.

- PDF INDEC: https://biblioteca.indec.gob.ar/bases/minde/1c1970x5.pdf
- Guía de la fuente, cronología de distritos y derechos: [cartografia-censal-indec-1970.md](../cartografia-censal-indec-1970.md)
- Inventario de hitos sin coordenadas ni geometría: [palermo-1970-landmark-inventory.csv](../../Data/Reference/palermo-1970-landmark-inventory.csv)

## 4. Geometría y circulación

- Definir sentidos de circulación de cada tramo solo cuando exista evidencia de época o una decisión artística explícita.
- Modelar carriles, veredas, cordones, esquinas y radios de giro.
- Separar malla visual de colisión.
- Definir carriles NPC como splines o segmentos explícitos.
- Reservar puntos de control para semáforos, parada y cruces peatonales.
- Evitar intersecciones donde el tráfico pueda quedar bloqueado sin salida.
- Documentar escala y dimensiones aproximadas del blockout.

Las dimensiones deben derivarse de datos urbanos o referencias disponibles y quedar marcadas como medidas, estimaciones o decisiones artísticas. No usar una escala arbitraria sin documentarla.

## 5. Ambientación histórica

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

## 6. Capas de construcción

1. **Blockout:** calzadas, veredas, edificios caja, parque y límites.
2. **Circulación:** carriles, semáforo, parada y puntos de spawn.
3. **Arte modular:** fachadas, medianeras, postes, luminarias, carteles y mobiliario.
4. **Vegetación:** árboles y arbustos de bajo costo.
5. **Materiales:** asfalto, hormigón, adoquín donde corresponda, pintura vial y fachadas.
6. **Iluminación:** preset día y preset noche.
7. **Optimización:** colisiones simples, LOD, culling y materiales compartidos.

## 7. Día y noche

Crear dos presets de iluminación para la misma geometría:
- **Día:** sol, cielo y sombras conservadoras; legibilidad de señalética y vehículos.
- **Noche:** iluminación urbana localizada, faros, luces traseras, semáforo y reflejos moderados.

No duplicar el mapa para crear las dos variantes. Mantener una sola escena y cambiar el perfil ambiental.

## 8. Validación de escala

Antes de detallar edificios:
- colocar un Falcon blockout;
- colocar un LO 1114 blockout;
- verificar ancho de carriles, radio de giro y parada;
- probar el paso de colectivo por intersección;
- comprobar visibilidad del semáforo;
- comprobar distancia de frenado y línea de visión;
- validar altura de vereda y acceso a parada.

## 9. Integración GIS posterior

El primer blockout puede realizarse manualmente mientras no estén descargados los datos. Cuando se disponga de capas:
- verificar CRS y metadatos;
- fijar origen local medido;
- importar solo geometría simplificada y con derechos compatibles;
- comparar puntos de control;
- ajustar el blockout a la referencia;
- no sustituir el diseño histórico por la cartografía contemporánea sin revisión.

## 10. Criterios de aceptación

- El Falcon circula sin quedar atascado.
- El colectivo puede girar y detenerse en la parada.
- El semáforo es visible desde distancias de aproximación.
- Las rutas NPC tienen continuidad.
- El mapa permite pruebas diurnas y nocturnas.
- El sector es lo bastante pequeño para perfilar memoria y rendimiento.
- Los hitos mayores de Palermo quedan reservados en el blockout maestro.
- Todas las medidas aproximadas están documentadas.
