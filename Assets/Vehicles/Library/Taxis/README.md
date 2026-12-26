# Taxis y configuraciones de servicio — Biblioteca GTBA

**Registros actuales:** 7. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| TAX-001 | Peugeot 404 | black_body_yellow_roof_taxi | P1 | `backlog` | `needs_local_photo_or_record` |
| TAX-002 | Peugeot 504 | black_body_yellow_roof_taxi | P1 | `backlog` | `needs_local_photo_or_record` |
| TAX-003 | Ford Falcon | black_body_yellow_roof_taxi | P2 | `research` | `CABA_official_tax_valuation_1977_1980` |
| TAX-004 | SIAM Di Tella 1500 | black_body_yellow_roof_taxi | P3 | `research` | `1960s_taxi_use_documented_1978_survival_pending` |
| TAX-005 | Chevrolet 400 | black_body_yellow_roof_taxi | P3 | `backlog` | `needs_local_photo_or_record` |
| TAX-006 | Dodge 1500 | black_body_yellow_roof_taxi | P3 | `backlog` | `needs_local_photo_or_record` |
| TAX-007 | Fiat 1500_or_125 | black_body_yellow_roof_taxi | P3 | `backlog` | `needs_local_photo_or_record` |

## Ford Falcon Taxi — relación con la familia histórica\n\nTAX-003 utiliza la base Standard del Falcon, con cambios de frente por serie. Desde 1973 hasta 1977 conserva una óptica redonda por lado con aro cuadrado; en 1978–1979 mantiene faros redondos tradicionales rodeados por cubreópticas cuadrados de plástico. La valuación oficial de CABA consultada identifica Falcon TAXI para años modelo 1977–1980; esto no acredita por sí solo la configuración exacta de cada unidad ni la frecuencia de flota. Véase [dossier Ford Falcon 1962–1979](../../../../archivo-automotor-argentino/FORD-FALCON-ARGENTINA-1962-1979.md).\n\n## Carpeta individual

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

### Modelos candidatos y nivel de evidencia

- **TAX-003 — Ford Falcon:** el Boletín Oficial de CABA, en la tabla de valuación publicada el 11-02-2016, identifica explícitamente la familia FORD / FALCON / TAXI para años modelo 1977, 1978, 1979 y 1980. Esto confirma la existencia administrativa de Falcon taxi de esos años modelo y justifica elevar el registro a `research`. No informa cantidad de unidades, frecuencia, versión de carrocería ni equipamiento; no permite afirmar que fuera el taxi predominante.
- **TAX-004 — SIAM Di Tella 1500:** de las primeras 14.500 unidades, 3.870 se destinaron a taxis; fue un modelo emblemático del servicio porteño en los años 60 y comienzos de los 70. La producción terminó en 1967. Para 1978 queda como posible superviviente excepcional, no como taxi común; por eso permanece en `research` y no se habilita su modelado como tráfico habitual.
- **TAX-001 — Peugeot 404, TAX-002 — Peugeot 504, TAX-005 — Chevrolet 400, TAX-006 — Dodge 1500 y TAX-007 — Fiat 1500/125:** no hay todavía evidencia suficiente de unidades porteñas fechadas que permita fijar su presencia y frecuencia en la flota de 1978. TAX-007 además mantiene sin resolver cuál de los dos Fiat se pretende identificar.

### Fuentes y límites

- [Boletín Oficial CABA — tabla de valuación de automotores, 11-02-2016, página 394](https://documentosboletinoficial.buenosaires.gob.ar/publico/20160211ax.pdf#page=394). Identifica FORD FALCON TAXI para años modelo 1977–1985; prueba administrativa retrospectiva, no volumen de flota.
- [DiFilm — Constitución, taxis y tránsito, 26-10-1978 (B-05176)](https://www.youtube.com/watch?v=TGGHdAcJcg0). Ficha audiovisual; uso de consulta, no de reproducción.
- [Boletín Oficial GCBA — Ordenanza 41.815/1986, texto original](https://boletinoficial.buenosaires.gob.ar/normativaba/norma/30221). Norma posterior; no prueba por sí sola la reglamentación vigente en 1978.
- [Infobae — historia del taxi porteño](https://www.infobae.com/sociedad/2019/08/04/el-taxi-de-la-cordialidad-una-revolucionaria-y-sorprendente-historia-de-buenos-aires/). Fuente periodística secundaria para la transición cromática de 1966 y los modelos históricos.
- [Clarín — el taxi porteño y sus modelos históricos](https://videos.clarin.com/ciudades/secreta-buenos-aires-monumento-taxi-porteno-puerto-madero-parise_0_ryMTTQtvXe.html). Fuente periodística secundaria; menciona Di Tella, Peugeot 404/504 y Falcon sin fijar frecuencia de flota en 1978.

**Conclusión de producción:** se puede fijar como criterio visual preliminar el taxi porteño negro/amarillo, con taxímetro y señalización de época todavía pendientes de evidencia visual. El Ford Falcon queda confirmado como modelo taxi por años modelo 1977–1980, pero su frecuencia y configuración concreta en CABA en 1978 no están determinadas. El SIAM Di Tella queda como superviviente excepcional posible. Los demás modelos siguen sin habilitación para modelado de taxi.
