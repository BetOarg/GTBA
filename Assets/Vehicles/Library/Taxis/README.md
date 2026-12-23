# Taxis y configuraciones de servicio — Biblioteca GTBA

**Registros actuales:** 7. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| TAX-001 | Peugeot 404 | black_body_yellow_roof_taxi | P1 | `backlog` | `needs_local_photo_or_record` |
| TAX-002 | Peugeot 504 | black_body_yellow_roof_taxi | P1 | `backlog` | `needs_local_photo_or_record` |
| TAX-003 | Ford Falcon | black_body_yellow_roof_taxi | P2 | `backlog` | `needs_local_photo_or_record` |
| TAX-004 | SIAM Di Tella 1500 | black_body_yellow_roof_taxi | P3 | `backlog` | `needs_local_photo_or_record` |
| TAX-005 | Chevrolet 400 | black_body_yellow_roof_taxi | P3 | `backlog` | `needs_local_photo_or_record` |
| TAX-006 | Dodge 1500 | black_body_yellow_roof_taxi | P3 | `backlog` | `needs_local_photo_or_record` |
| TAX-007 | Fiat 1500_or_125 | black_body_yellow_roof_taxi | P3 | `backlog` | `needs_local_photo_or_record` |

## Carpeta individual

Al iniciar el modelado, crear `<ID>_<modelo>_<año>/` y su ficha `README.md`. Mantener dentro `Source/`, `Exports/GLB/`, `Exports/Unreal/` y `References/` cuando existan archivos reales.

## Ficha mínima obligatoria

- Año y variante exactos.
- Cotas verificadas, batalla, trochas y configuración mecánica.
- Vistas frontal, trasera, lateral, tres cuartos e interior.
- Fuentes fechadas y licencia/procedencia.
- Exterior, interior, ruedas, luces, materiales y partes móviles.
- Archivo Blender, exportaciones, escala, pivote, colisiones y LOD.
- Estado de importación Unreal, QA histórico y rendimiento.

No asumir detalles ausentes: dejarlos como pendientes. No marcar como modelado ni validado sin comprobación.

## Evidencia histórica — taxis porteños en 1978

### Identificación cromática

La bibliografía histórica consultada atribuye a una disposición municipal de 1966 la adopción del esquema negro en la mitad inferior de la carrocería y amarillo en la mitad superior. Por lo tanto, el patrón bicolor es coherente con el Buenos Aires de 1978. La fecha exacta y el número de la norma de 1966 deben cotejarse con el texto original antes de citarlo como norma primaria: una búsqueda del Boletín Oficial local recuperó el Decreto 6932/1966, pero este promulga la Ordenanza 21.305 sobre circulación vial y no es la norma de colores de taxis.

Como corroboración normativa posterior, la Ordenanza 41.815/1986 describe negro abajo, amarillo arriba y en parantes/techo, además de una identificación circular en las puertas. Es una norma posterior al período del juego: sirve para documentar la continuidad del esquema, pero no debe trasladarse automáticamente cada detalle gráfico de 1986 a 1978.

### Evidencia audiovisual del período

El archivo DiFilm cataloga un registro filmado en Constitución el 26-10-1978. La descripción identifica taxis circulando por calles de Capital Federal, un pasajero abordando un taxi frente a la estación Constitución y colectivos y automóviles en el entorno. La ficha no identifica marca/modelo de los taxis ni describe con precisión sus carteles o leyendas. El material está protegido por derechos de autor: consulta de referencia únicamente, sin incorporar fotogramas al juego ni redistribuirlos sin autorización.

### Modelos candidatos: no elevar todavía a flota confirmada

La historia del taxi porteño menciona SIAM Di Tella, Peugeot 404, Peugeot 504 y Ford Falcon como modelos asociados al servicio en distintas etapas. Sin embargo, las referencias consultadas no prueban la participación ni la frecuencia concreta de cada modelo en la flota de CABA durante 1978. Mantener TAX-001 a TAX-007 en backlog hasta localizar fotografías fechadas, registros de habilitación o fuentes contemporáneas que identifiquen unidades y años.

### Fuentes y límites

- [DiFilm — Constitución, taxis y tránsito, 26-10-1978 (B-05176)](https://www.youtube.com/watch?v=TGGHdAcJcg0). Ficha audiovisual; uso de consulta, no de reproducción.
- [Boletín Oficial GCBA — Ordenanza 41.815/1986, texto original](https://boletinoficial.buenosaires.gob.ar/normativaba/norma/30221). Norma posterior; no prueba por sí sola la reglamentación vigente en 1978.
- [Infobae — historia del taxi porteño](https://www.infobae.com/sociedad/2019/08/04/el-taxi-de-la-cordialidad-una-revolucionaria-y-sorprendente-historia-de-buenos-aires/). Fuente periodística secundaria para la transición cromática de 1966 y los modelos históricos.
- [Clarín — el taxi porteño y sus modelos históricos](https://videos.clarin.com/ciudades/secreta-buenos-aires-monumento-taxi-porteno-puerto-madero-parise_0_ryMTTQtvXe.html). Fuente periodística secundaria; menciona Di Tella, Peugeot 404/504 y Falcon sin fijar flota 1978.

**Conclusión de producción:** se puede fijar como criterio visual preliminar el taxi porteño negro/amarillo, con taxímetro y señalización de época pendiente de evidencia visual. No asignar todavía un modelo específico como taxi común o predominante de 1978.