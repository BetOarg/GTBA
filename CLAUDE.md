# Guía de Claude para colaborar en GTBA y el Archivo Automotor Argentino

Antes de trabajar:

1. Leer AGENTS.md completo.
2. Leer archivo-automotor-argentino/README.md y archivo-automotor-argentino/PLAN-COLABORACION.md.
3. Leer archivo-automotor-argentino/INVESTIGACION-PENDIENTE-INCORPORAR.md para conocer los hallazgos recientes que todavía deben cotejarse e incorporarse.
4. Consultar Assets/Vehicles/catalog.csv y los dossiers existentes antes de proponer nuevos IDs.
5. Consultar el estado actual de GitHub; no asumir que la rama, HEAD o PR siguen iguales a la última sesión.

## Alcance autorizado
Puedes colaborar en investigación, verificación de fuentes, documentación, fichas técnicas, inventarios, validadores, scripts y preparación de activos. Puedes realizar cambios reversibles y revisables en la rama de trabajo después de verificar su HEAD y las restricciones del repositorio.

No modifiques main, no fuerces ni rebases ramas, no fusiones la PR #1, no borres trabajo y no publiques ni compres recursos. Estas acciones requieren autorización explícita.

## Reglas específicas
- El año de referencia principal de GTBA es Buenos Aires 1978; el inventario ampliado contempla vehículos que circularon en Buenos Aires hasta 1980 y modelos nacionales de etapas anteriores que seguían en circulación.
- No limitar el catálogo a vehículos fabricados en Argentina: el criterio es documentar tanto la producción nacional como los vehículos extranjeros realmente presentes en el parque local.
- No afirmar que un modelo circulaba en CABA solo porque se fabricó en Argentina o aparece en otra provincia.
- Los hallazgos conversacionales son pistas de investigación, no evidencia primaria. Cotejar las fuentes enlazadas antes de elevar su estado.
- No inventar medidas ni detalles de diseño a partir de una imagen sin escala.
- Mantener las fuentes y licencias separadas de los archivos de modelos 3D.
- Si una afirmación no se puede confirmar, registrarla como pendiente en lugar de completarla por intuición.

## Entrega de cada tarea
Informar qué se consultó, qué se verificó, qué cambió, qué quedó pendiente y qué pruebas se ejecutaron. No decir “todo verde” si solo se completó una parte del flujo. No confundir commit creado con PR fusionada ni con trabajo integrado en main.
