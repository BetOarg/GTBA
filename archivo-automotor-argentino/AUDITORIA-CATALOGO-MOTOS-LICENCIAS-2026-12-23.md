# Auditoría de catálogo, motos y licencias — 23-12-2026 (segunda)

> **Actualización de criterio (25-12-2026):** este documento conserva el estado y las conclusiones de su fecha de corte. La prueba individual de circulación en CABA/AMBA dejó de ser requisito para incluir un modelo de época. Las menciones a “presencia pendiente”, “sin evidencia local” o “no probado en CABA” se conservan como límites de afirmaciones sobre unidades concretas, no como bloqueos del inventario. Aplicar el criterio vigente del README y de AGENTS.md.


**HEAD auditado:** `ca0bc45`, con 22 commits posteriores a la [primera auditoría](AUDITORIA-2026-12-23.md). **Autor:** Claude. **Revisión cruzada:** pendiente.

## 1. Catálogo

311 registros con ID único: 106 autos, 88 motos, 38 colectivos, 36 utilitarios, 28 camiones, 7 taxis, 6 de emergencia y 2 tractores. Catálogo, índices y enlaces coinciden.

### Corregido

| ID | Cambio | Motivo |
|---|---|---|
| CAR-007 | TSX 1974–1979 → 1976–1979 | Dos fuentes ubican el reemplazo de TS y GS en 1976 |
| CAR-072 | Fissore 1963–1966 → 1962–1965 | La propia ficha ya decía que el rango viejo no tenía respaldo |
| 13 motos y BUS-034 | «Candidato contemporáneo» → «1979–1980» | Sus notas dicen que llegaron en 1979. Con la etiqueta anterior podían aparecer en una escena de 1978 |
| MOT-032 | Siambretta 48: de motoneta a ciclomotor | La fila ya la describía como ciclomotor |

Las 13 motos son MOT-019, 020, 033 a 037, 043, 048 a 051 y 081.

### Posibles duplicados (no se fusionó nada)

| Registros | Superposición |
|---|---|
| MOT-002 y MOT-009 | Siambretta 125/150/175 |
| MOT-004 con MOT-055 y MOT-056 | Zanella con base Ceccato de 100 cm³ |
| UTL-030 y UTL-036 | Motocarga Zanella genérica y Z-Carga 175 |
| UTL-007 y UTL-015 | Estanciera Utilitario |
| UTL-009 y UTL-029 | Citroën AK / AK 400 |
| CAR-098/099 y CAR-100/101 | Fiat 800 y 770 |

### Registros que mezclan modelos

CAR-033 (Valiant II, III y IV), TRK-004 (L 1514, L 1517 y L 1521), TRK-010, TRK-024, MOT-010 (Vespa 150 y GS), MOT-078 (CZ 125 y 175) y TAX-007 (Fiat 1500 o 125). Hay que separarlos antes de modelar.

### Ausentes

No agregué filas: son propuestas.

| Prioridad | Modelo | Base |
|---|---|---|
| Alta | Renault 12 Alpine | Prueba de Parabrisas-Corsa de mayo de 1978: https://parabrisas.perfil.com/noticias/clasicos/renault-12-alpine-r12-test-prueba-manejo-figueras-argentina-retro-1978.phtml |
| Alta | Fiat 1500 Familiar | 24.661 unidades: https://noticias.autocosmos.com.ar/2024/10/31/autos-clasicos-de-argentina-fiat-1500 |
| Alta | Fiat 125 Familiar | https://www.autoweb.com.ar/?p=31182 |
| Media | Ford Taunus GT SP (solo 1979–1980) | Ficha CAR-102 |
| Media | Peugeot 504 Familiar (1980–1983) y 404 Familiar (1963, 357 unidades) | https://www.autoweb.com.ar/2024/04/26/2008-nacional-todos-los-peugeot-que-se-hicieron-en-la-argentina/ |
| A verificar | Falcon Ranchero, De Lujo, Futura y Ghia; Chevy Malibú; Dodge 1500 GT-100; Fiat 128 Familiar; Rastrojero Conosur y doble cabina; Renault 4F; Siambretta Motofurgón | Nombrados en documentos del repositorio, sin fila propia |

**Vacío principal:** no hay ningún auto importado, aunque el alcance los incluye. Las motos importadas sí están cubiertas.

### Otras inconsistencias

- La columna `1978_presence` tiene más de 30 valores distintos escritos a mano. Conviene una lista cerrada.
- `docs/registro-activos-3d.md` repite IDs del catálogo para otros autos.
- La ficha de la Chevy indica llantas «10 × 6 pulgadas» y neumáticos de rodado 14: una de las dos medidas está mal.
- UTL-028 y UTL-033 tienen la ficha fuera de `Specialized/`, donde está su índice.

## 2. Motos

Se revisaron los 88 registros por consistencia interna. Solo se buscaron fuentes externas para Ducati, Siambretta y Gilera.

| Registro | Resultado |
|---|---|
| MOT-049 «Ducati Drama SS» | Casi seguro es una mala lectura de **Darmah SS**, fabricada entre 1979 y 1981 (https://www.motorcyclespecs.co.za/model/ducati/ducati_900ss_darmah_80.htm). Queda como HIPÓTESIS hasta ver el aviso |
| MOT-009 Siambretta | Usa nombres italianos (LI, TV). Los locales documentados son 125 Standard, 125 De Luxe y 175 AV (https://lambrettista.net/tag/siambretta) |
| Siambretta, fin de producción | Contradicción: 1967 (https://autoentusiastas.com.br/2022/01/de-maquinas-de-pao-a-taxis-a-historia-do-di-tella-parte-ii-final/) o 1970 (https://www.ilambretta.co.uk/lambrettascooters/americas.html) |
| MOT-001 Puma | La tercera serie quedó en prototipo: se sacó del grupo a modelar |
| MOT-012 «Alpino Guizzo» | Parecen dos marcas distintas unidas en un nombre. PENDIENTE |
| MOT-023 a MOT-030 Gilera | Los años dependen de un solo blog. No encontré otra fuente que los confirme |
| MOT-053 Yamaha YD2/YD1 | Sigue sin resolver |

Las fuentes que cita el inventario de motos (Archivo de autos, Informoto y otras) **no se abrieron** en esta revisión, así que sus datos siguen con el nivel de evidencia que tenían.

**Para una escena de 1978** quedan como candidatas más firmes Zanella Andina 15-5, Gilera Macho 200 L, Jawa 350, los Peugeot Lionnette y Puch Maxi. Ninguna tiene presencia probada en CABA.

## 3. Fuentes y licencias

**Resultado:** no hay fotos, planos, sonidos, manuales ni modelos de terceros versionados en la rama.

| Hallazgo | Acción |
|---|---|
| 16 fichas no decían nada sobre derechos | Agregado |
| El manifiesto de la Chevy tenía una fila vacía | Corregido |
| Nada impedía repetir esos errores | La validación ahora exige derechos en cada ficha y en cada fila de los manifiestos |
| TSX y GTX no tenían manifiesto de referencias | Creados |
| CAR-001 y CAR-013 no tienen enlaces en su ficha | PENDIENTE: remiten a otro documento |

Las descargas del proyecto (INDEC 1970 y dos fotos aéreas CC BY 2.5 AR de Commons) van a carpetas que Git ignora. Está bien así.

### Riesgos

1. **Fotos de prensa de los años 70.** La ley 11.723 fija 20 años desde la publicación para las fotografías (https://www.argentina.gob.ar/node/159536), pero hay discusión sobre su choque con tratados que dan plazos más largos (https://ojs.austral.edu.ar/ripi/article/view/2001/2334). El plazo corto tampoco cubre los textos ni el diseño de los avisos, y no rige en otros países. Para un juego que se distribuya afuera, no alcanza.
2. **Reproducciones en blogs.** Que Archivo de autos o Test del Ayer publiquen un folleto no habilita a reutilizarlo.
3. **Marcas y diseños.** `docs/recursos-y-licencias.md` pide marcas y diseños ficticios; el plan de producción reproduce autos reales con su nombre. Las dos cosas no conviven: hay que elegir.
4. **El repositorio no tiene archivo LICENSE.** No está definido qué puede hacer un tercero con el código, los datos ni los modelos propios.

No soy abogado: los puntos 1, 3 y 4 necesitan una consulta antes de publicar o vender el juego.

## 4. Decisiones para el propietario

1. ¿Se fusionan los duplicados de la sección 1?
2. ¿Se agregan los ausentes de prioridad alta?
3. ¿Autos con marca real o ficticia en el juego?
4. ¿Qué licencia lleva el repositorio?
5. ¿Frente en −Y de Blender? Ver la [auditoría del pipeline](../docs/unreal/auditoria-pipeline-2026-12-23.md).
