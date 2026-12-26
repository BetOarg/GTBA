# Archivo Automotor Argentino

## Propósito

Base de conocimiento histórica, técnica y visual de vehículos vinculados con Argentina, diseñada para reutilizarse en distintos proyectos: videojuegos, simuladores, museos virtuales, documentación, restauración, investigación y bibliotecas 3D.

GTBA es el primer consumidor de esta investigación, no su límite. El archivo debe poder separarse en el futuro como repositorio independiente sin depender de Unreal Engine ni de una plataforma de IA.

## Alcance

- Cobertura de vehículos fabricados o carrozados en Argentina.
- También incluye vehículos importados que efectivamente circularon en Buenos Aires; el origen nacional no es requisito para pertenecer al inventario.
- Automóviles, coupés, rurales, taxis, camionetas, utilitarios, furgones, camiones, colectivos, minibuses, motocicletas, motonetas, ciclomotores, vehículos de emergencia, servicio público, transporte y maquinaria.
- **Ventana histórica principal: década de 1970 (1-1-1970 a 31-12-1979).** El criterio es la circulación efectiva en Buenos Aires durante esos años, no la fecha de fabricación del vehículo.
- **Incluye vehículos de décadas anteriores** —por ejemplo, modelos de los años veinte, treinta, cuarenta, cincuenta o sesenta— siempre que exista evidencia de que seguían circulando en CABA/AMBA durante los años setenta. Deben clasificarse como supervivientes de parque, unidades de servicio, transporte público, trabajo, colección u otra condición documentada; no se presume su frecuencia.
- Los vehículos presentados o fabricados en 1970–1979 también requieren evidencia de presencia local cuando se los quiera incorporar al parque porteño.
- Los modelos posteriores a 1979 quedan fuera de la ventana principal; pueden anotarse en un apéndice de continuidad si resultan relevantes, sin mezclarlos con el inventario de la década.
- GTBA es uno de los proyectos consumidores y conserva su escenario jugable particular en Buenos Aires de 1978. Ese año no limita el alcance temporal del Archivo Automotor Argentino.
- La presencia local, la frecuencia y la configuración de cada unidad se investigan por separado.

## Prioridad de investigación

La prioridad principal es la industria nacional argentina. Se investigan primero los vehículos fabricados, ensamblados bajo licencia, carrozados o transformados en el país, incluyendo terminales grandes, fabricantes de menor escala, carroceros, talleres y productores de motocicletas.

Los importados que efectivamente circularon en Buenos Aires durante 1970–1979 pueden conservarse como categoría secundaria de contexto histórico. También se pueden documentar importados de décadas anteriores si hay evidencia de que seguían circulando localmente en los años setenta. No se debe ampliar esa línea de investigación mientras queden familias, modelos o variantes nacionales relevantes sin documentar. La mera importación, publicidad, representación comercial o venta no demuestra circulación local ni justifica incluir un vehículo en el tráfico de GTBA.

Cada ficha debe indicar explícitamente su vínculo industrial con Argentina:
- **Fabricación nacional:** producción local del vehículo o modelo.
- **Ensamble/licencia:** fabricación o montaje local bajo licencia o con componentes importados.
- **Carrozado/transformación nacional:** chasis o conjunto base sobre el que una firma argentina produjo una carrocería o adaptación identificable.
- **Importado:** vehículo terminado de origen extranjero, conservado solo como referencia secundaria cuando haya evidencia porteña.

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
- AUDITORIA-2026-12-23.md: estado del archivo, contradicciones y plan priorizado.
- AUDITORIA-CATALOGO-MOTOS-LICENCIAS-2026-12-23.md: segunda revisión: duplicados, ausentes, motos y derechos.
- FUENTES-RECURRENTES.md: repositorios y fuentes de consulta frecuentes.
- PLANTILLA-FICHA-MODELO.md: estructura estándar de una ficha histórica.
- AGENTS.md y CLAUDE.md: instrucciones para agentes.

Al independizar el archivo, migrar también el catálogo maestro, los dossiers y el registro de fuentes con su historial/procedencia. No copiar solo este directorio y dejar enlaces rotos.

## Estados de evidencia

- VERIFICADO: corroborado con evidencia adecuada para la afirmación concreta.
- DOCUMENTADO: existe una fuente identificable que respalda el dato, pero falta corroboración independiente o prueba de presencia local.
- PLAUSIBLE: compatible con la época y el contexto, sin evidencia local suficiente.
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

- [Investigación de circulación de vehículos nacionales en Buenos Aires durante los setenta](INVESTIGACION-CIRCULACION-VEHICULOS-NACIONALES-1970S.md): evidencia local localizada, familias nacionales anteriores a 1970 y prioridades de verificación; no altera el catálogo maestro.

- [Importados y circulación en Buenos Aires, 1978–1980](IMPORTADOS-CIRCULACION-BUENOS-AIRES-1978-1980.md): apertura legal de 1979, volúmenes y primer cruce entre importaciones por modelo y patentamientos por jurisdicción.
- [Propuesta de resolución de duplicados y registros mezclados](PROPUESTA-RESOLUCION-DUPLICADOS.md): clasificación sin fusiones ni eliminaciones automáticas.
