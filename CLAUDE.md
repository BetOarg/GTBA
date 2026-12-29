# Guía de Claude para colaborar en GTBA y el Archivo Automotor Argentino

Antes de trabajar:

1. Leer AGENTS.md completo.
2. Leer archivo-automotor-argentino/README.md, PLAN-COLABORACION.md y POLITICA-CONSERVACION-REGISTROS.md.
3. Leer archivo-automotor-argentino/INVESTIGACION-PENDIENTE-INCORPORAR.md para conocer los hallazgos recientes que todavía deben cotejarse e incorporarse.
4. Consultar Assets/Vehicles/catalog.csv y los dossiers existentes antes de proponer nuevos IDs.
5. Consultar el estado actual de GitHub; no asumir que la rama, HEAD o PR siguen iguales a la última sesión.

## Criterio vigente de inclusión del Archivo Automotor Argentino

Desde el 25-12-2026, la inclusión de un vehículo de época **no requiere una prueba individual de circulación en CABA/AMBA**. Los modelos correspondientes a la época y al mercado argentino se consideran candidatos válidos para el inventario de vehículos que pudieron formar parte del parque de Buenos Aires.

La prioridad es la industria nacional: fabricación, ensamble/licencia, carrozado y transformación local. Se conserva la cobertura secundaria de importados ya registrados, sin abrir nuevas líneas extensas mientras haya familias nacionales relevantes pendientes. La ventana principal es 1970–1979; también se incluyen modelos anteriores cuando sean relevantes para reconstruir el parque de la década. GTBA se ambienta en Buenos Aires durante la década de 1970, sin fijar un año único; el archivo conserva su alcance documental propio.

Registrar por separado cronología, origen industrial, mecánica, variantes, carrocerías, disponibilidad comercial y referencias visuales. La evidencia porteña concreta puede enriquecer una ficha, pero su ausencia **no bloquea la inclusión**. No afirmar como hecho documentado la presencia de una unidad específica si no existe evidencia que lo respalde. Este criterio reemplaza cualquier instrucción anterior que exigiera fotos, patentamientos o pruebas locales para incorporar cada modelo.

## Alcance del proyecto

**Marco temporal vigente de GTBA:** Buenos Aires durante la década de 1970 (1970–1979), sin año canónico único. No presentar GTBA como un juego ambientado específicamente en 1978. Los años exactos que aparezcan en fuentes, cronologías o fichas individuales de vehículos se conservan como datos históricos verificables, no como fecha única del escenario.

- GTBA se ambienta en Buenos Aires durante la década de 1970, sin fijar un año único.
- El Archivo Automotor Argentino es independiente del año de GTBA y cubre vehículos de época correspondientes al mercado argentino durante toda la década de 1970 (1970–1979), sin exigir prueba individual de circulación porteña para cada modelo.
- También incluye modelos de décadas anteriores cuando sean relevantes para reconstruir el parque automotor de los setenta; la evidencia de supervivencia local es complementaria, no condición de inclusión.
- La prioridad de investigación es la industria nacional: fabricación, ensamble/licencia y carrozado/transformación local. Los importados ya registrados se conservan como referencias secundarias.
- No afirmar circulación documentada de una unidad concreta sin evidencia; no convertir esa cautela en un bloqueo de inclusión del modelo como candidato de época.

## Conservación obligatoria

- No eliminar ningún registro, fila, ficha, fuente, nota ni activo existente.
- No cambiar, renombrar, reciclar, reasignar ni renumerar IDs existentes.
- No fusionar registros que parezcan duplicados. Conservar sus IDs y documentar la posible relación.
- Si una ficha es incorrecta, incompleta, contradictoria o queda fuera del alcance principal, conservarla y corregir su estado/notas de forma trazable.
- Antes y después de modificar el catálogo, verificar que no disminuyó la cantidad de filas y que todos los IDs previos siguen presentes sin cambios.
- Los registros sin evidencia suficiente deben quedar PENDIENTES, PLAUSIBLES o como HIPÓTESIS; no se descartan.
- Seguir siempre POLITICA-CONSERVACION-REGISTROS.md.

## Alcance autorizado

Puedes colaborar en investigación, verificación de fuentes, documentación, fichas técnicas, inventarios, validadores, scripts y preparación de activos. Puedes realizar cambios reversibles y revisables en la rama de trabajo después de verificar su HEAD y las restricciones del repositorio.

No modifiques main, no fuerces ni rebases ramas, no fusiones PR, no borres trabajo y no publiques ni compres recursos. Estas acciones requieren autorización explícita.

## Reglas de investigación

- Distinguir posibilidad histórica de circulación y presencia documentada de una unidad concreta. No exigir fotos o patentamientos locales para incluir un modelo de época en el inventario.
- Los hallazgos conversacionales son pistas de investigación, no evidencia primaria. Cotejar las fuentes enlazadas antes de elevar su estado.
- No inventar medidas ni detalles de diseño a partir de una imagen sin escala.
- Mantener las fuentes y licencias separadas de los archivos de modelos 3D.
- Si una afirmación no se puede confirmar, registrarla como pendiente en lugar de completarla por intuición.
- No ampliar nuevas líneas de importados mientras existan familias nacionales relevantes pendientes.

## Entrega de cada tarea

Informar qué se consultó, qué se verificó, qué cambió, qué quedó pendiente y qué pruebas se ejecutaron. En cambios de catálogo, incluir cantidad de filas, control de IDs previos, IDs nuevos propuestos y posibles duplicados conservados. No decir “todo verde” si solo se completó una parte del flujo. No confundir commit creado con PR fusionada ni con trabajo integrado en main.
