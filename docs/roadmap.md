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
- [x] Crear herramienta de descarga BA Data con manifiesto SHA-256 y modo dry-run.
- [ ] Ejecutar descarga local de archivos originales y verificar los checksums.
- [ ] Validar CRS, geometrías, cobertura y atributos de las capas.
- [ ] Obtener planos históricos de alta resolución con derechos de uso verificados.
- [ ] Definir CRS métrico de trabajo, origen local Unreal y puntos de control.
- [ ] Preparar AOI real con calles, manzanas, espacios verdes y puntos de control.
- [ ] Validar escala, alineación y error residual.
- [ ] Probar exportación reproducible a Unreal.

**Aceptación:** datos con procedencia/licencia registrada, coordenadas verificadas y exportación reproducible. La herramienta de descarga y el diseño del procedimiento no equivalen a descarga/validación ejecutadas.

## Fase 2 — Vertical slice de conducción
- [ ] Crear proyecto Unreal real.
- [ ] Fijar versión de Unreal y toolchain.
- [ ] Implementar vehículo original y controles arcade.
- [ ] Comparar Chaos Vehicles y KinetiForge.
- [ ] Añadir cámara, colisiones y recorrido de prueba.
- [ ] Integrar un sector urbano pequeño.
- [ ] Añadir estados día y noche.

**Aceptación:** build Windows ejecutable y prueba de conducción documentada.

## Fase 3 — Corredor urbano
- [ ] Extender hacia Recoleta y Palermo.
- [ ] Incorporar Bosques, lagos y Rosedal.
- [ ] Incorporar Costanera Norte.
- [ ] Extender hacia Belgrano y Núñez.
- [ ] Añadir calles interiores y conexiones continuas.

**Aceptación:** recorrido continuo entre sectores implementados, con rendimiento medido.

## Fase 4 — Mundo vivo
- [ ] Simular flujos de tráfico offline con SUMO.
- [ ] Implementar tráfico NPC dentro de Unreal.
- [ ] Implementar peatones y navegación peatonal.
- [ ] Semáforos y reglas de circulación.
- [ ] Ciclo día/noche y clima.
- [ ] Audio ambiental de época.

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
