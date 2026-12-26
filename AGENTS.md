# Instrucciones comunes para agentes — GTBA

Estas reglas se aplican a todo el repositorio y a cualquier agente que colabore.

## Protección del trabajo
- Antes de cada sesión de escritura, consultar el estado real de GitHub: rama, HEAD, PR y diferencias con main.
- Trabajar únicamente en una rama de trabajo explícitamente indicada. Nunca desarrollar directamente en main.
- No modificar, sincronizar, rebasar, forzar ni fusionar main por iniciativa propia.
- La PR #1 de GTBA está abierta y divergida respecto de main. No intentar resolver esa divergencia ni fusionarla sin autorización explícita del propietario.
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
- La producción nacional o una foto de otra provincia no demuestra circulación en CABA.
- Distinguir fuente primaria, fuente contemporánea, archivo fotográfico, fuente secundaria y testimonio retrospectivo.
- Cada afirmación relevante debe apuntar a una fuente identificable y conservar fecha de consulta.
- Marcar las conclusiones como VERIFICADO, DOCUMENTADO, PLAUSIBLE, HIPÓTESIS o PENDIENTE. No elevar un dato de nivel sin nueva evidencia.
- Corregir contradicciones de forma explícita y conservar la razón de la corrección.

## Derechos y procedencia
- Acceso público no significa licencia abierta.
- Registrar autor/organización, URL, fecha, licencia, restricciones, jurisdicción y usos permitidos.
- No incorporar ni redistribuir fotos, planos, manuales, logos, sonidos o modelos 3D protegidos sin permiso o licencia compatible.
- No inferir que una licencia de una página cubre todo el sitio o todos sus archivos.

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
8. No fusionar PR, publicar releases, gastar dinero ni realizar acciones externas irreversibles sin autorización expresa.

## Idioma
Documentación principal en español rioplatense claro. Conservar nombres comerciales, términos técnicos y títulos originales de fuentes.
