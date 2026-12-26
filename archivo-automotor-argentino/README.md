# Archivo Automotor Argentino

## Propósito

Base de conocimiento histórica, técnica y visual de vehículos vinculados con Argentina, diseñada para reutilizarse en distintos proyectos: videojuegos, simuladores, museos virtuales, documentación, restauración, investigación y bibliotecas 3D.

GTBA es el primer consumidor de esta investigación, no su límite. El archivo debe poder separarse en el futuro como repositorio independiente sin depender de Unreal Engine ni de una plataforma de IA.

## Alcance

- Cobertura de vehículos fabricados o carrozados en Argentina.
- También incluye vehículos importados que efectivamente circularon en Buenos Aires; el origen nacional no es requisito para pertenecer al inventario.
- Automóviles, coupés, rurales, taxis, camionetas, utilitarios, furgones, camiones, colectivos, minibuses, motocicletas, motonetas, ciclomotores, vehículos de emergencia, servicio público, transporte y maquinaria.
- Ventana histórica ampliada: vehículos que circularon en Buenos Aires hasta 1980, incluyendo modelos fabricados antes de ese período que todavía podían encontrarse en la calle.
- Foco inicial de GTBA: Buenos Aires de 1978, día y noche.
- La presencia local, la frecuencia y la configuración de cada unidad se investigan por separado.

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

- [Importados y circulación en Buenos Aires, 1978–1980](IMPORTADOS-CIRCULACION-BUENOS-AIRES-1978-1980.md): apertura legal de 1979, volúmenes y primer cruce entre importaciones por modelo y patentamientos por jurisdicción.
- [Motocicletas y triciclos de carga, 1978–1980](MOTOCICLETAS-Y-TRICICLOS-1978-1980.md): modelos nacionales e importados, configuraciones y límites de evidencia local.
- [Propuesta de resolución de duplicados y registros mezclados](PROPUESTA-RESOLUCION-DUPLICADOS.md): clasificación sin fusiones ni eliminaciones automáticas.
