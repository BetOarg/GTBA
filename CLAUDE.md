# Guía de Claude para colaborar en GTBA y el Archivo Automotor Argentino

Antes de trabajar:

1. Leer AGENTS.md completo.
2. Leer archivo-automotor-argentino/README.md, PLAN-COLABORACION.md y POLITICA-CONSERVACION-REGISTROS.md.
3. Leer archivo-automotor-argentino/INVESTIGACION-PENDIENTE-INCORPORAR.md para conocer los hallazgos recientes que todavía deben cotejarse e incorporarse.
4. Consultar Assets/Vehicles/catalog.csv y los dossiers existentes antes de proponer nuevos IDs.
5. Consultar el estado actual de GitHub; no asumir que la rama, HEAD o PR siguen iguales a la última sesión.

## Alcance del proyecto

- GTBA mantiene su ambientación jugable específica en Buenos Aires de 1978.
- El Archivo Automotor Argentino es independiente del año de GTBA y cubre la circulación en Buenos Aires durante toda la década de 1970 (1970–1979).
- También incluye modelos de décadas anteriores cuando exista evidencia de que seguían circulando en CABA/AMBA durante los años setenta.
- La prioridad de investigación es la industria nacional: fabricación, ensamble/licencia y carrozado/transformación local. Los importados ya registrados se conservan como referencias secundarias.
- La fabricación o venta en Argentina no demuestra por sí sola circulación en Buenos Aires.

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

- No afirmar que un modelo circulaba en CABA solo porque se fabricó en Argentina o aparece en otra provincia.
- Los hallazgos conversacionales son pistas de investigación, no evidencia primaria. Cotejar las fuentes enlazadas antes de elevar su estado.
- No inventar medidas ni detalles de diseño a partir de una imagen sin escala.
- Mantener las fuentes y licencias separadas de los archivos de modelos 3D.
- Si una afirmación no se puede confirmar, registrarla como pendiente en lugar de completarla por intuición.
- No ampliar nuevas líneas de importados mientras existan familias nacionales relevantes pendientes.

## Entrega de cada tarea

Informar qué se consultó, qué se verificó, qué cambió, qué quedó pendiente y qué pruebas se ejecutaron. En cambios de catálogo, incluir cantidad de filas, control de IDs previos, IDs nuevos propuestos y posibles duplicados conservados. No decir “todo verde” si solo se completó una parte del flujo. No confundir commit creado con PR fusionada ni con trabajo integrado en main.
