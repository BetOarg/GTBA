# Auditoría de repositorios y fuentes gratuitas para GTBA

**Fecha de revisión:** 22-12-2026  
**Proyecto:** GTBA — Buenos Aires 1978  
**Objetivo:** identificar herramientas, repositorios y datos gratuitos que permitan construir cartografía, calles, edificios, conducción, tráfico y peatones para Unreal Engine 5.  
**Restricción de presupuesto:** cero costos por ahora. No contratar servicios, comprar datos, pagar licencias, consumir créditos ni alquilar GPU.

> Esta es una auditoría documental de primera pasada, no una certificación legal ni una prueba de compilación. Se inspeccionaron páginas, README y archivos de licencia disponibles en los repositorios indicados. La compatibilidad real debe confirmarse con un prototipo en la versión de Unreal elegida.

## 1. Criterios de evaluación

Cada recurso se evalúa por separado en:

1. **Costo:** descarga, uso y dependencias sin pago obligatorio.
2. **Licencia:** uso, modificación, atribución, redistribución y posible uso comercial.
3. **Compatibilidad:** motor, versión, sistema operativo y dependencias.
4. **Madurez:** documentación, actividad, limitaciones y complejidad.
5. **Aplicación:** utilidad concreta para el mapa y el gameplay de GTBA.

Estados:

- **VERDE:** candidato recomendable; costo y licencia conocidos para el uso previsto, sujeto a pruebas técnicas.
- **AMARILLO:** útil con condiciones, adaptación, licencia adicional o validación pendiente.
- **ROJO:** no usar en el proyecto bajo la política actual.
- **PENDIENTE:** información insuficiente para aprobarlo.

La licencia del código de un repositorio no cubre automáticamente sus datos, mapas, imágenes, modelos, sonidos, dependencias ni servicios externos.

## 2. Resumen ejecutivo

| Área | Recurso recomendado | Estado | Decisión |
|---|---|---|---|
| GIS de escritorio | QGIS | VERDE | Herramienta principal de cartografía y validación |
| GIS para Blender | BlenderGIS | VERDE | Complemento de producción; no distribuirlo dentro del juego |
| Calles/manzanas/parcelas actuales | Buenos Aires Data | VERDE/AMARILLO por dataset | Base geométrica contemporánea, no reconstrucción de 1978 |
| Datos de calles alternativos | OpenStreetMap | AMARILLO | Usar extractos de datos, atribuir y cumplir ODbL |
| Planos históricos | FADU-UBA, GCBA, AGN y archivos | AMARILLO | Referencia y digitalización; validar derechos por pieza |
| Aerofotografía 1978 | Muestras individuales GCBA en Commons | VERDE por imagen concreta | Referencia visual puntual con atribución |
| Mosaico GCBA 1978 completo | Trámite de Información Territorial | ROJO para presupuesto cero | No comprar; cobertura y licencia pendientes |
| Generación de calles UE | RoadForge | VERDE | Primer candidato a prototipo |
| Importación de red vial | OpenDRIVE UE | AMARILLO/VERDE | Evaluar como alternativa técnica |
| Física de vehículos | KinetiForge | VERDE | Primer candidato de comparación con Chaos Vehicles |
| Física nativa | Chaos Vehicles | VERDE | Línea base recomendada en Unreal |
| Ciudad procedural | ProceduralCityGeneration | AMARILLO | Referencia algorítmica; no adoptar sin refactor |
| Tráfico offline | Eclipse SUMO | AMARILLO | Simular flujos y escenarios fuera del juego |
| Tráfico en tiempo real UE | Sistema propio sobre Chaos Vehicles | PENDIENTE | Diseñar para el gameplay |
| AI traffic plugin CC-NC | ue5-ai-traffic | ROJO | No apto para distribución comercial |
| Simulador de conducción | CARLA | AMARILLO | Investigación; demasiado exigente para desarrollo principal |
| Generador City Sample + Houdini | CityGenerator | AMARILLO/ROJO | Código MIT, pero el flujo completo no es de costo cero |

## 3. Cartografía y planos de Buenos Aires

### 3.1 Buenos Aires Data — calles

- URL: https://data.buenosaires.gob.ar/dataset/calles
- Recursos publicados: callejero SHP, GeoJSON, CSV y XLSX.
- Contenido: trazado y referencia geográfica de calles; algunos recursos incluyen sentidos de circulación.
- Licencia declarada en la ficha del dataset: **CC-BY-2.5-AR**.
- Costo: descarga pública gratuita.
- Uso GTBA: geometría inicial de calles, nomenclatura, sentidos y conectividad de la ciudad actual.
- Limitación: no representa automáticamente la red vial de 1978. Hay que comparar aperturas, cierres, cambios de nombre, sentidos y trazados.

**Estado: VERDE como base contemporánea, no como fuente histórica.**

### 3.2 Buenos Aires Data — manzanas catastrales

- URL: https://data.buenosaires.gob.ar/dataset/manzanas/resource/juqdkmgo-1384-resource
- Recurso: Shapefile comprimido.
- Contenido: límites y ubicación de manzanas, identificador y geometría.
- Costo: descarga gratuita.
- La página consultada indica que los contenidos del portal están bajo CC-BY-2.5-AR.
- Uso GTBA: polígonos de manzana, bloques urbanos, lotes de trabajo y generación de parcelas.
- Limitación: geometría actual; no acredita la configuración de 1978. Conservar copia de la ficha y confirmar términos del recurso antes de distribuir derivados.

**Estado: VERDE/AMARILLO.** Apto para prototipo y comparación; no etiquetar como cartografía histórica.

### 3.3 Buenos Aires Data — parcelas

- URL: https://data.buenosaires.gob.ar/dataset/juqdkmgo-156/resource/8d8ffe66-9eb9-4f12-8f23-e1586a2d888d
- Formato: GeoJSON.
- Contenido: polígonos parcelarios, identificadores catastrales, manzana, parcela, barrio y comuna.
- Costo: descarga pública gratuita.
- La página consultada indica CC-BY-2.5-AR para los contenidos del portal.
- Limitación técnica: el archivo es grande (la ficha indicaba aproximadamente 428 MB) y la previsualización devolvió error 503 durante la consulta. No se descargó ni validó el archivo en esta auditoría.
- Uso GTBA: parcelario para distribución de edificios y lotes, sujeto a simplificación y validación.

**Estado: AMARILLO hasta comprobar descarga, integridad, CRS y atributos.**

### 3.4 Plano mural oficial de 1968

- Referencia FADU-UBA: https://sites.google.com/fadu.uba.ar/atvp/inicio/sudoeste-de-la-ciudad-de-buenos-aires/cartograf%C3%ADas
- La página documenta el plano mural oficial de 1968 de la Municipalidad de Buenos Aires.
- Utilidad: referencia cartográfica cercana al período del juego, especialmente para comparar la trama urbana anterior a 1978.
- No se ha verificado una descarga oficial de alta resolución ni una licencia explícita de reutilización del escaneo mostrado.

**Estado: AMARILLO para investigación; PENDIENTE para incorporación o redistribución.**

### 3.5 Cartografía y archivos históricos

- AGN — Cartografía histórica: https://www.argentina.gob.ar/interior/archivo-general/cartografia-historica
- GCBA — Fondos documentales: https://buenosaires.gob.ar/gcaba_historico/catalogos-inventarios-y-registros/fondos-documentales
- FADU-UBA — Cartografías: https://sites.google.com/fadu.uba.ar/atvp/inicio/sudoeste-de-la-ciudad-de-buenos-aires/cartograf%C3%ADas
- Archivo Histórico de la Ciudad: https://archivodelaciudad.org/

El AGN y los archivos municipales permiten localizar planos de distintas épocas. La guía del GCBA incluye documentación de mensuras y cartografía histórica; parte de la cartografía documentada se concentra en 1854–1920. Son útiles para evolución de costa, loteos y trazados, pero no sustituyen un plano de 1978.

**Estado: AMARILLO.** Usar para investigación; verificar derechos y condiciones de reproducción pieza por pieza.

### 3.6 Aerofotografía histórica de 1978

Imagen puntual localizada:

- https://commons.wikimedia.org/wiki/File:Pasaje_Seaver_y_Plaza_Ted%C3%ADn_vistos_desde_el_aire_(1978).png
- Autor indicado: Gobierno de la Ciudad Autónoma de Buenos Aires.
- Resolución original indicada: 2164 × 2025.
- La ficha de Commons declara **CC BY 2.5 Argentina**.
- Atribución: Gobierno de la Ciudad Autónoma de Buenos Aires; incluir enlace a la licencia e indicar modificaciones.

Hay otras muestras puntuales, por ejemplo:
- https://commons.wikimedia.org/wiki/File:Empalme_Norte_(1978).png
- https://commons.wikimedia.org/wiki/File:Estaci%C3%B3n_Villa_Luro_(1978).png

Son imágenes individuales, no cobertura continua. No tienen por sí solas escala, CRS ni precisión suficientes para producir una ortofoto fiable.

**Estado: VERDE para esas imágenes concretas con atribución; no extrapolar la licencia al mosaico 1978 completo.**

### 3.7 Mosaico GCBA 1978 completo

- GCBA Fotogrametría Digital: https://buenosaires.gob.ar/gcaba_historico/herramientas-para-la-generacion-de-datos-territoriales/fotogrametria-digital
- GCBA Información Territorial Georreferenciada: https://buenosaires.gob.ar/tramites/informacion-territorial-georreferenciada

El GCBA confirma que existen mosaicos históricos que incluyen 1978. La cobertura exacta por sector, CRS, GSD, precisión, formatos y derechos de reutilización comercial siguen sin confirmación. La ficha del trámite publica tarifas, por lo que no se considera una fuente de costo cero.

**Estado: ROJO para el presupuesto actual.** No iniciar compra ni trámite pago. Mantenerlo como referencia de investigación para una etapa futura, solo si se habilita presupuesto y derechos adecuados.

### 3.8 IGN Argentina

- Datos SIG: https://www.ign.gob.ar/datos/index2.html
- Geoservicios: https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/ServiciosOGC

El IGN publica servicios WMS/WFS y capas descargables en formatos GIS. Son útiles para referencias geográficas nacionales, límites, hidrografía y control cartográfico. No se verificó en esta revisión una licencia inequívoca que autorice redistribuir todas las capas dentro de un videojuego.

**Estado: AMARILLO.** Usar para consulta y análisis; confirmar licencia de cada capa antes de exportar al juego.

## 4. Datos geográficos abiertos generales

### 4.1 OpenStreetMap

- Proyecto: https://www.openstreetmap.org/
- Licencia de datos: Open Database License 1.0 (ODbL).
- Condiciones: https://www.openstreetmap.org/copyright
- FAQ legal: https://osmfoundation.org/wiki/Licence_and_Legal_FAQ

Permite usos comerciales y no exige pagar derechos por el uso de los datos, pero exige atribución y tiene obligaciones share-alike para bases de datos derivadas o adaptadas. Las imágenes de mapa/tiles del servidor estándar no son equivalentes a los datos descargables y no deben tratarse como un servicio gratuito de tiles comerciales.

Uso recomendado:
- Descargar extractos de datos vectoriales.
- Generar nuestra propia red vial y geometría en QGIS/Unreal.
- Conservar atribución «© OpenStreetMap contributors».
- Separar la base OSM y sus derivados del resto de datasets y documentar si se produce una base derivada.

Limitación: OSM describe principalmente el presente y puede contener cambios posteriores a 1978. No usarlo para inferir la ciudad histórica sin corroboración.

**Estado: AMARILLO.** Utilizable si se respeta ODbL y se documenta la procedencia.

## 5. Herramientas GIS y modelado

### 5.1 QGIS

- Repositorio: https://github.com/qgis/QGIS
- Licencia del software: GPL-2.0 o posterior, según el archivo de licencia del proyecto.
- Función: edición, georreferenciación, reproyección, validación topológica, capas vectoriales/raster, análisis espacial y exportación.
- Uso GTBA: herramienta principal de preparación cartográfica.
- Recomendación: mantener QGIS como herramienta externa. No incorporar su código al runtime del videojuego.

**Estado: VERDE.**

### 5.2 BlenderGIS

- Repositorio: https://github.com/domlysz/BlenderGIS
- Licencia del complemento: GPL-3.0.
- Funciones: importar Shapefile, GeoTIFF, DEM, OpenStreetMap XML y otros datos GIS; georreferenciar escenas y construir terrenos.
- Requisito documentado en README: Blender 2.83 como mínimo; verificar compatibilidad con la versión elegida actualmente.
- OpenTopography requiere clave API; el README indica que el acceso es gratuito, pero la clave y los límites deben verificarse.

Uso GTBA: puente QGIS/Blender para terrenos, volúmenes y assets. Mantenerlo como herramienta externa y no mezclar su código GPL con el ejecutable del juego.

**Estado: VERDE como herramienta externa.**

### 5.3 Blender

- Sitio: https://www.blender.org/
- Repositorio: https://github.com/blender/blender
- Uso: modelado, UV, materiales, rigging, animación y optimización de vehículos, edificios, mobiliario y vegetación.
- Herramienta gratuita y de código abierto; revisar licencia de cada asset importado por separado.

**Estado: VERDE.**

## 6. Calles y generación urbana en Unreal Engine

### 6.1 RoadForge

- Repositorio: https://github.com/YuuhenR/roadforge-osm-ue5-procedural-city
- Licencia: MIT.
- Rama principal consultada: main.
- Motor objetivo: Unreal Engine 5.7.
- Funciones declaradas: importar datos OSM/Overpass o JSON local, proyectar WGS84 a centímetros locales de Unreal, crear mallas de calles, carriles, bordillos, veredas, puentes elevados, edificios simples y luminarias.
- Dependencias declaradas: ProceduralMeshComponent, PCG y ModelingToolsEditorMode.
- Limitaciones declaradas: intercambiadores complejos y geometrías viales multinivel pueden requerir corrección manual; edificios de extrusión son solo volumetría básica.

**Estado: VERDE como primer candidato a prototipo.** Su salida debe alimentarse con una red histórica corregida, no con OSM actual sin editar. Antes de adoptarlo hay que probarlo con un sector pequeño y revisar la compatibilidad exacta de UE.

### 6.2 OpenDRIVE para Unreal

- Repositorio: https://github.com/brifsttar/OpenDRIVE
- Rama principal consultada: 5.7.
- Licencia: MPL-2.0.
- Función: importar redes OpenDRIVE (.xodr), visualizar carriles, trabajar con coordenadas de vía, trayectorias, junctions y herramientas editor.
- Compatibilidad documentada: Windows; requiere compilar plugin para el proyecto C++ y descargar submódulos.
- Advertencia: OpenDRIVE usa sistema diestro y Unreal sistema zurdo; el plugin documenta conversión de ejes. La dependencia esmini debe auditarse por separado.

**Estado: VERDE/AMARILLO.** Muy buen candidato si GTBA adopta OpenDRIVE como formato intermedio de red vial. Revisar submódulos y avisos MPL antes de distribuir modificaciones.

### 6.3 Procedural City Generation

- Repositorio: https://github.com/Grzybojad/ProceduralCityGeneration
- Licencia: MIT.
- Funciones: generación de terreno, red vial por Voronoi/expansión y edificios por extrusión/estratificación.
- Limitación: proyecto académico/de demostración; no es una solución de ciudad histórica ni un sistema de producción listo para un mapa real.

**Estado: AMARILLO.** Usar como referencia algorítmica o extraer ideas; no sustituye cartografía real ni un generador urbano específico de Buenos Aires.

### 6.4 CityGenerator (Houdini + City Sample)

- Repositorio: https://github.com/AlexKorotkin-creator/CityGenerator
- Licencia del código: MIT.
- Objetivo: generar distritos reales desde OpenStreetMap y preparar datos para las herramientas City Sample de Epic.
- Requisitos del README: Unreal Engine 5.8, Houdini 22, SideFX Labs y Houdini Engine.
- Restricción económica: Houdini Apprentice no sirve para este flujo porque no incluye Houdini Engine; se requiere Houdini Indie o comercial.
- Los datos descargados, City Sample y herramientas de Epic mantienen sus propias condiciones; el repositorio no los relicencia.

**Estado: AMARILLO por el código, ROJO para el flujo completo de costo cero.** No basar el pipeline GTBA en esta herramienta mientras la dependencia Houdini implique costo.

## 7. Conducción y física vehicular

### 7.1 Chaos Vehicles (Epic)

- Documentación: https://dev.epicgames.com/documentation/unreal-engine/chaos-vehicles
- Guía de configuración: https://dev.epicgames.com/documentation/unreal-engine/how-to-set-up-vehicles-in-unreal-engine
- Sistema integrado en Unreal Engine para física vehicular, ruedas, suspensión, torque, dirección y control.
- Es la línea base recomendada para evitar agregar dependencias antes de contar con un vehículo jugable.

**Estado: VERDE.** Empezar por Chaos Vehicles y medir si cubre la conducción arcade deseada.

### 7.2 KinetiForge Vehicle System

- Repositorio: https://github.com/myoozy/KinetiForge-Vehicle-System
- Licencia: MIT.
- Implementación: C++ modular para Unreal Engine 5.
- Baseline de desarrollo declarado: UE 5.3; el README dice que UE 5.7 fue reprobado recientemente en el entorno del mantenedor; UE 5.5, 5.6 y 5.8 habían pasado pruebas anteriores, pero no todas fueron revalidadas recientemente.
- Componentes: neumáticos con fuerzas combinadas, suspensión, motor, embrague, caja, diferencial, ABS, control de tracción y caja automática.
- Limitaciones documentadas: no modela directamente camber thrust; algunas APIs de motor eléctrico y ESP no están implementadas.

**Estado: VERDE como candidato de comparación.** No sustituir Chaos hasta comparar aceleración, frenado, giro, derrape, estabilidad, rendimiento y facilidad de tuning en un prototipo GTBA.

### 7.3 Decisión recomendada de conducción

Implementar una capa de gameplay arcade sobre la física elegida:
- perfiles de agarre y derrape;
- curva de dirección y sensibilidad por velocidad;
- asistencia de frenado y estabilidad opcional;
- caja automática inicial;
- daño visual y mecánico simplificado;
- parámetros separados por vehículo ficticio.

No elegir el sistema por cantidad de funciones: la sensación de conducción debe probarse con un circuito y una calle urbana.

## 8. Tráfico, peatones y simulación

### 8.1 Eclipse SUMO

- Repositorio: https://github.com/eclipse-sumo/sumo
- Licencia: Eclipse Public License 2.0.
- Simulador microscópico de tráfico urbano, multiplataforma.
- Permite trabajar con redes viales, flujos, vehículos, transporte público y escenarios.
- Distribuye binarios para Windows y documentación amplia.
- Uso GTBA: simulación offline para estudiar densidad, tiempos de semáforos, colas, cruces y patrones de tráfico; exportar parámetros o escenarios propios.
- No es un sistema de tráfico de juego listo para integrar en Unreal.

**Estado: AMARILLO.** Útil como laboratorio externo. Antes de integrar código o bibliotecas en el juego, revisar EPL-2.0 y dependencias.

### 8.2 ue5-ai-traffic

- Repositorio: https://github.com/rhapidfyre/ue5-ai-traffic
- Implementa tráfico NPC usando Chaos Vehicles y AI Controllers.
- Licencia del repositorio: licencia CC NC modificada, no comercial.
- El README limita el uso a productos no lucrativos; uso comercial requiere licencia separada.

**Estado: ROJO.** No incorporar a GTBA bajo la política actual. Se pueden estudiar conceptos generales, pero no copiar código ni contenido.

### 8.3 CARLA Simulator

- Repositorio: https://github.com/carla-simulator/carla
- Rama revisada: ue58-dev.
- Licencia del código: MIT.
- Plataforma de simulación de conducción autónoma con vehículos, mapas, sensores y escenarios.
- La rama UE 5.8 declara requisitos recomendados de Ryzen 7/9 o Intel i7/i9, 32 GB o más de RAM y GPU NVIDIA RTX 3070 o superior con 16 GB o más de VRAM; además requiere acceder a una versión/fork específico de Unreal Engine.
- Los assets y recursos de terceros deben revisarse por separado.

**Estado: AMARILLO para investigación; ROJO como dependencia del desarrollo principal de GTBA por costo de hardware y complejidad.** No es necesario para crear el juego.

### 8.4 Tráfico y peatones: arquitectura propia recomendada

Para el juego final:
- red vial propia basada en carriles y nodos;
- rutas por splines o grafo de carriles;
- intersecciones y semáforos como estados;
- prioridad, giros y reglas de circulación;
- vehículos NPC con pool y niveles de detalle;
- peatones con navegación por veredas, cruces y zonas peatonales;
- densidad y distancia de simulación escalables;
- tráfico distante simplificado y tráfico cercano con IA completa.

SUMO puede ayudar a diseñar patrones; Unreal debe controlar la simulación jugable.

## 9. Dependencias y riesgos transversales

1. **Datos actuales vs. históricos:** OSM, parcelas, manzanas y calles actuales no son prueba del estado de 1978.
2. **Licencia de datasets:** guardar ficha y archivo de licencia junto con cada descarga. No inferir que una licencia cubre datos de terceros enlazados.
3. **OpenDRIVE/esmini:** auditar la licencia de cada submódulo y versión antes de distribuir.
4. **MIT:** conservar avisos de copyright y licencia en las copias o partes sustanciales.
5. **MPL-2.0:** conservar avisos y publicar el código fuente de los archivos MPL modificados cuando se distribuyan.
6. **GPL:** mantener QGIS y BlenderGIS como herramientas externas; evitar incorporar código GPL al ejecutable del juego.
7. **ODbL:** conservar atribución y evaluar obligaciones share-alike si se construye una base derivada de OSM.
8. **CC BY-NC:** no utilizar para el juego si se pretende comercializarlo.
9. **Servicios gratuitos:** una API sin costo puede tener límites, claves, cuotas o condiciones de uso; no depender de un servicio externo para que el juego funcione.
10. **Recursos de muestra:** revisar licencia individual de modelos, texturas, sonidos, vehículos y edificios aunque el repositorio principal sea MIT.

## 10. Pipeline recomendado para GTBA

### Etapa A — Cartografía base

1. Descargar calles, manzanas y parcelas de BA Data.
2. Descargar extracto OSM de CABA como fuente auxiliar.
3. Obtener plano histórico de 1968 y demás planos públicos con derechos verificables.
4. Registrar fecha, fuente, licencia, CRS, formato, escala, resolución y checksum.
5. Crear en QGIS capas diferenciadas: actual, histórica confirmada, hipótesis y diseño del juego.

### Etapa B — Reconstrucción 1978

1. Comparar la cartografía actual con las fuentes históricas.
2. Corregir trazados de calles, costa, ferrocarriles, parques y edificios.
3. Marcar cada elemento con nivel de confianza y fuente.
4. Usar las imágenes aéreas 1978 CC BY solo en sus zonas documentadas.
5. No extrapolar detalles de un barrio a otro.

### Etapa C — Unreal

1. Probar RoadForge con un bloque urbano pequeño y datos locales.
2. Comparar la salida con una importación OpenDRIVE.
3. Seleccionar el formato de intercambio vial y documentarlo.
4. Probar Chaos Vehicles y KinetiForge con el mismo vehículo de prueba.
5. Diseñar tráfico NPC básico antes de incorporar peatones.
6. Optimizar por sectores y perfiles de hardware.

### Etapa D — Validación

- La red vial debe coincidir con los planos históricos seleccionados.
- Calles y carriles deben conectarse sin huecos ni intersecciones imposibles.
- Los vehículos deben circular, girar, frenar y detenerse en cruces.
- Las licencias y atribuciones deben estar en un inventario auditable.
- El ejecutable debe funcionar sin APIs pagas ni servicios remotos.

## 11. Orden de prioridad

| Prioridad | Trabajo | Herramientas/fuentes |
|---|---|---|
| P0 | Base de calles y manzanas | BA Data + QGIS |
| P0 | Plano histórico de referencia | Plano 1968 FADU/GCBA + AGN |
| P0 | Prueba de importación vial | RoadForge |
| P0 | Prueba de conducción | Chaos Vehicles vs. KinetiForge |
| P1 | Parcelas y volumetría | BA Data + BlenderGIS |
| P1 | Red vial formal | OpenDRIVE |
| P1 | Densidad y flujo de tráfico | SUMO |
| P2 | Tráfico NPC de juego | Sistema propio Unreal |
| P2 | Peatones y multitudes | Sistema propio; evaluar City Sample solo con licencia/dependencias verificadas |
| P3 | Reconstrucción detallada de edificios | Planos, fotos y modelado Blender |

## 12. Decisiones de esta auditoría

- Mantener presupuesto cero.
- No comprar el mosaico GCBA 1978 ni contratar Houdini.
- Usar QGIS + Blender + BlenderGIS como herramientas de producción.
- Usar BA Data y OSM como referencias contemporáneas, no como verdad histórica.
- Prototipar RoadForge para geometría vial.
- Comparar Chaos Vehicles y KinetiForge para conducción.
- Considerar SUMO para simulación offline de tráfico.
- Excluir ue5-ai-traffic por licencia no comercial.
- No incorporar CARLA como dependencia del juego.
- No copiar recursos de ningún repositorio sin registrar licencia, versión, dependencias y atribución.

## 13. Trabajo pendiente para cerrar la auditoría

- Descargar y validar realmente las capas BA Data (calles, manzanas y parcelas), sus CRS, topología y cobertura.
- Conseguir copia de alta resolución del plano de 1968 y confirmar licencia de reproducción.
- Buscar cartografía oficial de 1970 y planos de 1975–1980.
- Confirmar cobertura del mosaico 1978 por barrio, sin comprarlo.
- Hacer prueba de compilación de RoadForge y OpenDRIVE en una versión única de UE.
- Revisar submódulos y licencias de OpenDRIVE/esmini.
- Compilar KinetiForge y compararlo con Chaos Vehicles.
- Ejecutar un escenario mínimo SUMO de intersecciones de Palermo.
- Crear prototipo de tráfico NPC y medir rendimiento.
- Mantener el proyecto Unreal como pendiente: la documentación actual no implica que exista un .uproject compilable.

## 14. Fuentes principales consultadas

- BA Data — Calles: https://data.buenosaires.gob.ar/dataset/calles
- BA Data — Manzanas: https://data.buenosaires.gob.ar/dataset/manzanas/resource/juqdkmgo-1384-resource
- BA Data — Parcelas: https://data.buenosaires.gob.ar/dataset/juqdkmgo-156/resource/8d8ffe66-9eb9-4f12-8f23-e1586a2d888d
- FADU-UBA — Cartografías: https://sites.google.com/fadu.uba.ar/atvp/inicio/sudoeste-de-la-ciudad-de-buenos-aires/cartograf%C3%ADas
- GCBA — Fondos documentales: https://buenosaires.gob.ar/gcaba_historico/catalogos-inventarios-y-registros/fondos-documentales
- GCBA — Fotogrametría: https://buenosaires.gob.ar/gcaba_historico/herramientas-para-la-generacion-de-datos-territoriales/fotogrametria-digital
- IGN — Geoservicios: https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/ServiciosOGC
- OpenStreetMap — Licencia: https://www.openstreetmap.org/copyright
- QGIS: https://github.com/qgis/QGIS
- BlenderGIS: https://github.com/domlysz/BlenderGIS
- RoadForge: https://github.com/YuuhenR/roadforge-osm-ue5-procedural-city
- OpenDRIVE UE: https://github.com/brifsttar/OpenDRIVE
- Procedural City Generation: https://github.com/Grzybojad/ProceduralCityGeneration
- KinetiForge: https://github.com/myoozy/KinetiForge-Vehicle-System
- SUMO: https://github.com/eclipse-sumo/sumo
- ue5-ai-traffic: https://github.com/rhapidfyre/ue5-ai-traffic
- CARLA: https://github.com/carla-simulator/carla
- CityGenerator: https://github.com/AlexKorotkin-creator/CityGenerator
- Unreal Chaos Vehicles: https://dev.epicgames.com/documentation/unreal-engine/chaos-vehicles

---

**Conclusión:** existe una combinación viable de herramientas y datos gratuitos para iniciar GTBA sin comprar planos ni licencias. El mayor vacío no es el software: es la cartografía histórica verificable de 1978. La estrategia correcta es construir una base actual abierta, corregirla con planos históricos y conservar por separado cada nivel de evidencia.
