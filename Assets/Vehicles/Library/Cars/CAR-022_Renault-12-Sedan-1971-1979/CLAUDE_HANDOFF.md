# Claude handoff — CAR-022 Renault 12 sedán argentino

## Propósito

Continuar la investigación y futura creación del activo histórico del Renault 12 sedán argentino para GTBA (Buenos Aires aproximada, 1978), conservando evidencia y decisiones sin inventar detalles.

## Reglas del proyecto que debes respetar

1. Consultar GitHub, rama, HEAD, PR y diferencias con `main` antes de cualquier escritura.
2. Trabajar solo en una rama de trabajo; no editar ni sincronizar `main`.
3. Mantener este PR en borrador y sin fusionar salvo autorización expresa del usuario.
4. No borrar ni renumerar IDs. CAR-022 es permanente.
5. Investigar referencias históricas/visuales únicamente en páginas y fuentes argentinas.
6. No copiar fotos, folletos, planos, logos, sonidos ni modelos 3D protegidos sin licencia/permiso compatible.
7. Separar datos de fábrica, prensa contemporánea, fuentes secundarias, anuncios de vendedores y observación de sobrevivientes.
8. El criterio de inclusión no exige probar la presencia de una unidad individual en CABA/AMBA.
9. Un GLB genérico, blockout o proxy no es una réplica histórica. No marcar `ready` sin geometría original, GLB validado, importación Unreal y QA documentados.
10. Toda afirmación relevante debe conservar fuente, fecha de consulta, nivel de evidencia y limitaciones.

## Estado actual

- ID: CAR-022.
- Familia: Renault 12 sedán argentino, versiones TL/TS según año.
- Estado catálogo: `research`.
- Estado activo: no existe mesh/GLB validado.
- PR: documentación solamente.
- Break: CAR-115, registro separado.
- Alpine 1978: CAR-116, registro separado.
- No reutilizar ni mezclar geometría de la Break o Alpine con la berlina estándar.

## Decisiones de identidad y cronología

- Inicio de fabricación nacional: 1970-11-02 (Autohistoria).
- Presentación comercial: 1971-05-05 en Buenos Aires.
- La primera serie argentina tenía ventiletes delanteros y uñas/defensas de paragolpes.
- Restyling nacional de 1976: sin ventiletes, paragolpes revisados, ópticas traseras mayores, marco negro, rejillas nuevas en pilar C e interior actualizado.
- La configuración 1978 debe partir de esa segunda serie.
- La Break se mantiene separada en CAR-115.
- El Alpine de 1978 se mantiene separado en CAR-116.

## Contradicción que no debes resolver por inferencia

La cilindrada/potencia del TL posterior al restyling está publicada de forma contradictoria:

- Corsa 577 (junio de 1977), en publicidad de lanzamiento TL: 1.289 cm³, carburador de una boca/retorno y 68 HP SAE a 5.500 rpm.
- Corsa 582 (julio de 1977) compara el TS 1.400 con un TL 1.300 y dice que el nuevo diseño de trompa/cola también se extendió al TL de 1.300.
- Autocosmos 2025 atribuye TL 1.400/60 CV y TS 1.400/74 CV desde 1976.
- AutoWeb 2021 resume motores 1.4 de 57 y 74 CV, sin fijar de forma clara la norma en ese pasaje.
- Archivo de autos transcribe un folleto Renault Argentina de mediados de los 80 con TL M1400 57 CV; no es evidencia para 1978.

No elegir una cifra única. Buscar manual de taller, manual de usuario, folleto de ventas, lista de precios o documentación de homologación Renault Argentina 1977–1978.

## Fuentes argentinas ya consultadas

Ver `References/manifest.csv` para URL, tipo, fecha, alcance, límites y derechos.

Fuentes de mayor valor:
- Test del Ayer / Corsa 277 (agosto 1971): prueba y ficha de la primera serie.
- Test del Ayer / Corsa 582 (julio 1977): prueba del TS 1.400 y descripción del restyling.
- Test del Ayer / reproducción de Corsa 577 (junio 1977): aviso de lanzamiento TL.
- Test del Ayer / Corsa 624 (mayo 1978): Alpine, exclusivamente CAR-116.
- Autohistoria: cronología de producción y lanzamiento.
- Autoweb y Autocosmos: retrospectivas nacionales.
- Archivo de autos: folleto posterior TL; no trasladar sus datos a 1978.
- ArCar, RosarioGarage y MercadoLibre Argentina: localizadores visuales de unidades sobrevivientes, no especificaciones de fábrica.

## Evidencia que falta

1. Manual/folleto Renault Argentina del TL/TS 1978.
2. Resolver motor TL 1978: 1.289 o 1.397 cm³ y potencia con norma.
3. Cotas exactas de la carrocería restyling.
4. Fotos identificadas de TL/TS estándar 1978: frente, cola, laterales, interior y vano.
5. Paleta/códigos de pintura 1978.
6. Despiece o manual de carrocería segunda serie.

Si no aparece una referencia, deja constancia expresa de la búsqueda y resultado: `SIN REFERENCIA VERIFICABLE`. No inventes fuente ni rellenes el vacío con modelos extranjeros.

## Próximas tareas

1. Buscar material de Renault Argentina, concesionarios argentinos, clubes argentinos y hemerotecas nacionales para TL/TS 1977–1978.
2. Buscar en clubes y archivos de marca fotos de unidades originales, identificando fecha, versión y posibles restauraciones.
3. Ampliar búsqueda en MercadoLibre Argentina, ArCar, RosarioGarage y los portales clásicos argentinos. Abrir cada publicación antes de registrar fotos/ángulos; no inferir que un resultado de búsqueda es una foto inspeccionada.
4. Cotejar si el TL 1978 seguía con 1.289 cm³ y si existió transición de motor durante el año.
5. Actualizar este handoff y el manifest con cada nueva fuente.
6. Solo después de cerrar identidad y cotas, preparar blockout separado de TL/TS; no generar GLB histórico hasta validar proporciones y detalles.

## Criterio de aceptación

- README y manifest concuerdan.
- Toda discrepancia sigue visible.
- No se incorporaron imágenes de terceros sin derechos.
- No se cambió el catálogo ni ningún ID.
- Estado sigue `research` hasta resolver los faltantes y superar validación de activo.


## Criterio 3D visual actualizado
- Separar modelos por diferencias estéticas verificables, no por cilindrada, potencia, carburación, caja u otros cambios mecánicos invisibles.
- Mantener y actualizar 3D_VISUAL_VARIANTS.md.
- Para el TL estándar 1978, declarar SIN REFERENCIA VISUAL ARGENTINA SUFICIENTE hasta localizar fotos argentinas identificables; no usar Alpine o unidades 1980s como sustitutos.
- Preferir carrocería base compartida con kits para cambios menores; mallas separadas para chapa/carrocería distinta.
