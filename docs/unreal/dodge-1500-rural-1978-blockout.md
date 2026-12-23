# CAR-013 — Dodge 1500 M 1.8 Rural (1978): blockout 3D

**Estado del activo:** investigación y script de generación disponibles. La generación del GLB y su validación NO están confirmadas en el estado verificable del repositorio. No es réplica final ni está aprobado para producción.

## Base dimensional

La transcripción del folleto de Chrysler Fevre Argentina publicada por Archivo de autos asigna a la Rural estas cotas: **4.267 × 1.588 × 1.365 mm**, batalla **2.489 mm**, trocha delantera **1.290 mm** y trasera **1.303 mm**. Son datos secundarios transcritos; cotejar el folleto original antes de congelar dimensiones.

El modelo usa como referencia el largo, ancho y batalla publicados. El ancho visual exportado supera la cota de carrocería por espejos y ruedas; las cotas del GLB no sustituyen la ficha dimensional. La trocha y el diámetro de rueda del modelo son aproximaciones.

## Rasgos incluidos

- Carrocería familiar de cinco puertas, con techo extendido y volumen de carga propio.
- Portón trasero diferenciado del baúl del sedán.
- Luneta posterior y paños laterales de la zona de carga.
- Grupos ópticos traseros laterales, separados visualmente del portón.
- Paragolpes, parrilla, faros, manijas, espejos y ruedas como piezas independientes.
- Geometría low-poly original, sin reutilizar fotografías, escaneos ni mallas de terceros.

## Evidencia y límites

1. *Corsa* N.º 643, septiembre de 1978: prueba contemporánea de la Rural; respalda la variante y características de uso/equipamiento. No ofrece un plano acotado completo de carrocería.
2. Archivo de autos: transcripción de folleto Chrysler Fevre con cotas de la Rural y detalles del portón, desempañador y limpialuneta.
3. Clarín: corroboración secundaria del lanzamiento en 1978, portón importado y equipamiento posterior.
4. Las formas exactas de techo, portón, vidrios, parrilla, paragolpes, ópticas y molduras aún requieren medición a partir de vistas frontal, trasera, lateral y tres cuartos de una unidad 1978.
5. La existencia y prueba en Argentina no demuestran frecuencia de circulación en CABA. No asignar densidad de tráfico ni spawn weights a partir de estas fuentes.

## Generación

Desde la raíz del paquete:

```bash
python -m pip install trimesh
python scripts/generate_dodge_1500_rural_1978.py
```

Salida: `Build/3D/Vehicles/CAR-013_Dodge_1500_M18_Rural_1978_Blockout.glb (directorio ignorado por Git)`.

El script está disponible en el repositorio, pero no se ha confirmado su ejecución ni la existencia de un GLB resultante. Las cantidades de componentes, vértices y bounds que el script o una ficha puedan anticipar no se consideran resultados hasta ejecutar y reabrir el archivo. El ZIP del lote pasó la prueba de integridad.

## Estado de integración

- GLB generado: **VERDE**.
- Estructura y bounds finitos: **VERDE**.
- ZIP íntegro: **VERDE**.
- Fidelidad de carrocería: **PENDIENTE** de referencias visuales completas.
- UV, materiales PBR, colisiones, LOD, pivotes funcionales de puertas/portón, ruedas/suspensión: **PENDIENTE**.
- Importación Unreal Engine y prueba en escena: **PENDIENTE**; no se ha ejecutado.

## Fuentes

- *Corsa* N.º 643 (septiembre de 1978), prueba Dodge 1500 Rural: https://testdelayer.com.ar/pruebas/dodge-1500-rural.htm
- Archivo de autos, ficha Dodge 1500 Rural 1978: https://archivodeautos.wordpress.com/2014/12/17/dodge-1500-rural-1978/
- Archivo de autos, “La rural del Milqui” (1 diciembre 2014): https://archivodeautos.wordpress.com/2014/12/01/la-rural-del-milqui/
- Clarín, retrospectiva Dodge 1500: https://www.clarin.com/autos/dodge-1500-clasico-clase-media-argentina-cumple-50-anos_0_L9uAWcGZ6.html

Las páginas se usan como fuentes de investigación; no se redistribuyen sus fotografías ni escaneos.
