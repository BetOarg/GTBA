# Fichas de producción — vehículos prioritarios del vertical slice

**Estado general:** fichas de preproducción. No son modelos construidos ni validaciones históricas definitivas. Las variantes exactas deben cerrarse con referencias fechadas antes del modelado detallado.

## Orden y función

| Prioridad | Activo | Función | Nivel inicial |
|---|---|---|---|
| 1 | Ford Falcon sedán | Vehículo del jugador | Alta fidelidad |
| 2 | Peugeot 504 taxi | Tráfico y taxi | Media |
| 3 | Fiat 128 | Tráfico cercano | Media |
| 4 | Chevrolet Chevy | Tráfico cercano | Media |
| 5 | Mercedes-Benz LO 1114 | Colectivo de línea | Alta, modular |

## 1. Ford Falcon sedán

**ID de catálogo:** CAR-001 (confirmar el ID exacto contra el CSV antes de nombrar archivos finales).

**Uso:** vehículo del jugador.

**Decisión de arte:** reproducir una versión argentina compatible con 1978. No mezclar detalles de las generaciones anteriores/posteriores.

### Referencias obligatorias
- frontal: parrilla, ópticas, capó, paragolpes;
- lateral: línea de cintura, puertas, molduras, guardabarros;
- trasera: tapa de baúl, ópticas y paragolpes;
- interior: tablero, volante, asientos y paneles;
- ruedas, llantas, neumáticos y altura;
- variantes de color y terminaciones.

### Geometría funcional
- carrocería, chasis y colisiones separados;
- cuatro ruedas con pivotes correctos;
- ruedas delanteras orientables;
- luces delanteras, traseras, freno y reversa;
- sockets de cámara y audio;
- interior simplificado visible desde la cámara exterior, con tablero funcional mínimo si se incorpora cámara interior.

### Física arcade
Ajustar masa, centro de gravedad, suspensión, fricción, torque, caja, freno y dirección con iteraciones en Unreal. No fijar parámetros numéricos de Chaos antes de la prueba física. El auto debe ser estable y divertido, pero conservar peso y respuesta propios de un sedán de época.

## 2. Peugeot 504 taxi

**ID de catálogo:** TAX-001 o el ID que confirme el catálogo actual.

**Uso:** taxi reconocible y vehículo de tráfico.

### Requisitos visuales
- variante de carrocería y detalles argentinos del período;
- esquema porteño negro con techo amarillo;
- cartel de taxi y taxímetro solo con diseño propio/no infractor;
- luces, paragolpes, parrilla, ópticas, llantas e interior de época;
- desgaste urbano moderado.

No usar emblemas oficiales, números de licencia ni identificadores reales sin autorización. La combinación de color puede recrearse sin copiar marcas gráficas protegidas.

### Función
En el primer corte circula como NPC. La recogida de pasajeros queda fuera del alcance inicial.

## 3. Fiat 128

**ID de catálogo:** CAR-... (resolver contra el CSV antes de fijar el nombre del asset).

**Uso:** tráfico cercano.

### Requisitos
- carrocería local y detalles de variante compatibles con 1978;
- diferenciar la versión Europa si se decide utilizarla;
- no atribuir paquete IAVA específico sin evidencia del año exacto;
- interior simplificado;
- ruedas, luces y colisión optimizadas.

## 4. Chevrolet Chevy

**ID de catálogo:** CAR-... (resolver contra el CSV antes de fijar el nombre del asset).

**Uso:** tráfico cercano.

### Requisitos
- distinguir sedán de coupé; el prototipo debe elegir una carrocería concreta;
- parrilla, ópticas, paragolpes, molduras, techo y parte trasera correspondientes a la versión elegida;
- no combinar elementos de distintas series;
- interior simplificado y colisión de bajo costo.

## 5. Mercedes-Benz LO 1114 con carrocería porteña

**ID de catálogo:** BUS-... (resolver contra el CSV antes de fijar el nombre del asset).

**Uso:** colectivo de línea, activo visual destacado del vertical slice.

### Chasis y carrocería
El LO 1114 es el chasis base; la carrocería es un activo separado con identidad propia. Investigar y seleccionar una combinación concreta de chasis, batalla, carrocería, puerta, cartelera, ventanillas y distribución interior. La existencia de carroceras argentinas en el período no demuestra por sí sola que una combinación específica estuviera en una línea porteña concreta.

### Referencias a recopilar
- foto lateral completa y frontal;
- trasera y tres cuartos;
- interior y disposición de asientos;
- puerta de ascenso/descenso;
- cartelera frontal y lateral;
- fabricante de carrocería y año;
- línea, ramal, interno y esquema de pintura solo si hay evidencia.

### Componentes funcionales
- chasis y carrocería como meshes/componentes separados;
- ejes y ruedas;
- puertas y luces;
- cartelera;
- colisión de carrocería simplificada;
- pivote de ruedas;
- zona de parada y socket de entrada/salida de pasajeros si se desarrolla ese sistema.

Para el prototipo se puede utilizar una empresa ficticia inspirada en convenciones visuales de época, identificada como recreación. No inventar una librea real.

## Reglas compartidas de producción

- No completar detalles por memoria o intuición cuando afecten la identificación histórica.
- Registrar qué detalles están documentados y cuáles son interpretación.
- Crear primero blockout de silueta y proporciones; después detalles.
- Mantener fuente Blender editable y exportación Unreal.
- Actualizar catálogo con estados de producción y evidencia.
- No marcar `reference_ready` hasta tener referencias suficientes y licencia/procedencia registrada.
- No marcar `validated` hasta importar, probar y revisar en Unreal.

## Datos pendientes para cerrar las fichas

- Año/serie exacta de Falcon jugador.
- Variante y configuración de Peugeot 504 taxi.
- Fiat 128 (Europa u otra versión) y paquete deportivo si corresponde.
- Carrocería elegida para Chevy.
- Fabricante y variante de carrocería del LO 1114.
- Medidas verificadas y documentación fotográfica fechada.
