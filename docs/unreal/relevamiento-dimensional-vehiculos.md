# Relevamiento dimensional de vehículos — Falcon y LO 1114

**Estado:** protocolo de investigación y medición. No contiene dimensiones históricas confirmadas ni modelos 3D terminados.

## Objetivo

Obtener envolventes fiables para el primer vertical slice y evitar que el blockout de calles y esquinas se diseñe alrededor de medidas inventadas. Los dos vehículos de control son el Ford Falcon sedán (CAR-001) y el chasis Mercedes-Benz LO 1114 (BUS-001), con la carrocería del colectivo registrada por separado.

## 1. Separar tres clases de dimensiones

1. **Dimensión de fábrica:** dato publicado por fabricante, manual técnico o ficha homologada, con variante y año identificados.
2. **Dimensión reconstruida:** medida obtenida de plano o fotografía calibrada; registrar método, escala y error estimado.
3. **Dimensión de juego:** medida artística para el greybox, claramente marcada como provisional. No puede presentarse como dato histórico.

La carrocería de un colectivo no queda definida por las dimensiones del chasis. Registrar batalla y cotas del chasis por separado de largo/ancho/alto exterior, voladizos, puertas y distribución de la carrocería.

## 2. Variables mínimas

### Automóviles — Falcon

- largo total, ancho de carrocería sin espejos, alto;
- distancia entre ejes;
- trocha delantera y trasera;
- voladizo delantero y trasero;
- diámetro exterior de neumático y medida de llanta;
- ángulo máximo de dirección o diámetro/radio de giro, si existe fuente;
- posición aproximada de ruedas y centro de masa solo para el modelo de física, no como dato visual histórico.

### Colectivo — LO 1114

**Chasis:**
- variante exacta, batalla, trochas, largo de chasis y configuración de ejes;
- posición de eje delantero/trasero y límites de montaje;
- medida de neumáticos si se confirma para la variante.

**Carrocería:**
- fabricante, modelo, año y evidencia de montaje sobre LO 1114;
- largo/ancho/alto exterior;
- voladizos delantero y trasero;
- altura de piso, escalones, posición y ancho de puertas;
- distancia y cantidad de ejes, ventanas y distribución interior;
- radio de giro solo si hay dato de vehículo completo o medición documentada.

No combinar una ficha de chasis de una batalla con una carrocería fotografiada sobre otra configuración.

## 3. Jerarquía de fuentes

Prioridad de búsqueda:
1. manuales, folletos técnicos y planos del fabricante;
2. documentación de homologación, registros industriales y publicaciones técnicas contemporáneas;
3. planos de carroceros y documentación de empresas de transporte;
4. fotografías fechadas, con vista ortogonal o referencias dimensionales conocidas;
5. fotografías sin escala, solo para proporciones y detalles, no para dimensiones absolutas.

Para cada fuente registrar URL, autor/editor, fecha, variante exacta, derechos/licencia y qué cotas respalda. La disponibilidad pública de una imagen no implica permiso de redistribución.

## 4. Método de reconstrucción fotográfica

- Preferir lateral/frontal/trasera ortogonales; evitar perspectivas de tres cuartos para medir.
- Confirmar que la imagen corresponde a la variante y año estudiados.
- Calibrar únicamente con una dimensión conocida y documentada del mismo vehículo/configuración.
- Corregir perspectiva solo si se dispone de información suficiente; si no, clasificar la reconstrucción como aproximada.
- Registrar resolución, recorte, puntos usados, escala aplicada y error estimado.
- No escalar una foto usando una medida tomada de otra variante sin justificar equivalencia.
- No extraer dimensiones de una imagen de video con lente/perspectiva desconocidas salvo como estimación de baja confianza.

## 5. Uso en Unreal y Blender

- Mantener las dimensiones fuente en metros en el archivo de relevamiento.
- Convertir a centímetros al preparar la escena de Blender/Unreal (1 m = 100 cm).
- Aplicar transformaciones antes de exportar.
- Definir el origen del vehículo sobre el plano del suelo, centrado entre ejes salvo que el rig requiera otro origen documentado.
- Mantener pivotes de ruedas en centros de eje.
- Separar malla visual, colisión y envolvente de barrido.
- La colisión puede simplificarse, pero no debe reducir la envolvente real de forma que permita atravesar obstáculos.
- Conservar una malla/proxy de dimensiones de referencia para comparar importaciones.

## 6. Pruebas de maniobra

Para cada vehículo registrar:
- avance recto y alineación de carril;
- giro de 90° a izquierda y derecha;
- giro en U solo si la vía lo permite;
- entrada/salida de intersección;
- detención antes de línea de parada;
- paso junto a cordón, postes y vehículos estacionados;
- colectivo: aproximación, alineación y salida de parada;
- barrido de voladizos en esquinas y obstáculos.

Un giro aprobado para el Falcon no implica que lo apruebe el LO 1114. Cada configuración de carrocería puede alterar la envolvente.

## 7. Estados de evidencia

- `PENDIENTE`: no hay dato utilizable.
- `APROXIMADO`: reconstrucción o dato de variante cercana; declarar incertidumbre.
- `VERIFICADO`: fuente primaria o técnica compatible con variante y año.
- `ARTISTICO`: valor elegido para jugabilidad; no histórico.

No promover un dato a VERIFICADO solo porque coincida con varias páginas que copian la misma fuente.

## 8. Criterios de aceptación

- Falcon: variante identificada y cotas principales con fuente o estado artístico explícito.
- LO 1114: chasis y carrocería documentados por separado y combinación histórica sustentada.
- Cada dimensión tiene fuente, método y estado.
- Las envolventes de colisión y barrido se derivan de dimensiones trazables.
- Se prueba cada vehículo por separado en la misma intersección.
- No se afirma fidelidad métrica ni maniobrabilidad validada hasta comprobar el asset en Unreal.

## 9. Plantilla

Completar `Data/Templates/vehicle-dimensions-survey.csv`. Una fila representa una variante concreta, no una familia genérica. Si una cota no está documentada, dejarla vacía y explicar el faltante en `notes`.
