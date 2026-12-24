# Ford Falcon Standard 1978 — modelo conceptual 3D

**Estado:** concepto low-poly generado como GLB y validado estructuralmente. No es una réplica final ni una digitalización de un vehículo existente.

## Identificación de variante

Se eligió **Falcon Standard sedán 1978** para el primer modelo de referencia de CAR-001. No se mezclaron rasgos del Futura, Sprint, Rural ni Ranchero. La documentación de línea 1978 distingue variantes y señala que Standard/Taxi empleaban faros circulares, mientras que Deluxe/Futura usaban ópticas rectangulares. La Standard llevaba espejo exterior cuadrado cromado, ausencia de molduras laterales, manijas embutidas, ventilación vertical en el parante trasero y parrilla plástica de barras verticales.

## Dimensiones publicadas

| Parámetro | Valor |
|---|---:|
| Largo | 4.730 mm |
| Ancho de carrocería | 1.790 mm |
| Alto | 1.400 mm |
| Distancia entre ejes | 2.780 mm |
| Trocha delantera | 1.410 mm |
| Trocha trasera | 1.380 mm |

Los valores se atribuyen a un folleto de Ford Motor Argentina transcrito por Archivo de autos. El ancho publicado es de carrocería; espejos y otros salientes pueden ampliar los bounds del modelo. El radio de giro y las cotas de neumáticos se deben verificar por variante antes de cerrar física.

## Rasgos incorporados al concepto

- Carrocería sedán de cuatro puertas y proporciones generales.
- Parrilla frontal con barras verticales.
- Faros delanteros circulares, variante Standard.
- Indicadores delanteros envolventes simplificados.
- Luces traseras ampliadas y luz de retroceso.
- Manijas embutidas.
- Espejos cuadrados cromados.
- Ventilas verticales en el parante trasero.
- Paragolpes cromados.
- Ruedas y neumáticos de blockout.

Los rasgos de diseño se basan en documentación de la línea 1978. Las superficies curvas, perfiles, cristales, paneles y detalles siguen siendo una reconstrucción geométrica artística; no se midieron de planos CAD ni de un ejemplar físico.

## Fuentes consultadas

1. **Archivo de autos — Ford Falcon Standard 1978.** Transcribe dimensiones y ficha mecánica desde folleto de Ford Motor Argentina: https://archivodeautos.blogspot.com/2012/02/ford-falcon-standard-1978.html
2. **Todo Falcon — línea 1978.** Describe diferencias de parrilla, faros, espejos, molduras, manijas, ventilas y luces traseras: https://todofalcon.com.ar/falcon78.htm
3. **ACA, revista Autoclub, octubre de 1978.** Publicidad contemporánea del nuevo Falcon '78 y cambios de diseño: https://www.autoclub.org.ar/digital/autoclub/AutoClub_099_Oct%2078.pdf#page=2
4. **Wikimedia Commons — Ford Falcon 1978.jpg.** Fotografía de un Falcon argentino, licenciada CC BY 2.0; referencia visual auxiliar, no textura incluida en el modelo: https://commons.wikimedia.org/wiki/File:Ford_Falcon_1978.jpg

La fotografía Commons se atribuye a su autor según la ficha individual y la licencia CC BY 2.0 si se reutiliza. La publicidad del ACA y las imágenes de archivo se consultaron como fuentes; no se incorporaron sus píxeles al GLB. Los derechos de esas publicaciones deben revisarse antes de redistribuir imágenes.

## Archivos y reproducción

- Generador: `scripts/generate_falcon_1978_standard.py`
- Dependencia: Python 3.10+ y `trimesh`.
- Salida: `Build/3D/Vehicles/CAR-001_Ford_Falcon_1978_Standard_Concept.glb`
- Unidad: metros. El generador trabaja con X hacia delante y Z arriba; `scripts/vehicle_glb.py` convierte a los ejes de glTF (Y arriba, frente en +Z).
- Malla: 62 componentes low-poly separados por nombre.
- Materiales: colores planos; no hay texturas ni logotipos.

## Estado de producción

- GLB generado y reabierto con trimesh.
- 62 componentes y bounds finitos comprobados.
- Largo visual total de 4,73 m tras ajustar los paragolpes y faros.
- El ancho de bounds incluye espejos; el ancho de carrocería nominal es 1,79 m.
- No están validados UVs, LODs, colisiones, pivotes de ruedas, rig, suspensión, motor, física ni importación Unreal.
- No usar como Falcon policial: la variante patrullero requiere un modelo derivado, evidencia de equipamiento y rotulación policial.

## Próxima revisión

1. Contrastar la silueta con fotografías frontal, lateral, trasera y tres cuartos de la variante Standard 1978.
2. Sustituir los volúmenes geométricos por superficies con curvatura controlada.
3. Separar puertas, capó, baúl, cristales, paragolpes, parrilla y ópticas como piezas editables.
4. Añadir UVs, materiales y LODs después de aprobar la forma.
5. Importar en Unreal y medir escala, pivotes y colisiones.


## Interior conceptual — blockout de cabina

Se añadió un segundo GLB derivado que conserva el exterior y agrega un interior de juego provisional:

- Dos asientos delanteros separados con respaldos y apoyacabezas simplificados.
- Banco trasero.
- Tablero y zona de instrumentos sin grafismos históricos.
- Volante, columna de dirección, palanca de cambios.
- Consola central, paneles interiores de puertas y pedales.
- 90 componentes geométricos en total y 1.152 vértices en la escena exportada.

Generador: `scripts/generate_falcon_1978_interior.py`. Reconstruye el exterior por su cuenta y produce `CAR-001_Ford_Falcon_1978_Standard_Interior_Concept.glb`.

**Límite histórico:** no se dispone todavía de un plano de cabina o un conjunto de fotografías de interior de la variante Standard 1978 con permiso de reutilización. La distribución y las formas del interior son un blockout funcional para cámara en primera persona, no una reconstrucción de fábrica. No se deben atribuir al modelo materiales, instrumentos, tapicería ni cotas originales.
