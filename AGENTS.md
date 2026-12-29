# Instrucciones comunes para agentes — GTBA

Estas reglas se aplican a todo el repositorio y a cualquier agente que colabore.

## Criterio vigente de inclusión del Archivo Automotor Argentino

Desde el 25-12-2026, la inclusión de un vehículo de época **no requiere una prueba individual de circulación en CABA/AMBA**. Los modelos correspondientes a la época y al mercado argentino se consideran candidatos válidos para el inventario de vehículos que pudieron formar parte del parque de Buenos Aires.

La prioridad es la industria nacional: fabricación, ensamble/licencia, carrozado y transformación local. Se conserva la cobertura secundaria de importados ya registrados, sin abrir nuevas líneas extensas mientras haya familias nacionales relevantes pendientes. La ventana principal es 1970–1979; también se incluyen modelos anteriores cuando sean relevantes para reconstruir el parque de la década. GTBA se ambienta en Buenos Aires durante la década de 1970, sin fijar un año único; ese marco no limita el alcance documental del archivo.

Registrar por separado cronología, origen industrial, mecánica, variantes, carrocerías, disponibilidad comercial y referencias visuales. La evidencia porteña concreta puede enriquecer una ficha, pero su ausencia **no bloquea la inclusión**. No afirmar como hecho documentado la presencia de una unidad específica si no existe evidencia que lo respalde. Este criterio reemplaza cualquier instrucción anterior que exigiera fotos, patentamientos o pruebas locales para incorporar cada modelo.

## Marco temporal vigente de GTBA

La ambientación del juego es **Buenos Aires durante la década de 1970 (1970–1979)**. No fijar 1978 ni ningún otro año como fecha canónica del juego. Los años exactos de fabricación, lanzamiento, pruebas periodísticas, fotografías, mapas o documentos deben conservarse cuando sean datos históricos de la fuente; no convertirlos en el año único de ambientación.

## Protección del trabajo
- Antes de cada sesión de escritura, consultar el estado real de GitHub: rama, HEAD, PR y diferencias con main.
- Trabajar únicamente en una rama de trabajo explícitamente indicada. Nunca desarrollar directamente en main.
- No modificar, sincronizar, rebasar, forzar ni fusionar main por iniciativa propia.
- La PR #1 de GTBA fue fusionada el 24-12-2026. Cualquier instrucción histórica que la describa como abierta o divergida está obsoleta; verificar siempre el estado actual de GitHub antes de actuar sobre una PR.
- Antes de actualizar una referencia Git, usar una operación con expected SHA/lease. Si falla, detenerse, volver a inspeccionar y no reintentar a ciegas.
- No usar create_file si el conector no garantiza la rama indicada. Para nuevos archivos, preferir Git Data API con árbol basado en el tree SHA del HEAD y actualización de referencia con expected SHA.
- No borrar ramas, archivos, activos ni historial sin autorización expresa.

## Conservación de registros e identificadores
- Cumplir [POLITICA-CONSERVACION-REGISTROS.md](archivo-automotor-argentino/POLITICA-CONSERVACION-REGISTROS.md) en toda modificación del catálogo o la investigación.
- No eliminar registros existentes ni cambiar, reciclar, reasignar o renumerar IDs existentes.
- No fusionar registros aparentemente duplicados: conservar ambos IDs, documentar la relación y dejar la resolución pendiente.
- Corregir mediante cambios aditivos y trazables. Los datos refutados se marcan y explican; no se borran.
- Antes y después de cada cambio del catálogo, comprobar cantidad de filas, conjunto de IDs y que los IDs anteriores permanecen intactos.

## Veracidad y evidencia
- No inventar modelos, variantes, años, dimensiones, motorizaciones, carrocerías, matrículas, colores, operadores, recorridos ni presencia en Buenos Aires.
- Separar siempre: fecha de fabricación, comercialización, disponibilidad en Argentina, circulación posible y presencia documentada en CABA/AMBA.
- La producción nacional o una foto de otra provincia no demuestra por sí sola la presencia documentada de una unidad concreta en CABA; esa prueba no es requisito para incluir un modelo de época como candidato del archivo.
- Distinguir fuente primaria, fuente contemporánea, archivo fotográfico, fuente secundaria y testimonio retrospectivo.
- Cada afirmación relevante debe apuntar a una fuente identificable y conservar fecha de consulta.
- Marcar las conclusiones como VERIFICADO, DOCUMENTADO, PLAUSIBLE, HIPÓTESIS o PENDIENTE. No elevar un dato de nivel sin nueva evidencia.
- Corregir contradicciones de forma explícita y conservar la razón de la corrección.
- Para todo GTBA, las búsquedas de imágenes y referencias históricas/visuales se limitarán a páginas y fuentes de Argentina.
- MercadoLibre Argentina se utilizará como fuente visual complementaria de unidades supervivientes en todas las familias del catálogo. Sus anuncios no validan por sí solos año-modelo, originalidad ni especificaciones de fábrica; cotejar con documentación argentina histórica/técnica y registrar la fecha de consulta, el título, año declarado, ubicación general, vistas y posibles modificaciones. Aplicar [la política de referencias fotográficas](docs/politica-referencias-fotograficas-vehiculos-argentinos.md).

## Derechos y procedencia
- Acceso público no significa licencia abierta.
- Registrar autor/organización, URL, fecha, licencia, restricciones, jurisdicción y usos permitidos.
- No incorporar ni redistribuir fotos, planos, manuales, logos, sonidos o modelos 3D protegidos sin permiso o licencia compatible.
- No inferir que una licencia de una página cubre todo el sitio o todos sus archivos.
- Las fotografías de anuncios de MercadoLibre son referencias de observación; no descargarlas, incorporarlas al juego ni redistribuirlas sin autorización o licencia compatible.

## Catálogo y producción 3D
- Assets/Vehicles/catalog.csv es el catálogo maestro vigente de GTBA. Antes de añadir un modelo, revisar IDs y variantes existentes para evitar duplicados.
- Los IDs existentes son permanentes; los huecos de numeración no se reutilizan. Los IDs nuevos se asignan solo después de comprobar el último ID de su familia.
- Separar modelo base, generación/año, variante, carrocería y configuración de servicio.
- Un cambio de pintura no convierte una berlina en taxi, patrullero, ambulancia o autobomba: registrar la configuración funcional y sus referencias.
- Diferenciar investigación, blockout, modelado, exportación, integración, QA y validación.
- Un proxy, concepto o GLB genérico no es una réplica histórica.
- No declarar un modelo, escena, build, prueba o integración como terminado sin archivo/ejecución verificable.

## Flujo de colaboración
1. Leer README, documentos de alcance y estado antes de investigar o editar.
2. Hacer auditoría breve del estado actual y definir el alcance de la tarea.
3. Investigar y registrar fuentes junto a cada afirmación.
4. Comprobar catálogo y documentación existente antes de crear archivos o filas.
5. Hacer cambios pequeños y revisables en la rama de trabajo.
6. Validar enlaces, formato, IDs, CSV/JSON y pruebas aplicables.
7. Cerrar con archivos modificados, commit/HEAD, pruebas ejecutadas, estado VERDE/ROJO/PENDIENTE/BLOQUEADO y limitaciones.
8. Cada nuevo dossier de vehículo debe incluir CLAUDE_HANDOFF.md en su carpeta. Debe resumir restricciones del proyecto, archivos fuente, evidencia confirmada y límites, decisiones de variantes, derechos, pendientes y pasos concretos para que Claude u otro agente continúe sin rehacer ni contradecir el trabajo. Actualizarlo cuando cambie una decisión o aparezca evidencia nueva.
8. No fusionar PR, publicar releases, gastar dinero ni realizar acciones externas irreversibles sin autorización expresa.

## Idioma
Documentación principal en español rioplatense claro. Conservar nombres comerciales, términos técnicos y títulos originales de fuentes.

## Variantes 3D: criterio visual obligatorio
- Las variantes 3D se determinan por diferencias estéticas verificables en carrocería, faros, parrilla, paragolpes, ópticas, cristales, molduras, llantas, emblemas o interior visible.
- No crear otro modelo 3D por cilindrada, potencia, carburador, caja, diferencial u otra diferencia mecánica que no altere la apariencia.
- Si la carrocería es común y cambian solo piezas pequeñas, preferir una base compartida con kits visuales intercambiables; reservar mallas separadas para carrocerías o estampados distintos.
- Toda variante visual debe identificar la pieza, años, fuente argentina, vistas efectivamente verificadas y nivel de confianza. Si falta evidencia: SIN REFERENCIA VISUAL ARGENTINA SUFICIENTE y estado PENDIENTE; nunca inferir el aspecto.
- La hoja de identidad visual, no la ficha mecánica, es el requisito previo para decidir cuántos modelos 3D producir. Ver archivo-automotor-argentino/CRITERIO-VARIANTES-VISUALES-3D.md.
