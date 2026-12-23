# Contrato de red vial y carriles para el tráfico

**Estado:** contrato de datos y fixture sintético de validación. No es un trazado real de Palermo ni una red de circulación ya implementada en Unreal.

## Modelo

La red es un grafo dirigido compuesto por:
- nodos de conexión, spawn, despawn y control;
- segmentos de carril con geometría local, ancho y clases de vehículo admitidas;
- conexiones explícitas entre carriles;
- semáforos asociados a un nodo y a sus carriles de entrada;
- paradas vinculadas a un carril y a una posición relativa.

El contrato se encuentra en [lane-network.schema.json](../../Data/Schemas/lane-network.schema.json). El ejemplo [lane-network-synthetic.json](../../Data/Examples/lane-network-synthetic.json) usa coordenadas inventadas y se etiqueta como fixture; no debe importarse como mapa de Palermo.

## Reglas de integridad

El validador comprueba:
1. Conformidad con JSON Schema Draft 2020-12.
2. Identificadores únicos por tipo de entidad.
3. Referencias existentes entre nodos, carriles, conexiones, semáforos y paradas.
4. Continuidad: el carril de salida y el de llegada de una conexión comparten nodo.
5. Coincidencia de extremos de la polilínea con los nodos dentro de una tolerancia técnica de 1 cm.
6. Semáforos controlan carriles que efectivamente llegan al nodo indicado.
7. Paradas referencian carriles existentes.

La tolerancia de 1 cm es una regla de consistencia del dato local, no una afirmación de precisión geográfica. No usar coordenadas geográficas directamente como metros locales.

## Construcción del mapa piloto

Cuando se cree la red real de Palermo:
- dibujar carriles manualmente sobre el blockout revisado;
- distinguir sentido, giros permitidos y restricciones;
- usar un origen local medido o una base artística declarada;
- registrar fuente y licencia de cualquier geometría externa;
- verificar a mano las maniobras del Falcon y del LO 1114;
- no convertir ejes viales GIS automáticamente en carriles jugables;
- separar temporización artística de semáforos de datos históricos.

## Integración prevista en Unreal

El importador podrá convertir nodos y polilíneas en splines/actores de carril, conexiones en transiciones y señales/paradas en actores de control. La clase de importador y el formato final se fijarán al confirmar la versión de Unreal. Hasta entonces el contrato es independiente del motor.

## Criterio de aceptación

La red real del vertical slice se acepta cuando todas las referencias pasan el validador, cada ruta requerida tiene continuidad, no hay conexiones huérfanas, los semáforos controlan movimientos correctos y el Falcon/colectivo completan las maniobras de prueba sin bloqueos. La prueba dentro de Unreal sigue pendiente.
