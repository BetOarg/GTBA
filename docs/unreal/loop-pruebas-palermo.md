# Especificación funcional del loop piloto Palermo–Libertador

**Estado:** diseño preparado; no representa una red vial histórica medida ni una implementación ejecutada en Unreal.

## Objetivo

Definir una prueba corta y repetible que valide el ciclo principal del vertical slice: arrancar, circular, negociar una intersección, obedecer una señal, compartir la vía con tráfico y colectivo, y completar un circuito sin atascarse.

El blockout inicial sigue siendo un espacio compacto del sector Palermo/Libertador ya delimitado en el atlas. Los nombres y trazas de calles secundarias se incorporarán únicamente después de revisar las fuentes y completar el relevamiento. No se asignan sentidos, cantidad de carriles, anchos ni fases semafóricas históricas sin evidencia.

## Secuencia de la vuelta

1. **Punto de salida:** zona segura fuera del flujo principal. Spawn del Falcon y comprobación de controles/cámara.
2. **Tramo de avenida:** aceleración progresiva, cambio de carril solo si el grafo lo permite y seguimiento de carril.
3. **Intersección A:** aproximación, lectura de señal, detención antes de la línea y giro habilitado.
4. **Tramo secundario:** convivencia con un vehículo de tráfico; comprobar separación y prioridad.
5. **Parada de colectivo:** el LO 1114 se aproxima, reduce velocidad, se detiene dentro de su zona y vuelve al flujo sin bloquear la intersección.
6. **Intersección B:** segundo giro para cerrar el circuito; comprobar continuidad del grafo y ausencia de conexiones inválidas.
7. **Retorno:** completar la vuelta y habilitar reinicio desde el punto seguro.

La secuencia es funcional. Los nodos reales y las calles que ocuparán cada tramo quedan pendientes de evidencia y relevamiento.

## Matriz mínima de pruebas

| ID | Actor | Maniobra | Resultado esperado |
|---|---|---|---|
| LOOP-01 | Falcon | Arranque y avance recto | Responde a acelerador/freno; permanece dentro del carril |
| LOOP-02 | Falcon | Frenado ante rojo | Se detiene antes del área de conflicto |
| LOOP-03 | Falcon | Giro habilitado | Sigue una conexión existente sin teletransporte ni corte |
| LOOP-04 | Falcon | Giro no habilitado | La IA/regla de ruta no ofrece esa conexión |
| LOOP-05 | Peugeot 504 taxi | Seguir carril | Mantiene ruta y distancia segura |
| LOOP-06 | Fiat 128 / Chevy | Compartir tramo | No atraviesa al jugador ni ocupa el mismo espacio |
| LOOP-07 | LO 1114 | Giro amplio | Completa el giro con colisión y radio configurables |
| LOOP-08 | LO 1114 | Detención en parada | Se detiene en zona asignada y reanuda la marcha |
| LOOP-09 | Peatón | Cruce habilitado | Cruza por el área definida y no bloquea indefinidamente |
| LOOP-10 | Todos | Completar vuelta | No existen callejones de grafo involuntarios ni deadlocks |

## Reglas de implementación

- El Falcon es el único vehículo con simulación física completa en la primera iteración.
- Los NPC próximos usan seguimiento de carril y control cinemático/limitado; la física completa queda fuera del radio de interacción.
- Las rutas se construyen desde conexiones explícitas del grafo. No inferir giros por proximidad geométrica.
- Los semáforos controlan movimientos/carriles entrantes definidos, no una intersección abstracta sin relación con el grafo.
- La parada tiene carril, posición relativa, zona de detención y condición de reincorporación.
- El tráfico debe poder reducirse a cero para depurar la conducción del jugador.
- Debe existir una semilla reproducible para el orden de spawn y las rutas de NPC durante pruebas.
- Día y noche reutilizan la misma geometría y lógica; solo cambian perfiles de iluminación, visibilidad y encendido de luces.
- No se fijan densidad, velocidad, tiempos de semáforo ni radios definitivos sin una prueba medible en Unreal.

## Registro de evidencia

Cada tramo e intersección se registra en las plantillas:
- `Data/Templates/palermo-lane-survey.csv`: una fila por carril/tramo dirigido.
- `Data/Templates/palermo-intersection-survey.csv`: una fila por intersección y movimiento.
  
Una decisión de blockout artística debe etiquetarse como tal y no sobrescribir el dato de fuente. Las geometrías contemporáneas de BA Data sirven como referencia de orientación, no como prueba de la configuración de 1978. Las fichas del callejero publican licencia CC-BY-2.5-AR; conservar atribución, fecha, recurso original y transformaciones.

## Criterios de aceptación del loop

El loop pasa a implementación cuando:
- se conoce el origen, orientación y escala del espacio local;
- los carriles y movimientos del circuito están documentados en el CSV;
- cada dato tiene clase de evidencia, fuente y fecha;
- no hay conexiones colgantes ni movimientos incompatibles;
- el validador del esquema de red pasa;
- el Falcon y el LO 1114 tienen espacio de giro revisado;
- existe una ruta de prueba repetible con tráfico desactivable;
- la prueba en Unreal se registra con versión, hardware, build y resultado.

## Fuera de alcance

No se intenta reconstruir toda Palermo, Bosques, lagos, Rosedal, Hipódromo ni Costanera en este loop. Esas áreas permanecen en el plan de sectores y se integran por etapas después de validar la conducción y el rendimiento del piloto.
