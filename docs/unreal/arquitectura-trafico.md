# Unreal Engine — arquitectura de tráfico y circulación

**Estado:** diseño funcional para el vertical slice. La IA todavía no está implementada.

## 1. Objetivo

Simular tránsito urbano de Buenos Aires durante la década de 1970 con comportamiento legible y económico. Los vehículos, carrocerías y configuraciones deben conservar sus años documentados; la escena no se ata a un único año. El jugador debe percibir colectivos, taxis, autos particulares, utilitarios y peatones sin exigir física completa a cada actor.

## 2. Red de circulación

La red vial se representa como grafo dirigido:
- **LaneNode:** punto de conexión, parada, semáforo, origen o destino.
- **LaneSegment:** tramo entre dos nodos con sentido, carril, velocidad objetivo y geometría.
- **LaneConnection:** giro permitido y prioridad.
- **TrafficControl:** semáforo, señal de pare o prioridad.
- **StopZone:** zona de parada de colectivo/taxi.
- **SpawnZone:** punto autorizado de aparición/desaparición.

Cada segmento debe guardar:
- identificador estable;
- posición local;
- ancho de carril;
- sentido de circulación;
- velocidad objetivo configurable;
- segmento siguiente y alternativas;
- tipo de vía;
- restricciones de clase de vehículo;
- referencia GIS de origen si existe.

La red inicial se dibuja manualmente para el piloto. El pipeline GIS podrá asistir con geometría, pero no se debe convertir automáticamente una línea de eje vial en carriles jugables sin revisión.

## 3. Máquina de estados del vehículo NPC

Estados:
1. `Spawned`: aparece en un punto válido.
2. `FollowLane`: sigue el segmento actual.
3. `ApproachControl`: reduce velocidad al aproximarse a semáforo/cruce.
4. `WaitControl`: espera señal verde o prioridad.
5. `LaneChange`: ejecuta cambio de carril permitido.
6. `ApproachStop`: aproxima a parada asignada.
7. `DwellAtStop`: detiene colectivo y ejecuta tiempo de permanencia.
8. `RejoinTraffic`: se incorpora nuevamente al flujo.
9. `ObstacleYield`: espera o rodea un obstáculo con maniobra segura.
10. `Recover`: resuelve bloqueo, teletransporte controlado o regreso al último nodo seguro.
11. `Despawn`: sale del área activa y vuelve al pool.

No implementar todos los estados de una vez. El primer prototipo requiere FollowLane, ApproachControl, WaitControl, Recover y Despawn. Después sumar paradas, cambios de carril y obstáculos.

## 4. Control de movimiento

- El vehículo NPC sigue una spline o puntos de carril.
- El controlador calcula velocidad objetivo según segmento, distancia a curva, semáforo y vehículo precedente.
- Frenado progresivo; no detener de golpe.
- Distancia de seguridad por clase de vehículo.
- Curvas y giros con velocidad reducida.
- Evitar colisiones con un sistema de separación simple.
- La dirección y aceleración pueden ser cinemáticas para tráfico distante.
- Solo actores cercanos al jugador necesitan física completa o colisión más precisa.

## 5. Semáforos

Un controlador contiene fases configurables:
- eje principal habilitado;
- eje transversal habilitado;
- transición de precaución;
- todo rojo de seguridad si corresponde.

Los grupos de movimiento no pueden habilitar simultáneamente trayectorias conflictivas. Los NPC consultan el estado del semáforo y la distancia de frenado antes de cruzar. La temporización inicial será un parámetro de gameplay, no una afirmación histórica.

## 6. Colectivos y paradas

El LO 1114 utiliza perfil específico:
- ruta y ramal;
- paradas ordenadas;
- zona de aproximación;
- distancia de frenado mayor que un auto;
- permanencia parametrizada;
- puertas y luces;
- reincorporación con prioridad/ceda el paso según diseño.

No asignar líneas reales, internos o libreas históricas sin documentación. En el primer corte puede utilizarse una línea ficticia, claramente identificada como recreación.

## 7. Taxis

El Peugeot 504 taxi comparte la lógica base de tráfico, con comportamientos adicionales posteriores:
- circulación normal;
- búsqueda de zona de detención;
- detención breve;
- salida de la zona y reincorporación.

El prototipo inicial solo necesita el aspecto taxi y circulación normal; no necesita pasajeros interactivos.

## 8. Peatones

Primer alcance:
- pocos peatones en veredas;
- cruces peatonales en puntos designados;
- esperar semáforo peatonal;
- no invadir calzada salvo cruce;
- navegación simple por puntos/splines.

No utilizar crowds de gran escala en el primer corte.

## 9. Gestión de densidad y rendimiento

- Pool por clase de vehículo.
- Límite de actores por sector.
- Actualización de IA por intervalos escalonados según distancia.
- Fuera de cámara y lejos: seguir trayectoria con movimiento simplificado.
- Cerca del jugador: evitar obstáculos y respetar controles.
- Reducir frecuencia de consulta de semáforos y rutas cuando no cambien.
- Despawn solo en zonas seguras, fuera de la vista y sin romper continuidad visible.
- Registrar cantidad de NPC activos, tiempo de CPU y memoria.

## 10. Perfiles de circulación

La composición de flota por zona/hora será editable y parametrizada. No usar porcentajes presentados como estadísticas históricas sin fuente. Los perfiles iniciales son decisiones artísticas ajustables.

## 11. Pruebas automatizables

- Un NPC alcanza el siguiente nodo y no queda detenido indefinidamente.
- Un NPC no cruza un semáforo rojo.
- Trayectorias conflictivas no reciben verde simultáneo.
- Un colectivo se detiene dentro de su zona de parada.
- Un vehículo bloqueado entra en Recover y libera la ruta.
- Despawn ocurre fuera de cámara y el pool reutiliza el actor.
- La cantidad de actores activos respeta el límite configurado.

## 12. Criterio de aceptación del primer tráfico

En un mapa piloto:
- 3–5 autos NPC en circulación;
- un taxi identificable;
- un colectivo LO 1114;
- un semáforo;
- rutas sin colisiones repetitivas;
- registro de FPS y memoria.

El número anterior es un objetivo de prueba acotado, no densidad histórica de Buenos Aires.
