# Pipeline Blender → Unreal para vehículos de GTBA

**Estado:** especificación de producción. Los modelos 3D todavía no están construidos.

## 1. Objetivo

Crear vehículos originales en Blender, editables y optimizados para Unreal Engine 5. El mismo modelo base podrá generar variantes visuales, pero las diferencias de carrocería, parrilla, ópticas, paragolpes, ruedas e interiores deben conservarse por versión histórica.

## 2. Orden de producción

1. Ford Falcon sedán: vehículo del jugador.
2. Peugeot 504: taxi y tráfico; compartir geometría base solo si la variante documentada coincide.
3. Fiat 128: tráfico.
4. Chevrolet Chevy: tráfico.
5. Mercedes-Benz LO 1114: colectivo completo con carrocería porteña documentada.
6. Elementos de entorno y vehículos adicionales.

No iniciar todos los vehículos simultáneamente. Cerrar el pipeline con el Falcon antes de multiplicar activos.

## 3. Unidades y ejes

- Trabajar en Blender con unidades métricas.
- Aplicar transformaciones antes de exportar.
- Mantener el origen del vehículo en el centro del eje trasero o en un origen de chasis documentado; escoger uno y no cambiarlo entre variantes.
- Definir eje longitudinal, lateral y vertical de manera consistente.
- Exportar FBX con escala/unidades comprobadas en una escena de prueba.
- No usar dimensiones inventadas: registrar las dimensiones de referencia y marcar como aproximadas las que no tengan fuente.

## 4. Colecciones y objetos

Ejemplo de organización para un auto:

```text
VEH_Falcon_1978
├── BODY
├── CHASSIS
├── GLASS
├── INTERIOR
├── DASHBOARD
├── BUMPER_FRONT
├── BUMPER_REAR
├── LIGHTS_FRONT
├── LIGHTS_REAR
├── WHEEL_FL_FL
├── WHEEL_FL_FR
├── WHEEL_RL_RL
├── WHEEL_RL_RR
├── STEERING_WHEEL
├── DOORS
└── COLLISION_PROXY
```

La nomenclatura final debe distinguir claramente las cuatro ruedas. No separar piezas sin motivo técnico; usar materiales y piezas independientes cuando se necesite animación, variantes o sustitución.

## 5. Geometría y LOD

- Silueta y proporciones correctas antes de detalles.
- Mantener geometría limpia, normales coherentes y sin caras internas innecesarias.
- Crear colisión simple independiente del modelo visual.
- LOD0 para vehículo cercano; LOD1/LOD2 para distancias medias/lejos.
- Reducir interior y detalles no visibles según distancia.
- No modelar tornillos, textos minúsculos ni mecanismos internos que no se vean.
- Compartir materiales y texturas donde sea razonable.
- No usar Nanite como solución automática para vehículos; evaluar la versión y el presupuesto de GPU.

## 6. Piezas funcionales

Para el Falcon del jugador:
- cuatro ruedas separadas y pivotes correctos;
- dirección en ruedas delanteras;
- luces delanteras y traseras;
- luces de freno;
- reversa;
- volante opcional animado;
- puertas y capó solo si el gameplay lo necesita;
- colisión de carrocería y colisiones simplificadas;
- sockets para cámara, audio y efectos.

Para tráfico NPC:
- priorizar ruedas, luces y silueta;
- simplificar interior;
- evitar animaciones costosas si no son visibles.

Para el LO 1114:
- chasis, ejes, ruedas y carrocería como componentes separados;
- puertas, cartelera, ventanas y luces;
- pivotes de ruedas y puerta de pasajeros;
- interior simplificado visible desde ventanillas;
- colisión de carrocería y colisión de ruedas separadas;
- altura de piso, batalla y voladizos documentados cuando haya fuentes.

## 7. Materiales y texturas

- Pinturas de carrocería separadas de vidrio, goma, metal y cromados.
- Evitar reflectividad excesiva; reproducir materiales de la época con moderación.
- Usar texturas empaquetadas cuando convenga.
- Mantener atlas compartidos para variantes compatibles.
- No incluir marcas, logotipos, insignias o libreas reales si no se ha comprobado el derecho de uso.
- Para empresas de colectivo, usar diseños ficticios de inspiración histórica si no hay permiso/documentación suficiente; identificarlos como recreación.

## 8. Exportación

- Exportar cada activo o conjunto de piezas con preset documentado.
- Incluir malla visual y colisión por separado.
- Verificar escala, orientación, pivotes, nombres y materiales en una escena de importación.
- No aplicar cambios de escala después de importar sin actualizar documentación.
- Conservar el .blend fuente y el archivo exportado con hashes en el registro de activos.
- La licencia del modelo propio debe quedar clara; las referencias fotográficas no se incorporan como texturas sin permiso.

## 9. Control de calidad por activo

- [ ] Ficha histórica y variante exacta.
- [ ] Referencias frontal, trasera, lateral y tres cuartos.
- [ ] Dimensiones o proporciones justificadas.
- [ ] Licencia y procedencia registradas.
- [ ] Archivo Blender editable.
- [ ] Transformaciones aplicadas.
- [ ] Pivotes y ruedas revisados.
- [ ] Colisiones simples.
- [ ] Materiales nombrados.
- [ ] Exportación de prueba.
- [ ] Importación Unreal y escala comprobada.
- [ ] LOD y rendimiento revisados.
- [ ] Estado actualizado en `Assets/Vehicles/catalog.csv`.

## 10. Fuentes y licencias

Los documentos y fotografías de referencia sirven para investigación; no se copian a modelos, texturas ni materiales sin autorización. Priorizar modelado propio y referencias con licencias compatibles con el uso final.


## 11. Producción de entorno — lote 00

El primer lote procedural de entorno está especificado en [produccion-3d-lote-00-entorno.md](produccion-3d-lote-00-entorno.md). El generador `scripts/generate_environment_blockout_blender.py` crea diez módulos genéricos, guarda un archivo maestro Blender y exporta un GLB por módulo.

Este lote valida el flujo de geometría modular; no es un levantamiento histórico. Las dimensiones son placeholders de diseño, y los modelos de semáforo, lámpara, árbol y refugio no se presentan como diseños porteños de 1978. La ejecución requiere Blender 3.6+ y debe verificarse en la máquina local. La importación Unreal y las colisiones siguen pendientes.
