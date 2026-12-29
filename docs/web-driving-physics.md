# Núcleo de conducción arcade — prototipo web

## Alcance

La conducción del circuito técnico se separa del renderizado Babylon.js. El módulo es una simulación arcade determinista, no un modelo físico realista ni una especificación de comportamiento de un vehículo histórico.

## Estado de simulación

- Posición horizontal: `x`, `z`.
- Orientación: `yaw` en radianes.
- Velocidad longitudinal: unidades de escena por segundo.
- Dirección suavizada: valor normalizado entre -1 y 1.

## Controles procesados

- `accelerate`: acelera hasta el límite configurado.
- `brake`: reduce la velocidad hacia cero sin invertirla accidentalmente.
- `left` / `right`: suaviza la dirección y modifica el rumbo cuando el vehículo está en movimiento.
- `handbrake`: añade una desaceleración más intensa.

El paso de simulación limita `deltaSeconds` a 50 ms para evitar saltos grandes cuando un frame se retrasa. Los límites del circuito permanecen en la capa de escena, no en el módulo de dinámica.

## Pruebas

`Web/test/driving-physics.test.js` cubre estado inicial, aceleración, avance, frenado hacia cero desde ambos sentidos, límites de velocidad, arrastre, freno de mano, dirección, tiempo inválido y delta de frame excesivo.

## Limitaciones

- No hay caja de cambios, curva de par, transferencia de peso, suspensión, neumáticos, diferencial, colisiones ni daños.
- No se calibró con datos técnicos de la Chevy Opus ’78.
- Las cifras actuales son parámetros de jugabilidad provisionales.
- No representa física de Unreal Engine ni sustituye su implementación.

## Próxima evolución

Primero validar la sensación de conducción con pruebas de usuario y dispositivos reales. Después, si corresponde, incorporar curvas de aceleración/frenado, radio de giro dependiente de velocidad y colisiones. Mantener parámetros separados del código de renderizado para facilitar su calibración.
