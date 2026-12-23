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
- [ ] Comparar la base contemporánea con aerofotografía/planos de 1978.
- [ ] Medir alineación y error residual.
- [ ] Ejecutar exportación local y prueba de escala en Unreal.

**Aceptación:** datos reales con procedencia/licencia registrada, CRS verificado, geometrías revisadas, origen medido y exportación reproducible. Los scripts incorporados no equivalen a una ejecución ni a validación histórica.

## Fase 2 — Validación de motor y vertical slice de conducción
- [x] Documentar los requisitos oficiales de hardware y la prueba local de compatibilidad.
- [ ] Ejecutar diagnóstico de CPU, RAM, GPU, VRAM, disco y versiones instaladas.
- [ ] Abrir un proyecto vacío en la versión de Unreal instalada, si existe.
- [ ] Medir una escena mínima y compilar una build Windows de prueba.
- [ ] Si Unreal no es viable, comparar Godot con el mismo prototipo mínimo antes de cambiar de motor.
- [ ] Aprobar motor y versión con evidencia de ejecución local.
- [ ] Crear proyecto de juego real.
- [ ] Implementar vehículo original y controles arcade.
- [ ] Comparar Chaos Vehicles y KinetiForge si Unreal queda aprobado.
- [ ] Añadir cámara, colisiones y recorrido de prueba.
- [ ] Integrar un sector urbano pequeño.
- [ ] Añadir estados día y noche.
- [ ] Modelar y validar el primer vehículo jugable con ficha histórica.
- [x] Inventariar permanentemente modelos y variantes en Assets/Vehicles/catalog.csv.
- [x] Definir estados de producción, evidencia y criterios de aceptación.
- [x] Añadir validación automática del catálogo al CI.
- [ ] Incorporar primer vehículo de tráfico y primer colectivo con carrocería documentada.

**Aceptación:** build Windows ejecutable y prueba de conducción documentada. El primer corte visual debe incluir tránsito reconocible de 1978, no solo un auto aislado.

## Fase 3 — Corredor urbano
- [ ] Extender hacia Recoleta y Palermo.
- [ ] Incorporar Bosques, lagos y Rosedal.
- [ ] Incorporar Costanera Norte.
- [ ] Extender hacia Belgrano y Núñez.
- [ ] Añadir calles interiores y conexiones continuas.

**Aceptación:** recorrido continuo entre sectores implementados, con rendimiento medido.

## Fase 4 — Mundo vivo
- [ ] Simular flujos de tráfico offline con SUMO.
- [ ] Implementar tráfico NPC dentro del motor aprobado.
- [ ] Implementar peatones y navegación peatonal.
- [ ] Semáforos y reglas de circulación.
- [ ] Colectivos con rutas, paradas, puertas y ascenso/descenso.
- [ ] Taxis con detención y recogida/descenso de pasajeros.
- [ ] Perfiles de densidad por zona y horario.
- [ ] Ciclo día/noche y clima.
- [ ] Audio ambiental de época.

**Especificación de vehículos y tráfico:** [Vehículos y tránsito — Buenos Aires, 1978](vehiculos-y-transito-1978.md).

**Producción de modelos 3D:** [Registro de activos 3D](registro-activos-3d.md).

**Catálogo estructurado:** [Assets/Vehicles/catalog.csv](../Assets/Vehicles/catalog.csv), validado automáticamente en CI.

**Flota especial:** [Investigación de vehículos de emergencia](investigacion-vehiculos-emergencia.md).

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
