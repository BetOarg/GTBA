# Emergencias — Biblioteca GTBA

**Registros actuales:** 6. Fuente de verdad: [catálogo maestro](../../catalog.csv).

| ID | Modelo | Variante/configuración | Prioridad | Estado | Evidencia |
|---|---|---|---|---|---|
| EMG-001 | Ford Falcon | patrullero PFA documentado en filmación porteña de 1970; versión 1978 pendiente | P1 | `research` | `DiFilm_PFA_Falcon_patrol_footage_1970` |
| EMG-002 | Rambler Classic Cross Country 660 (base 1967) | ambulancia comunitaria documentada en Santa Teresita antes de 1978; CABA pendiente | P2 | `research` | `Huellas_y_vivencias_Santa_Teresita_2016_p84` |
| EMG-003 | MAN 16.168 PFA | autobomba/tanque en servicio desde 1972; carrocería exacta desconocida | P1 | `research` | `BOS_Fahrzeuge_PFA_MAN_16_168_1972_service_record` |
| EMG-004 | other_fire_support | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |
| EMG-005 | other_ambulance | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |
| EMG-006 | other_police_vehicle | period_vehicle_if_documented | P3 | `backlog` | `needs_local_evidence` |

## Ficha individual — EMG-002

- [Rambler Cross Country ambulancia — dossier de investigación](EMG-002_Rambler-Cross-Country-Ambulance/README.md)

La fuente histórica consultada documenta el uso de Cross Country como ambulancia y carroza fúnebre, pero no identifica por sí sola una unidad de Buenos Aires en 1978, organismo, taller de conversión ni librea. No crear insignias ni equipamiento médico específico sin referencia.

## Ficha individual — EMG-003

- [MAN-Metz — autobombas de Bomberos](EMG-003_MAN-Metz-Fire-Engine/README.md)

No fusionar la MAN-Metz de 1957 de Bomberos Voluntarios de Mercedes con la MAN 16.168 fotografiada en Retiro. La carrocería de esta última no está identificada; ninguna fuente consultada confirma por sí sola una unidad concreta en servicio en 1978.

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


## Evidencia nueva: patrullero Ford Falcon PFA (1970)

El archivo audiovisual DiFilm identifica un patrullero Ford Falcon de la comisaría 24ª de la Policía Federal en un registro de calles porteñas fechado en 1970. Es evidencia directa del uso del Falcon por la PFA en Buenos Aires, pero no autoriza a copiar esa misma carrocería, insignias o equipamiento a un Falcon 1978 sin otra referencia. El material audiovisual conserva derechos de archivo; usarlo como referencia de investigación no implica permiso de redistribución.

- [DiFilm — Operativo policial en calles porteñas y Gran Buenos Aires, 1970](https://www.youtube.com/watch?v=Bvb6tJAQSgY).

## Evidencia nueva: ambulancia Rambler Cross Country (Santa Teresita)

El libro *Huellas y vivencias: 70 años de Santa Teresita* recoge el testimonio de Juan Franco Zaiacometti: antes de 1978 una asociación local compró una Rambler Cross Country para funcionar como ambulancia comunitaria. La fuente identifica la localidad y el uso, pero no una unidad porteña. Se conserva como conversión documentada fuera de CABA, útil para reconstruir el concepto de adaptación, no como librea de Buenos Aires.

- [Biblioteca Popular Alfonsina Storni / Marta Rosa Mutti, *Huellas y vivencias*, 2016, p. 84](https://www.avataresletras.com/marta-mutti/huellas-vivencias.pdf#page=81).

## Corrección de identificación: MAN 16.168 de Bomberos PFA

El registro especializado BOS-Fahrzeuge identifica una MAN 16.168 de Bomberos de la Policía Federal en Buenos Aires, con año de fabricación y alta de servicio 1972 y baja entre 2011 y 2021. La continuidad temporal cubre 1978. La carrocería figura como desconocida: no debe etiquetarse como Metz ni modelarse con una carrocería concreta hasta hallar fotografías/documentación que lo demuestren.

- [BOS-Fahrzeuge — MAN 16.168, Bomberos PFA, Buenos Aires](https://bos-fahrzeuge.info/einsatzfahrzeuge/46884/Buenos_Aires_-_Bomberos_PFA_-_TLF_-_2013_aD/photo/46886).

## Flota municipal: evidencia administrativa de 1978

El Decreto 4549/1978 de la Municipalidad de Buenos Aires confirma que existía una flota municipal de máquinas viales y automotores, con unidades de diversas marcas y modelos, y que se evaluaba su renovación parcial. La norma crea una comisión técnica para determinar tipos, marcas y unidades de producción. No enumera los modelos finalmente seleccionados ni permite asignar una marca o decoración concreta a un vehículo municipal de 1978.

- [Boletín Oficial de la Ciudad — Decreto 4549/1978, publicado el 28-07-1978](https://boletinoficial.buenosaires.gob.ar/normativaba/norma/59601).
