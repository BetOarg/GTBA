# Hoja de ruta

Los estados iniciales son **PENDIENTE**. No hay funcionalidades de juego implementadas en este repositorio todavía.

## Fase 0 — Fundación
- [x] Crear repositorio y documentación base.
- [x] Definir política inicial de Git LFS y exclusiones.
- [ ] Confirmar licencia del código y política de assets.
- [ ] Configurar protección de `main` y reglas de PR.
- [ ] Verificar Git LFS desde un clon limpio.

## Fase 1 — Investigación y prueba GIS
- [x] Identificar fuentes gratuitas iniciales de calles, manzanas, parcelas y espacios verdes.
- [x] Definir el sector piloto conceptual de Palermo.
- [x] Documentar estructura GIS, registro de fuentes y procedimiento QGIS.
- [x] Identificar IDs exactos de cuatro recursos oficiales: calles, manzanas, espacios verdes públicos y barrios.
- [x] Crear descargador selectivo con manifiesto SHA-256 y licencias de dataset/recurso separadas.
- [x] Crear pipeline de validación, reproyección métrica y recorte al polígono administrativo actual de Palermo.
- [x] Crear generador de proyecto QGIS desde GeoPackage.
- [x] Crear exportador de coordenadas locales para Unreal que exige un origen medido explícitamente.
- [x] Definir CRS métrico de trabajo preliminar: EPSG:32721 (WGS 84 / UTM 21S).
- [ ] Ejecutar descarga local de archivos originales y verificar checksums.
- [ ] Ejecutar el pipeline y generar GeoPackage con datos reales.
- [ ] Abrir/revisar el proyecto QGIS y validar geometrías, cobertura y atributos.
- [ ] Confirmar licencias de recursos concretos y permisos de uso comercial/redistribución.
- [ ] Definir origen local Unreal y puntos de control físicos identificables.
- [ ] Comparar la base contemporánea con cartografía y aerofotografía histórica de distintos años de la década de 1970.
- [ ] Medir alineación y error residual.
- [ ] Ejecutar exportación local y prueba de escala en Unreal.

**Aceptación:** datos reales con procedencia/licencia registrada, CRS verificado, geometrías revisadas, origen medido y exportación reproducible. Los scripts incorporados no equivalen a una ejecución ni a validación histórica.

## Fase 2 — Unreal Engine 5 y vertical slice de conducción
- [x] Elegir Unreal Engine 5 como motor del proyecto.
- [x] Definir la arquitectura inicial del vertical slice.
- [x] Especificar el pipeline Blender → Unreal para vehículos.
- [x] Diseñar la red de carriles, estados de IA, semáforos y paradas.
- [x] Definir estructura lógica de carpetas y convenciones de nombres.
- [x] Documentar requisitos de hardware y prueba local de compatibilidad.
- [ ] Confirmar versión instalada de Unreal y toolchain cuando se tenga acceso al PC.
- [ ] Crear proyecto Unreal C++ real y compilar una build vacía Windows.
- [ ] Implementar vehículo jugador y controles arcade con Chaos Vehicles.
- [ ] Añadir cámara, colisiones, audio y luces.
- [ ] Construir el mapa piloto Palermo/Libertador.
- [ ] Modelar e integrar Ford Falcon del jugador.
- [ ] Implementar tráfico cercano y semáforos.
- [ ] Incorporar taxi Peugeot 504, Fiat 128 y Chevrolet Chevy.
- [ ] Integrar LO 1114 con carrocería documentada y parada.
- [ ] Añadir peatones básicos.
- [ ] Añadir perfiles día y noche.
- [ ] Medir rendimiento, memoria y estabilidad en el equipo objetivo.

**Aceptación:** proyecto Unreal real, build Windows reproducible, Falcon conducible, tráfico mínimo funcional y métricas de prueba registradas. No marcar por documentación solamente.


- [ ] Completar matriz de puntos de control geográfico (GCP) del Monumental a La Bombonera.
  - [x] Definir 18 anclas candidatas y distinguirlas de GCP medidos.
  - [x] Definir campos mínimos, método de georreferenciación, control de residuos y criterios de aceptación.
  - [ ] Inspeccionar imágenes/fichas IIAC individuales y obtener localizaciones exactas.
  - [x] Precisar metadatos de Transporte constitución (19-07-1977) y Transporte colectivo (15-07-1977).
  - [x] Identificar como posteriores a 1978 las unidades Retiro/Constitución (02-07-1980), Descartes Costanera (1980) y Palermo/San Telmo (10-1980).
  - [ ] Solicitar fecha exacta y ficha completa de las imágenes aéreas del puerto desde Vuelta de Rocha.
  - [ ] Solicitar al GCBA copias del Archivo Alberto Aquilino López y condiciones de reutilización.
  - [ ] Validar coordenadas, CRS, incertidumbre y permisos antes de producir GeoPackage.

## Fase 3 — Corredor urbano
- [x] Definir el alcance geográfico continuo Monumental (Belgrano/Bajo Belgrano, límite con Núñez) → La Bombonera, incluyendo Caminito y Vuelta de Rocha.
- [x] Crear investigación histórica por sectores con referencias fechadas para San Telmo, Retiro, Costanera Norte/Aeroparque, ambos estadios y La Boca.\n- [x] Registrar evidencia visual fechada adicional para Plaza Francia (1977), Monumental/Figueroa Alcorta (1978), Vuelta de Rocha y Caminito (1973), distinguiendo consulta protegida de reutilización autorizada.\n- [x] Localizar en IIAC el reportaje River/Boca de Daniel Merle (27 fotografías, 27-09-1979) y registrar su acceso/derechos pendientes.\n- [x] Localizar la serie documental Caminito del Museo Quinquela Martín (1954–1959) y el catálogo ACUMAR del fondo fotográfico del barrio.\n- [x] Separar la evidencia de puerto de La Boca (BOC-00) de la calle peatonal Caminito y Bombonera (BOC-01).\n- [x] Crear cronología estructurada de estados de estadios y observaciones históricas por fecha.
- [ ] Completar inventario de evidencias y permisos por sector: Belgrano, Palermo, Recoleta, Retiro, Centro, San Telmo y La Boca.\n  - [x] Recoleta: inventario IIAC de Plaza Francia fechado 23-08-1977; permiso de reproducción pendiente.\n  - [x] Monumental: registro DiFilm 1978 de la aproximación por Figueroa Alcorta; uso de fotogramas protegido.\n  - [x] La Boca: registros DiFilm 1973 para Vuelta de Rocha y Caminito; uso de fotogramas protegido.\n  - [x] Archivo IIAC: reportaje River/Boca, 27-09-1979; 27 fotos, acceso digital y permiso de reproducción pendientes.\n  - [x] MBQM/ACUMAR: localizar fondos y serie Caminito para consultas de piezas individuales.\n  - [ ] Conseguir planos/fotos con derechos compatibles y puntos de control medibles para todos los sectores.
- [ ] Obtener y contrastar cartografía histórica georreferenciable y puntos de control para el corredor completo.
- [ ] Reconstruir geometría histórica de calles, manzanas, parques, costa y accesos con fuentes trazables.
- [ ] Crear grafo vial continuo para la ambientación de la década de 1970, validando sentidos, carriles, intersecciones y señalización con fuentes argentinas fechadas. No fijar un único año para todo el escenario.
- [ ] Construir blockout urbano continuo y sus variantes temporales donde existan cambios fechados.

**Aceptación:** recorrido continuo desde el Monumental hasta La Bombonera, incluyendo Caminito y Vuelta de Rocha, con geometría y grafo vial trazables, estados temporales documentados y rendimiento medido.

## Fase 4 — Mundo vivo
- [ ] Simular flujos de tráfico offline con SUMO si aporta valor al pipeline.
- [ ] Ampliar tráfico NPC dentro de Unreal.
- [ ] Implementar peatones y navegación peatonal.
- [ ] Semáforos y reglas de circulación.
- [ ] Colectivos con rutas, paradas, puertas y ascenso/descenso.
- [ ] Taxis con detención y recogida/descenso de pasajeros.
- [ ] Perfiles de densidad por zona y horario.
- [ ] Ciclo día/noche y clima.
- [ ] Audio ambiental de época.

**Especificación de vehículos y tráfico:** [Vehículos y tránsito — Buenos Aires, década de 1970](vehiculos-y-transito-1978.md).

**Plan de Unreal:** [Implementación del vertical slice](unreal/plan-implementacion-vertical-slice.md).

**Pipeline de modelos:** [Blender → Unreal](unreal/pipeline-blender-vehiculos.md).

**Arquitectura de tráfico:** [Red de carriles y tráfico IA](unreal/arquitectura-trafico.md).

**Fichas de activos prioritarios:** [Falcon, taxi, autos y LO 1114](unreal/fichas-vehiculos-prioritarios.md).

**Diseño del nivel piloto:** [Blockout Palermo/Libertador](unreal/blockout-palermo-libertador.md).

**Producción de modelos 3D:** [Registro de activos 3D](registro-activos-3d.md).

**Catálogo estructurado:** [Assets/Vehicles/catalog.csv](../Assets/Vehicles/catalog.csv), validado automáticamente en CI.

**Flota especial:** [Investigación de vehículos de emergencia](investigacion-vehiculos-emergencia.md).

### Producción 3D — lote 00
- [x] Definir diez módulos de blockout de entorno.
- [x] Incorporar generador procedural Blender y convención de exportación GLB.
- [x] Registrar los diez activos y distinguir fuentes de modelos generados.
- [x] Generar diez GLB de blockout geométrico y validar estructura/ZIP.
- [ ] Ejecutar Blender y generar archivo maestro .blend; revisar pivotes y escena editable.
- [ ] Importar los módulos a Unreal y verificar colisiones/rendimiento.
- [ ] Aprobar referencias históricas antes de sustituir placeholders por modelos de época.

## Fase 5 — Gameplay
- [ ] Misiones y checkpoints.
- [ ] Desafíos contrarreloj.
- [ ] Persecuciones ficticias.
- [ ] Guardado y opciones.
- [ ] Progresión y pruebas de balance.

## Fase 6 — Optimización y distribución
- [ ] Perfiles gráficos.
- [ ] LOD, streaming y memoria.
- [ ] Pruebas en hardware objetivo.
- [ ] Compilaciones versionadas.
- [ ] Documentación de instalación y distribución.

## Criterio de avance

No pasar una fase a VERDE por documentación escrita. Exigir artefacto, prueba reproducible y evidencia.

### Producción 3D — lote 01: vehículos proxy
- [x] Generar proxy genérico de sedán y colectivo en GLB.
- [x] Reabrir los dos GLB, verificar geometría, bounds y manifiesto.
- [ ] Importar en Unreal y comprobar escala, ejes, cámara y colisiones.
- [ ] Reemplazar proxies por modelos históricos solo con referencias, cotas y licencias verificadas.

### Producción 3D — Falcon Standard 1978
- [x] Identificar la variante Standard y separar sus rasgos de Deluxe/Futura/Sprint.
- [x] Incorporar dimensiones de folleto de Ford Motor Argentina transcritas y fuentes de diseño de la línea 1978.
- [x] Generar concepto GLB low-poly con 62 componentes y bounds comprobados.
- [ ] Refinar superficies, puertas, paneles, cristales, UV y materiales.
- [ ] Validar escala, pivotes, colisiones y visualización en Unreal.
- [ ] Crear variantes taxi y patrullero solo después de documentar su equipamiento y librea.

### Falcon Standard 1978 — interior
- [x] Generar blockout de cabina con asientos, tablero, volante, palanca, paneles y pedales.
- [ ] Contrastar distribución interior con fotografías de época y documentación de la variante Standard.
- [ ] Separar volante, pedales, puertas y otros elementos para interacción.
- [ ] Diseñar cámara cockpit y verificar visibilidad en Unreal.
