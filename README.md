# GTBA — Buenos Aires en la década de 1970

**GTBA** es un videojuego de conducción arcade y mundo abierto ambientado en la Ciudad de Buenos Aires durante la década de 1970.

El proyecto busca reconstruir una ciudad históricamente documentada y jugable, con vehículos de época, tráfico, exploración, carreras y misiones. El mundo tendrá ambientaciones de día y de noche, manteniendo la continuidad geográfica entre barrios.

## Dirección del proyecto

- **Escenario:** Buenos Aires, Argentina, durante la década de 1970 (1970–1979), sin fijar un año único.
- **Eje geográfico:** mundo urbano continuo entre el Estadio Monumental (Belgrano/Bajo Belgrano, límite con Núñez) y La Bombonera, incluyendo Caminito y Vuelta de Rocha; conecta Belgrano, Palermo, Costanera Norte, Recoleta, Retiro, Centro y San Telmo.
- **Zonas destacadas:** San Telmo, Microcentro, Retiro, Recoleta, Palermo, Bosques de Palermo, lagos, Rosedal, Costanera Norte, Belgrano y Núñez.
- **Motor elegido:** Unreal Engine 5.
- **Herramientas de creación:** Blender y herramientas GIS.
- **Plataforma inicial prevista:** Windows PC.

## Prioridad industrial y parque vehicular

La investigación y producción de vehículos prioriza la industria nacional argentina: modelos fabricados, ensamblados bajo licencia, carrozados o transformados localmente. El Archivo Automotor Argentino asociado tiene como ventana principal la década de 1970 (1970–1979) e incluye también modelos de décadas anteriores cuando sean relevantes para reconstruir el parque de esa década. No se exige prueba individual de circulación en Buenos Aires para incorporar cada modelo de época correspondiente al mercado argentino; la presencia de unidades concretas se documenta por separado y no se presume sin evidencia. Los importados quedan como referencias secundarias. El juego GTBA mantiene una ambientación amplia en los años setenta; los años concretos se conservan únicamente cuando identifican cronologías o variantes históricas verificables.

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

El repositorio contiene la fundación documental, scripts GIS, catálogo histórico de vehículos y especificaciones técnicas del primer corte de Unreal. **Todavía no existe un proyecto Unreal .uproject, modelos 3D finales, tráfico funcional ni build compilada. En esta etapa no se declara construido ni compilable un proyecto Unreal Engine.**

La versión exacta de Unreal y el toolchain quedan pendientes de verificar en el PC. Esa comprobación no detiene la preparación documental y de contenido. No se inventará una versión ni se marcará como compilado algo que no se haya probado.

El equipo registrado está por debajo de las recomendaciones oficiales de hardware para UE 5.9. El proyecto seguirá con Unreal, utilizando un alcance inicial pequeño y perfiles conservadores; las pruebas de rendimiento se harán cuando haya acceso al equipo.

## Primer vertical slice

- Ford Falcon sedán conducible.
- Taxi Peugeot 504, Fiat 128 y Chevrolet Chevy como tráfico cercano.
- Colectivo Mercedes-Benz LO 1114 con carrocería porteña documentada.
- Tramo compacto de Palermo/Libertador.
- Semáforo, parada de colectivo y peatones básicos.
- Perfiles diurno y nocturno.
- Medición de rendimiento y memoria antes de ampliar el mapa.

## Flujo GIS

En Windows, desde PowerShell y dentro del clon del repositorio:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\download_gtba_data.ps1
```

El lanzador descarga cuatro recursos oficiales seleccionados (calles, manzanas catastrales, espacios verdes y barrios), crea el entorno Python local si hace falta y genera un manifiesto de procedencia y SHA-256. Los originales quedan en `GIS/WorkingData/BAData/`, excluidos de Git.

Después se procesan con `requirements-gis.txt` y `scripts/prepare_palermo_gis.py`; los pasos completos están en [la guía GIS](docs/descarga-badata-gis.md). No exportar geometría a Unreal hasta validar CRS, escala y origen local.

Las capas descargadas son contemporáneas y sirven como referencia espacial, no como prueba de la configuración urbana de un año concreto de la década de 1970.

## Documentación

- [Visión y diseño del juego](docs/vision-del-juego.md)
- [Mapa y sectores de Buenos Aires durante los años setenta](docs/mapa-buenos-aires-1978.md)
- [Arquitectura técnica](docs/arquitectura.md)
- [Plan de implementación Unreal](docs/unreal/plan-implementacion-vertical-slice.md)
- [Pipeline Blender → Unreal](docs/unreal/pipeline-blender-vehiculos.md)
- [Arquitectura de tráfico Unreal](docs/unreal/arquitectura-trafico.md)
- [Contratos de datos de vehículos y tráfico](docs/unreal/perfiles-configurables-vehiculos-trafico.md)
- [Esquemas y ejemplos de perfiles](Data/Schemas/)
- [Validador de perfiles](scripts/validate_data_profiles.py)
- [Contrato de red vial y carriles](docs/unreal/contrato-red-vial-carriles.md)
- [Levantamiento de la red vial Palermo–Libertador](docs/unreal/levantamiento-red-vial-palermo.md)
- [Plantilla vacía de relevamiento vial](Data/Templates/palermo-lane-survey.csv)
- [Esquema JSON de red vial](Data/Schemas/lane-network.schema.json)
- [Fixture sintético de red vial](Data/Examples/lane-network-synthetic.json)
- [Validador de red vial](scripts/validate_lane_network.py)
- [Fichas de vehículos prioritarios](docs/unreal/fichas-vehiculos-prioritarios.md)
- [Blockout Palermo/Libertador](docs/unreal/blockout-palermo-libertador.md)
- [Investigación y fuentes históricas](docs/investigacion-historica.md)
- [Investigación cartográfica y aerofotográfica de 1978](docs/investigacion-cartografica-1978.md)
- [Investigación del corredor Monumental–Bombonera (1970–1979)](docs/investigacion-corredor-monumental-bombonera-1970-1979.md)
- [Atlas histórico de estadios y entornos (1970–1979)](docs/unreal/atlas-historico-estadios-1970-1979.md)
- [Hallazgos adicionales de fuentes históricas (diciembre de 2026)](docs/hallazgos-fuentes-historicas-dic-2026.md)
- [Fuentes visuales históricas 1970–1978 y descarga local](docs/fuentes-visuales-historicas-1978.md)
- [Catálogo CSV de referencias visuales](GIS/Sources/historical-reference-images.csv)
- [Descargador integral de GIS y referencias históricas](scripts/download_all_research_data.ps1)
- [Descargador PowerShell de imágenes históricas con licencia abierta](scripts/download_historical_references.ps1)
- [Auditoría de repositorios y fuentes gratuitas](docs/auditoria-recursos-gratuitos.md)
- [Plan piloto GIS Palermo](docs/plan-piloto-gis-palermo.md)
- [Descarga, procesamiento QGIS y exportación local](docs/descarga-badata-gis.md)
- [Lanzador de descargas Windows](scripts/download_gtba_data.ps1)
- [Descargador y manifiesto](scripts/fetch_badata_resources.py)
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

Consultar CONTRIBUTING.md antes de proponer cambios. Los archivos pesados se gestionarán mediante Git LFS. No subir claves, tokens, archivos de configuración privados, cachés ni compilaciones.

## Nota histórica

La denominación del proyecto refiere a Buenos Aires durante la década de 1970; no garantiza por sí sola que cada edificio, calle, costa, parque, vehículo o elemento urbano esté reconstruido con exactitud. Cada afirmación histórica deberá contar con una fuente o quedar identificada como hipótesis/decisión artística.
