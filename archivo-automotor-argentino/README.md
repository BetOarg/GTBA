# Archivo Automotor Argentino

## Criterio vigente de inclusión del Archivo Automotor Argentino

Desde el 25-12-2026, la inclusión de un vehículo de época **no requiere una prueba individual de circulación en CABA/AMBA**. Los modelos correspondientes a la época y al mercado argentino se consideran candidatos válidos para el inventario de vehículos que pudieron formar parte del parque de Buenos Aires.

La prioridad es la industria nacional: fabricación, ensamble/licencia, carrozado y transformación local. Se conserva la cobertura secundaria de importados ya registrados, sin abrir nuevas líneas extensas mientras haya familias nacionales relevantes pendientes. La ventana principal es 1970–1979; también se incluyen modelos anteriores cuando sean relevantes para reconstruir el parque de la década. GTBA conserva su ambientación jugable específica en 1978, pero ese año no limita el archivo.

Registrar por separado cronología, origen industrial, mecánica, variantes, carrocerías, disponibilidad comercial y referencias visuales. La evidencia porteña concreta puede enriquecer una ficha, pero su ausencia **no bloquea la inclusión**. No afirmar como hecho documentado la presencia de una unidad específica si no existe evidencia que lo respalde. Este criterio reemplaza cualquier instrucción anterior que exigiera fotos, patentamientos o pruebas locales para incorporar cada modelo.

## Propósito

Base de conocimiento histórica, técnica y visual de vehículos vinculados con Argentina, diseñada para reutilizarse en distintos proyectos: videojuegos, simuladores, museos virtuales, documentación, restauración, investigación y bibliotecas 3D.

GTBA es el primer consumidor de esta investigación, no su límite. El archivo debe poder separarse en el futuro como repositorio independiente sin depender de Unreal Engine ni de una plataforma de IA.

## Alcance

- Cobertura de vehículos fabricados o carrozados en Argentina.
- También conserva vehículos importados correspondientes a la época y al mercado argentino como referencias secundarias; no se exige prueba individual de circulación porteña para incluirlos como candidatos.
- Automóviles, coupés, rurales, taxis, camionetas, utilitarios, furgones, camiones, colectivos, minibuses, motocicletas, motonetas, ciclomotores, vehículos de emergencia, servicio público, transporte y maquinaria.
- **Ventana histórica principal: década de 1970 (1-1-1970 a 31-12-1979).** Se incluyen en el inventario los modelos de época correspondientes al mercado argentino; no se exige prueba individual de circulación en Buenos Aires para incluir cada modelo.
- **Incluye vehículos de décadas anteriores** cuando sean relevantes para reconstruir el parque de los setenta. Se puede documentar su supervivencia local, pero no es requisito de inclusión ni se presume su frecuencia.
- Los vehículos presentados o fabricados en 1970–1979 pueden incorporarse como candidatos de época sin prueba individual de presencia local.
- Los modelos posteriores a 1979 quedan fuera de la ventana principal; pueden anotarse en un apéndice de continuidad si resultan relevantes, sin mezclarlos con el inventario de la década.
- GTBA es uno de los proyectos consumidores y conserva su escenario jugable particular en Buenos Aires de 1978. Ese año no limita el alcance temporal del Archivo Automotor Argentino.
- La presencia local, la frecuencia y la configuración de cada unidad se investigan por separado.

## Prioridad de investigación

La prioridad principal es la industria nacional argentina. Se investigan primero los vehículos fabricados, ensamblados bajo licencia, carrozados o transformados en el país, incluyendo terminales grandes, fabricantes de menor escala, carroceros, talleres y productores de motocicletas.

Los importados correspondientes a la época y al mercado argentino se conservan como categoría secundaria de contexto histórico, sin desplazar la prioridad de la industria nacional. La importación, publicidad, representación comercial o venta no demuestra la presencia documentada de una unidad concreta ni su frecuencia; esa cautela no bloquea la inclusión del modelo como candidato de época. No se debe ampliar la línea importada mientras queden familias, modelos o variantes nacionales relevantes sin documentar.

Cada ficha debe indicar explícitamente su vínculo industrial con Argentina:
- **Fabricación nacional:** producción local del vehículo o modelo.
- **Ensamble/licencia:** fabricación o montaje local bajo licencia o con componentes importados.
- **Carrozado/transformación nacional:** chasis o conjunto base sobre el que una firma argentina produjo una carrocería o adaptación identificable.
- **Importado:** vehículo terminado de origen extranjero, conservado como referencia secundaria cuando corresponda a la época y al mercado argentino; la prueba porteña individual no es requisito de inclusión.

## Estado de alojamiento

Este directorio se incorpora inicialmente dentro del repositorio GTBA, en la rama feat/project-foundation. Es una estructura autocontenida y preparada para una futura extracción a un repositorio propio. No se ha creado todavía un repositorio separado ni se ha fusionado la PR #1.

## Fuentes de verdad actuales

Hasta que se realice la separación del repositorio:

- Catálogo de vehículos: ../Assets/Vehicles/catalog.csv
- Biblioteca y dossiers: ../Assets/Vehicles/Library/
- Inventario histórico: ../docs/inventario-historico-vehiculos-argentinos-hasta-1979.md
- Alcance del inventario: ../docs/alcance-inventario-vehiculos-buenos-aires-hasta-1980.md
- Registro de activos y criterios 3D: ../docs/registro-activos-3d.md
- Plan de producción: ../docs/plan-produccion-activos.md
- Investigación IKA: ../docs/investigacion-vehiculos-ika.md
- Fuentes y licencias: ../docs/recursos-y-licencias.md
- Investigación de flotas de servicio público: ../docs/investigacion-flotas-servicios-publicos-1978.md

No mantener catálogos paralelos mientras el catálogo maestro siga alojado en GTBA. Los documentos de este directorio organizan la metodología, las fuentes y los hallazgos pendientes de cotejo.

## Conservación de registros

- [Política de conservación de registros e identificadores](POLITICA-CONSERVACION-REGISTROS.md): prohíbe eliminar registros, renumerar IDs o fusionar posibles duplicados sin conservar su identidad e historial.

## Estructura prevista

- README.md: propósito, alcance y navegación.
- PLAN-COLABORACION.md: flujo de trabajo entre personas y agentes.
- INVESTIGACION-PENDIENTE-INCORPORAR.md: pistas recientes que deben verificarse e incorporarse a las fichas existentes.
- [MAPA-INDUSTRIA-NACIONAL-ARGENTINA.md](MAPA-INDUSTRIA-NACIONAL-ARGENTINA.md): mapa transversal de terminales, fabricantes, motocicletas, tractores, maquinaria agrícola, carroceros, motores y prioridades de cobertura.
- AUDITORIA-2026-12-23.md: estado del archivo, contradicciones y plan priorizado.
- AUDITORIA-CATALOGO-MOTOS-LICENCIAS-2026-12-23.md: segunda revisión: duplicados, ausentes, motos y derechos.
- FUENTES-RECURRENTES.md: repositorios y fuentes de consulta frecuentes.
- PLANTILLA-FICHA-MODELO.md: estructura estándar de una ficha histórica.
- AGENTS.md y CLAUDE.md: instrucciones para agentes.

Al independizar el archivo, migrar también el catálogo maestro, los dossiers y el registro de fuentes con su historial/procedencia. No copiar solo este directorio y dejar enlaces rotos.

## Estados de evidencia

- VERIFICADO: corroborado con evidencia adecuada para la afirmación concreta.
- DOCUMENTADO: existe una fuente identificable que respalda la afirmación concreta; la ausencia de prueba de presencia local no bloquea la inclusión del modelo.
- PLAUSIBLE: compatible con la época y el contexto, pero todavía sin respaldo suficiente para algún dato concreto de identidad, cronología, mecánica o variante.
- HIPÓTESIS: interpretación provisional que debe ponerse a prueba.
- PENDIENTE: dato sin verificar o fuente todavía no revisada.

Estados de producción 3D se gestionan por separado. Investigación DOCUMENTADA no significa modelo 3D producido.

## Principios no negociables

1. Separar producción, venta, importación, circulación y presencia porteña.
2. Separar chasis, carrocería, variante, año y configuración de servicio.
3. Conservar fuentes y restricciones de derechos.
4. No inventar dimensiones, acabados, libreas, recorridos ni frecuencias.
5. No usar estadísticas nacionales como distribución exacta del tránsito porteño.
6. Mantener un registro de contradicciones y correcciones.
7. Diseñar el catálogo para exportarse a CSV/JSON y alimentar distintos motores o herramientas.
8. Documentar tanto los datos confirmados como los vacíos de información.

## Cómo empezar

1. Leer PLAN-COLABORACION.md.
2. Revisar INVESTIGACION-PENDIENTE-INCORPORAR.md.
3. Consultar el catálogo maestro antes de crear un registro.
4. Verificar cada fuente original y su licencia.
5. Actualizar la ficha existente o proponer una nueva sin duplicar modelos.


## Auditorías y ampliaciones recientes

- [Investigación de circulación de vehículos nacionales en Buenos Aires durante los setenta](INVESTIGACION-CIRCULACION-VEHICULOS-NACIONALES-1970S.md): modelos nacionales, cronologías, especificaciones y variantes para el archivo de época; no altera por sí solo el catálogo maestro.

- [Importados y circulación en Buenos Aires, 1978–1980](IMPORTADOS-CIRCULACION-BUENOS-AIRES-1978-1980.md): apertura legal de 1979, volúmenes, importadores y evidencia comercial porteña.
- [Familia SIAM Siambretta, 1954–1967](SIAM-SIAMBRETTA-1954-1967.md): cronología, variantes scooter, ciclomotor 48 y motofurgones nacionales/importados.
- [Motocicletas y triciclos de carga, 1978–1980](MOTOCICLETAS-Y-TRICICLOS-1978-1980.md): catálogo ampliado y normalizado, fichas técnicas, variantes y límites de evidencia local.
- [Propuesta de resolución de duplicados y registros mezclados](PROPUESTA-RESOLUCION-DUPLICADOS.md): clasificación sin fusiones ni eliminaciones automáticas.
