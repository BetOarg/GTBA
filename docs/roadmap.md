# Hoja de ruta

Los estados iniciales son **PENDIENTE**. No hay funcionalidades de juego implementadas en este repositorio todavía.

## Fase 0 — Fundación
- [x] Crear repositorio y documentación base.
- [x] Definir política inicial de Git LFS y exclusiones.
- [ ] Confirmar licencia del código y política de assets.
- [ ] Configurar protección de `main` y reglas de PR.
- [ ] Verificar Git LFS desde un clon limpio.

## Fase 1 — Investigación y prueba GIS
- [ ] Reunir fuentes históricas para San Telmo–Microcentro–Retiro.
- [ ] Identificar mosaicos aéreos históricos y condiciones de uso.
- [ ] Definir CRS de trabajo y origen local Unreal.
- [ ] Preparar un sector de prueba con calles, manzanas y puntos de control.
- [ ] Validar escala y alineación.

**Aceptación:** datos con procedencia/licencia registrada, coordenadas verificadas y exportación reproducible.

## Fase 2 — Vertical slice de conducción
- [ ] Crear proyecto Unreal real.
- [ ] Implementar vehículo original y controles arcade.
- [ ] Añadir cámara, colisiones y recorrido de prueba.
- [ ] Integrar un sector urbano pequeño.
- [ ] Crear estados día y noche.

**Aceptación:** build Windows ejecutable y prueba de conducción documentada.

## Fase 3 — Corredor urbano
- [ ] Extender hacia Recoleta y Palermo.
- [ ] Incorporar Bosques, lagos y Rosedal.
- [ ] Incorporar Costanera Norte.
- [ ] Extender hacia Belgrano y Núñez.
- [ ] Añadir calles interiores y conexiones continuas.

**Aceptación:** recorrido continuo entre sectores implementados, con rendimiento medido.

## Fase 4 — Mundo vivo
- [ ] Tráfico y rutas.
- [ ] Peatones.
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
