# Plan de colaboración — Archivo Automotor Argentino

## Objetivo

Permitir que Bet0, Claude y ChatGPT trabajen sobre la misma base documental sin duplicar inventarios, perder fuentes ni sobrescribir cambios.

## Flujo de trabajo

## Conservación de registros e identificadores

La política obligatoria está documentada en [POLITICA-CONSERVACION-REGISTROS.md](POLITICA-CONSERVACION-REGISTROS.md). No eliminar registros ni modificar, reciclar, reasignar o renumerar IDs existentes. No fusionar posibles duplicados: conservar todos los registros y sus IDs, documentar sus relaciones y dejar la resolución pendiente. Las correcciones se realizan de forma aditiva y trazable. Antes y después de cada cambio del catálogo, verificar cantidad de filas y conjunto completo de IDs. Los registros sin evidencia suficiente permanecen con su estado de incertidumbre; no se descartan.

### 1. Inicio de sesión
- Consultar la rama activa, HEAD, PR y estado de CI.
- Leer AGENTS.md y este directorio.
- Revisar commits recientes y cambios no integrados.
- Identificar la fuente de verdad existente antes de crear archivos.

### 2. Investigación
- Priorizar documentos de fábrica, folletos, manuales, pruebas contemporáneas, avisos y fotografías fechadas.
- Usar archivos y blogs especializados como pistas y fuentes secundarias, no como sustitutos automáticos de documentación primaria.
- Registrar URL directa, autor/institución, fecha del documento, fecha de consulta y qué afirmación respalda.
- Guardar por separado datos técnicos, cronología de fabricación, mercado argentino y presencia en Buenos Aires.

### 3. Incorporación
- Buscar primero si el modelo o variante ya tiene ID.
- Si existe, ampliar su dossier y corregir el CSV solo cuando la evidencia lo justifique.
- Si no existe, proponer un ID nuevo después de comprobar el último ID de su familia.
- No duplicar un chasis por cada carrocería ni fusionar carrocerías que visualmente son distintas.
- Las configuraciones taxi, policía, ambulancia, bomberos, correo, reparto y transporte escolar deben tener evidencia propia.

### 4. Revisión cruzada
- Un agente puede investigar y redactar.
- El segundo agente revisa cronología, afirmaciones, fuentes, duplicados y licencias.
- Si hay desacuerdo, registrar ambas interpretaciones y dejar el campo PENDIENTE; no forzar consenso.
- Los cambios del catálogo deben acompañarse de un dossier o fuente suficiente.

### 5. Cierre
Cada entrega debe incluir:
- Resumen de hallazgos.
- Fuentes revisadas y afirmaciones que respaldan.
- Archivos e IDs afectados.
- Duplicados descartados.
- Incertidumbres y preguntas abiertas.
- Validaciones ejecutadas.
- Commit y rama.
- Estado VERDE / ROJO / PENDIENTE / BLOQUEADO.

## Prioridad de investigación vigente

La prioridad del Archivo Automotor Argentino es la industria nacional y la ventana histórica principal es la década de 1970 (1970–1979). No limitar la investigación a modelos lanzados en esa década: también investigar vehículos de décadas anteriores que siguieran circulando en Buenos Aires durante los años setenta, con evidencia de presencia y clasificación como parque activo, transporte público, trabajo/servicio, unidad ocasional o superviviente. En las nuevas tandas, Claude y ChatGPT deben concentrarse primero en terminales argentinas, fabricantes de menor escala, productores de motos, carroceros y transformadores locales. Los importados ya documentados se conservan como referencias secundarias; no se abren nuevas líneas extensas de investigación importada mientras existan modelos nacionales pendientes. Los vehículos de 1980 en adelante quedan fuera del núcleo de la década y, si se mantienen, deben marcarse como apéndice de continuidad.

La procedencia debe quedar clasificada como fabricación nacional, ensamble/licencia, carrozado/transformación local o importado terminado. La circulación porteña se valida por separado y nunca se deduce de la fabricación o venta.

## División sugerida de tareas

Claude:
- Investigación documental de modelos y variantes.
- Comparación de fichas y folletos.
- Identificación de diferencias de carrocería/interior.
- Propuesta de fichas y fuentes con citas.
- Revisión de consistencia del catálogo.

ChatGPT:
- Auditoría cruzada de evidencia y contradicciones.
- Control de estructura, metodología y duplicados.
- Validación de que las conclusiones no excedan las fuentes.
- Preparación de documentación interoperable y revisión de cambios.

El propietario del proyecto mantiene la decisión final sobre alcance, prioridades, merges, publicación y uso de recursos protegidos. Los agentes pueden intercambiar tareas, pero no deben asumir que una conversación privada de un agente es visible para el otro: todo dato importante debe quedar escrito en el repositorio.

## Política Git
- Trabajar en la rama de trabajo actual o en una rama nueva creada desde un HEAD verificado.
- La PR #1 está abierta y divergida; no fusionar ni intentar sincronizarla automáticamente.
- No modificar main.
- No usar force push ni rebase sobre ramas compartidas.
- Si la rama cambia mientras se trabaja, detenerse y reconciliar el estado antes de continuar.

## Entregables por modelo

Un modelo pasa de candidato a referencia lista solo cuando tiene:
- Identidad y denominación local confirmadas.
- Cronología y variante delimitadas.
- Evidencia técnica y visual.
- Evidencia de circulación porteña o una etiqueta explícita de incertidumbre.
- Dimensiones con fuente y método.
- Registro de derechos de las referencias.
- Lista de detalles exteriores e interiores pendientes.

Un modelo pasa a producción 3D solo después de que el dossier defina una unidad patrón. Un blockout no es una réplica final.
