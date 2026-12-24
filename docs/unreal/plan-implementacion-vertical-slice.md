# Unreal Engine — plan de implementación del vertical slice

**Decisión de proyecto:** GTBA continúa con Unreal Engine 5. No se abrirá una migración a otro motor. La versión exacta queda por fijar cuando se conozca la instalación local. La falta temporal de acceso al PC no detiene el diseño, la especificación ni la preparación de contenidos.

**Estado:** diseño técnico listo para pasar a implementación cuando se disponga del editor y toolchain. No existe todavía un proyecto `.uproject`, código compilado ni build.

## 1. Objetivo del primer corte jugable

Construir una pequeña sección de Palermo/Libertador que permita conducir un Ford Falcon, circular entre tráfico porteño de 1978 y comprobar el pipeline completo Blender → Unreal.

Incluye:
- Falcon sedán como vehículo del jugador.
- Un colectivo Mercedes-Benz LO 1114 con carrocería respaldada por referencias de época.
- Peugeot 504 taxi.
- Fiat 128 y Chevrolet Chevy como tráfico cercano.
- Una avenida, calles secundarias, semáforos, una parada de colectivo y peatones básicos.
- Variantes de iluminación diurna y nocturna.
- Métricas de rendimiento, memoria y estabilidad.

No incluye todavía el corredor completo, misiones extensas, clima dinámico, multijugador ni toda la flota.

## 2. Estructura lógica del proyecto Unreal

La siguiente estructura es el objetivo de organización. No se crean carpetas Content vacías ni archivos de proyecto falsos antes de disponer de una versión real del motor.

```text
GTBA/
├── Config/
├── Content/
│   ├── Core/
│   ├── Maps/VerticalSlice_Palermo/
│   ├── Vehicles/
│   │   ├── Player/Falcon/
│   │   ├── Traffic/Peugeot504/
│   │   ├── Traffic/Fiat128/
│   │   ├── Traffic/Chevy/
│   │   └── Buses/LO1114/
│   ├── Traffic/
│   │   ├── LaneNetworks/
│   │   ├── TrafficLights/
│   │   └── Stops/
│   ├── Environment/
│   │   ├── Buildings/
│   │   ├── Streets/
│   │   ├── Vegetation/
│   │   └── Signs/
│   ├── Characters/Pedestrians/
│   ├── Audio/
│   ├── UI/
│   └── Tests/
├── Source/GTBA/
│   ├── Core/
│   ├── Vehicles/
│   ├── Traffic/
│   ├── Environment/
│   └── Tests/
└── Docs/
```

Regla de nombres: prefijo por tipo de asset y nombre estable, por ejemplo `BP_Vehicle_Falcon_Player`, `BP_TrafficVehicle_Base`, `BP_TrafficLight`, `DA_Vehicle_Falcon_1978`, `SM_Falcon_Body`, `MI_Paint_Falcon_Blue`.

## 3. Subsistemas y responsabilidades

### Core
- `AGTBAGameMode`: reglas del modo de juego y spawn inicial.
- `AGTBAPlayerController`: input, pausa y cambio de cámara.
- `UGTBADataRegistry`: acceso a datos de configuración y perfiles de activos.
- `AGTBATimeOfDayController`: perfiles discretos de día y noche en el primer corte.

### Vehículos
- `AGTBAVehiclePawn`: base común de vehículos conducibles y de tráfico.
- `AGTBAPlayerVehicle`: input del jugador, cámara y HUD.
- `AGTBATrafficVehicle`: conducción por ruta y comportamiento de NPC.
- Componentes separados para audio, luces, daños visuales y estado de vehículo.
- Chaos Vehicles para el Falcon del jugador, una vez habilitado y configurado en la versión seleccionada.
- Tráfico lejano con movimiento cinemático/simplificado; no simular suspensión y fuerzas completas fuera de proximidad.

### Tráfico
- `AGTBALaneNetwork`: nodos, segmentos, sentidos, carriles y conexiones.
- `AGTBATrafficManager`: spawn, despawn, pooling, densidad y actualización por distancia.
- `AGTBATrafficVehicleAIController`: estado de conducción y seguimiento de ruta.
- `AGTBATrafficLightController`: fases, grupos de movimiento y temporización.
- `AGTBABusStop`: zona de aproximación, detención y reincorporación.
- `AGTBATrafficProfile`: densidad y composición por sector/hora.

### Mundo
- `AGTBASectorDefinition`: límites, referencias GIS y puntos de entrada/salida.
- `AGTBASpawnZone`: puntos de aparición de vehículos/peatones.
- `AGTBACollisionProxy`: colisiones simples para edificios y mobiliario.
- El primer sector se construye manualmente con escala real aproximada y luego se sustituye/ajusta con exportación GIS verificada.

## 4. Configuración inicial recomendada

- Plantilla: proyecto Games en C++ con contenido Starter mínimo o vacío.
- Plataforma inicial: Windows 64-bit.
- Render: perfil conservador, sin activar Lumen ni Nanite por defecto.
- Iluminación: luces estáticas/estacionarias donde sea posible; luz direccional y cielo simples para el ciclo día/noche inicial.
- Geometría urbana: mallas estáticas modulares, colisiones simplificadas y materiales compartidos.
- Mundo: un mapa de prueba pequeño; no activar World Partition hasta que el tamaño del mundo y las mediciones lo justifiquen.
- Física: Chaos Vehicles solo para el jugador y pruebas específicas; evitar cuerpos rígidos completos en toda la flota.
- Input: Enhanced Input si está disponible en la versión elegida; mapear acelerar, frenar/reversa, dirección, freno de mano, cámara y pausa.
- Guardado: fuera del primer prototipo salvo configuración local mínima.

Los nombres de módulos y APIs concretos se ajustarán a la versión instalada antes de generar archivos C++.

## 5. Ciclo de conducción del Falcon

1. El jugador aparece en una zona segura.
2. El vehículo recibe input de aceleración, freno y dirección.
3. La cámara sigue el vehículo con amortiguación configurable.
4. La transmisión y la respuesta de aceleración se ajustan para conducción arcade.
5. La colisión detecta impactos sin volcar el vehículo por contactos menores.
6. La cámara y el audio comunican velocidad y estado.
7. Reinicio rápido devuelve el vehículo al último punto seguro.

Parámetros ajustables, sin fijar valores hasta probar:
- masa y centro de masa;
- torque y curva de motor;
- relaciones de transmisión;
- radio de ruedas;
- fricción longitudinal/lateral;
- suspensión y amortiguación;
- sensibilidad de dirección según velocidad;
- fuerza de freno y freno de mano;
- asistencia de estabilidad arcade.

## 6. Mapa piloto

Construir una manzana o tramo corto de Palermo/Libertador, no toda la avenida. Debe contener:
- calzada con carriles y sentidos claramente definidos;
- veredas y esquinas;
- un cruce semaforizado;
- una parada de colectivo;
- edificios de volumen simplificado;
- árboles y mobiliario urbano de época;
- señalética sin marcas protegidas no autorizadas;
- puntos de control para alinear luego el GIS.

La geometría puede ser aproximada, pero debe respetar proporciones de calzada, radios de giro, ancho de veredas y distancias de frenado plausibles.

## 7. Rendimiento y memoria

Diseñar desde el comienzo para equipos modestos:
- limitar la escena piloto y la cantidad de actores activos;
- compartir materiales y meshes;
- colisiones simples;
- LOD y culling;
- pooling de tráfico;
- actualizaciones por distancia y prioridad;
- tráfico distante sin física completa;
- texturas comprimidas y resoluciones moderadas;
- evitar shaders y postprocesado costosos;
- mantener Nanite/Lumen desactivados hasta demostrar que aportan valor y que el hardware los soporta.

No se fijan objetivos de FPS ni consumo de memoria sin medición real. Registrar resolución, calidad, build/editor, versión del motor, escena, duración y hardware.

## 8. Secuencia de implementación

1. Confirmar versión instalada de Unreal y toolchain.
2. Crear proyecto C++ mínimo y verificar apertura.
3. Compilar una build vacía para Windows.
4. Añadir input y pawn de vehículo.
5. Configurar Chaos Vehicles y controles arcade.
6. Integrar Falcon blockout desde Blender.
7. Añadir cámara, audio y colisiones.
8. Construir sector urbano de prueba.
9. Añadir semáforo y red de carriles.
10. Añadir tráfico con Peugeot 504, Fiat 128 y Chevy.
11. Integrar colectivo LO 1114 y parada.
12. Añadir peatones básicos.
13. Preparar presets día/noche.
14. Medir y optimizar antes de ampliar el mapa.

## 9. Criterios de salida

- Proyecto Unreal real, con versión fijada.
- Apertura y compilación reproducibles.
- Falcon controlable con teclado y mando si el soporte se implementa.
- Colisiones y cámara estables.
- Tráfico que sigue carriles y respeta semáforos.
- Colectivo que se detiene y se reincorpora en parada.
- Variante diurna y nocturna.
- Assets con fuentes y licencias registradas.
- Informe de rendimiento medido.

## 10. Restricciones

- Presupuesto cero; no comprar plugins, modelos, sonidos ni servicios.
- No depender de APIs pagas ni de GPU remota.
- No incorporar modelos de terceros con licencia no verificada.
- No afirmar implementación ni pruebas hasta contar con archivos y resultados reproducibles.
