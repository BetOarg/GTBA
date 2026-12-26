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

## Ford Falcon patrullero — límite de identificación\n\nEMG-001 se vincula con la familia Falcon, pero la filmación DiFilm fechada en 1970 no determina con certeza serie, acabado, motorización ni detalles de librea. No asumir que la unidad de 1970 corresponde a un Falcon 1978. Para diferencias de carrocería y ópticas por año, consultar [dossier Ford Falcon 1962–1979](../../../../archivo-automotor-argentino/FORD-FALCON-ARGENTINA-1962-1979.md).\n\n## Carpeta individual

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


## Evidencia institucional: coordinación de ambulancias en Buenos Aires

La historia institucional del Gobierno de la Ciudad sitúa en **1963** la creación del Centro Informativo Permanente para Emergencias y Catástrofes (CIPEC), dependiente de la Secretaría de Salud, para coordinar las comunicaciones del funcionamiento de las ambulancias y la atención de emergencias. En **1969**, tras la desactivación de la Asistencia Pública, el CIPEC incorporó funciones adicionales. Esto confirma que en 1978 existía una estructura institucional de coordinación de ambulancias en la ciudad; **no identifica marcas, modelos, carrocerías, libreas ni cantidad de unidades**. No se debe proyectar retrospectivamente la flota del SAME moderno.

- [Buenos Aires Ciudad — Historia del S.A.M.E.](https://buenosaires.gob.ar/gcaba_historico/salud/informacion-para-los-ciudadanos/same/historia-same).

## Archivo fotográfico policial: referencias de década, no de año exacto

El Catálogo del Archivo Nacional de la Memoria registra en la colección Carlos Pesce fotografías de patrulleros, motocicletas y vehículos de fuerzas de seguridad en Plaza de Mayo, con rango de datación **1970–1980**. Son referencias visuales de vehículos policiales en CABA durante esa década, pero el rango no permite afirmar que la toma corresponda a 1978 ni identificar variantes sin inspeccionar cada original y su ficha archivística. El catálogo se conserva como fuente de consulta; no implica permiso de descarga, edición o redistribución de las fotografías.

- [ANM — Colección Carlos Pesce: patrulleros y fuerzas de seguridad en Plaza de Mayo](https://catalogo.jus.gob.ar/index.php/plaza-de-mayo?listLimit=20&listPage=2&sf_culture=es&sort=referenceCode&sortDir=asc&subjects=5039).
- [ANM — Registros de la colección con objetos digitales](https://catalogo.jus.gob.ar/index.php/informationobject/browse?collection=2624&onlyMedia=1&places=685&sf_culture=es&sort=alphabetic&sortDir=desc&subjects=682&topLod=0&view=table).

## Transporte de personal de la Policía Federal: pista de investigación

Una reseña fotográfica de una exposición de patrulleros menciona un **Mercedes-Benz O-140 carrozado por D.I.C. en Rosario**, de mediados de los años setenta, utilizado para transporte de personal policial. Es un candidato plausible para investigar el parque auxiliar de la PFA, pero la fuente secundaria no demuestra por sí sola una unidad en CABA en 1978, ni su interno, departamento asignado o configuración exacta. No se agrega al catálogo hasta localizar una fotografía fechada o documento de flota que permita confirmar esos datos.

- [Revista Colectibondi — Exposición de patrulleros de la Policía Federal](https://revistacolectibondi.com.ar/2019/07/05/la-exposicion-de-patrulleros-de-la-policia-federal-en-20-fotos-y-colectivos/).

**Decisión de catálogo:** no se crea una nueva fila de vehículo por los hallazgos CIPEC/ANM; el primero documenta coordinación institucional y los segundos requieren fechar e identificar las unidades. El O-140 D.I.C. queda como pista, no como alta confirmada.


## Ambulancias en el Hospital Churruca: evidencia audiovisual de 1973

Un registro de DiFilm fechado en **1973** muestra la llegada de una ambulancia al Hospital Médico Policial Churruca, en Buenos Aires. Es evidencia directa de actividad de ambulancia en un hospital policial porteño cinco años antes del escenario principal del juego. La descripción pública del archivo no identifica marca, modelo, carrocería, matrícula ni organismo propietario. Hasta inspeccionar fotogramas y hallar una segunda fuente, no se debe asignar esa unidad a Ford, Chevrolet, Rambler u otra marca ni copiar una librea concreta a 1978.

- [DiFilm — Imágenes del Hospital Médico Policial Churruca, 1973](https://www.youtube.com/watch?v=bi0rpwtrknE).
- Código de archivo indicado por DiFilm: B-15950. El material tiene derechos de archivo; el enlace se utiliza como referencia de investigación, no como autorización de redistribución.

## CIPEC: material visual posterior al período (1987)

Un aviso institucional publicado en una edición de 1987 de *Gaceta Psicológica* presenta el CIPEC municipal, su sala de comunicaciones y una fila de ambulancias/vehículos de emergencia. El documento aporta referencias visuales útiles para estudiar la evolución posterior del servicio y su identidad institucional, pero está fechado **nueve años después de 1978**. No utilizar sus furgones, colores, rotulación, equipamiento ni disposición de flota como prueba del aspecto de las ambulancias de 1978.

- [Universidad de Buenos Aires — aviso institucional del CIPEC, publicación de 1987, página 3](https://www.psi.uba.ar/institucional/historia/psicologia/30_aniversario_facultad/descargas/revistas_inauguracion_edificio_1987.pdf#page=3).

**Conclusión de investigación:** queda documentada una ambulancia llegando al Churruca en 1973, pero su identidad técnica sigue sin resolver. El material visual del CIPEC de 1987 queda separado como referencia posterior. No se agrega un modelo al catálogo ni se modifica la selección de vehículos 1978.
