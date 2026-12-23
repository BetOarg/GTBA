# GTBA — Buenos Aires 1978

**GTBA** es un videojuego de conducción arcade y mundo abierto ambientado en la Ciudad de Buenos Aires de 1978.

El proyecto busca reconstruir una ciudad históricamente documentada y jugable, con vehículos de época, tráfico, exploración, carreras y misiones. El mundo tendrá ambientaciones de día y de noche, manteniendo la continuidad geográfica entre barrios.

## Dirección del proyecto

- **Escenario:** Buenos Aires, Argentina, alrededor de 1978.
- **Eje geográfico:** desde San Telmo hacia el norte, conectando el centro con el corredor de Avenida del Libertador hasta Núñez.
- **Zonas destacadas:** San Telmo, Microcentro, Retiro, Recoleta, Palermo, Bosques de Palermo, lagos, Rosedal, Costanera Norte, Belgrano y Núñez.
- **Motor previsto:** Unreal Engine 5, sujeto a prueba de compatibilidad en el equipo.
- **Herramientas de creación:** Blender y herramientas GIS.
- **Plataforma inicial prevista:** Windows PC.

## Principios

1. Priorizar la fidelidad geográfica e histórica verificable.
2. Separar los datos históricos de las licencias creativas del gameplay.
3. Mantener una ciudad conectada y ampliable por sectores.
4. Diseñar primero un vertical slice pequeño y comprobable.
5. Conservar fuentes editables y procedencia/licencia de cada recurso.
6. No depender obligatoriamente de servicios pagos ni de una GPU remota.
7. No incorporar ROMs, marcas, nombres, diseños protegidos ni recursos de terceros sin autorización.
8. Mantener el presupuesto en cero durante la etapa inicial; no contratar, comprar ni consumir servicios facturables.

## Estado

El repositorio cuenta con la fundación documental y con scripts reproducibles para adquirir datos oficiales, preparar el piloto GIS de Palermo, generar un proyecto QGIS y exportar geometría local con un origen medido explícitamente. **La descarga y validación de datos reales todavía están pendientes por conectividad; no se declara construido ni compilable un proyecto Unreal Engine.**

El equipo de desarrollo registrado está por debajo de las recomendaciones oficiales de hardware para UE 5.9. Antes de crear el proyecto definitivo se debe ejecutar la [validación de hardware y entorno](docs/validacion-hardware-y-entorno.md). Unreal sigue siendo el motor previsto, pero no se da por aprobada su viabilidad local hasta completar la prueba mínima.

## Flujo GIS

1. Descargar recursos oficiales: `python scripts/fetch_badata_resources.py`.
2. Preparar GeoPackage: `python -m pip install -r requirements-gis.txt` y `python scripts/prepare_palermo_gis.py`.
3. Crear proyecto QGIS desde su Consola Python: `scripts/create_palermo_qgis_project.py`.
4. Exportar geometría local solo después de elegir un punto de control y medir el origen: `scripts/export_unreal_local.py`.

Los datos descargados y resultados de trabajo permanecen en `GIS/WorkingData/` y no se suben al repositorio. Las capas actuales sirven como base de referencia y no deben confundirse con la ciudad de 1978.

## Documentación

- [Visión y diseño del juego](docs/vision-del-juego.md)
- [Mapa y sectores de Buenos Aires 1978](docs/mapa-buenos-aires-1978.md)
- [Arquitectura técnica](docs/arquitectura.md)
- [Investigación y fuentes históricas](docs/investigacion-historica.md)
- [Investigación cartográfica y aerofotográfica de 1978](docs/investigacion-cartografica-1978.md)
- [Auditoría de repositorios y fuentes gratuitas](docs/auditoria-recursos-gratuitos.md)
- [Plan piloto GIS Palermo](docs/plan-piloto-gis-palermo.md)
- [Descarga, procesamiento QGIS y exportación local](docs/descarga-badata-gis.md)
- [Tecnologías y herramientas](docs/tecnologias.md)
- [Validación de hardware y entorno](docs/validacion-hardware-y-entorno.md)
- [Hoja de ruta](docs/roadmap.md)
- [Política de recursos y licencias](docs/recursos-y-licencias.md)
- [Registro de activos 3D](docs/registro-activos-3d.md)
- [Investigación de vehículos de emergencia](docs/investigacion-vehiculos-emergencia.md)
- [Plan de producción de vehículos](docs/plan-produccion-activos.md)
- [Catálogo maestro de vehículos (CSV)](Assets/Vehicles/catalog.csv)
- [Registro de fuentes GIS](GIS/Sources/README.md)
- [Contribución](CONTRIBUTING.md)

## Desarrollo

Consultar [CONTRIBUTING.md](CONTRIBUTING.md) antes de proponer cambios. Los archivos pesados se gestionarán mediante Git LFS. No subir claves, tokens, archivos de configuración privados, cachés ni compilaciones.

## Nota histórica

La denominación “Buenos Aires 1978” define el período de referencia, no garantiza por sí sola que cada edificio, calle, costa, parque, vehículo o elemento urbano esté reconstruido con exactitud. Cada afirmación histórica deberá contar con una fuente o quedar identificada como hipótesis/decisión artística.
