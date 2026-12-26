# Auditoría del archivo y plan de trabajo — 23-12-2026

> **Actualización de criterio (25-12-2026):** este documento conserva el estado y las conclusiones de su fecha de corte. La prueba individual de circulación en CABA/AMBA dejó de ser requisito para incluir un modelo de época. Las menciones a “presencia pendiente”, “sin evidencia local” o “no probado en CABA” se conservan como límites de afirmaciones sobre unidades concretas, no como bloqueos del inventario. Aplicar el criterio vigente del README y de AGENTS.md.


**Rama:** `feat/project-foundation`. **HEAD auditado:** `c3f4349`. **Autor:** Claude. **Revisión cruzada:** pendiente.

## 1. Estado encontrado

- Catálogo: 237 registros, IDs únicos. 141 en `research`, 93 en `backlog`, 2 en `blockout` y 1 excluido.
- Fichas individuales: 22. El resto solo tiene una fila en el catálogo.
- Modelos 3D: ninguno terminado. CAR-001 y BUS-001 son blockouts.
- PR #1: abierta y con conflictos contra `main`. No se tocó.
- Las validaciones del repositorio pasaban, pero ninguna comparaba el catálogo con los índices de la biblioteca.

## 2. Problemas corregidos

| Problema | Corrección |
|---|---|
| 24 registros del catálogo no figuraban en ningún índice | Agregados; se creó el índice Agricultural |
| 9 IDs tenían estado o evidencia distintos en el índice y en el catálogo | Igualados al catálogo |
| 6 enlaces locales rotos | Corregidos |
| Conteos viejos en los índices | Recalculados |
| Nada impedía que volviera a pasar | `scripts/validate_vehicle_library.py` y su prueba, que corre en CI |

### Correcciones del catálogo

| ID | Antes | Ahora | Motivo |
|---|---|---|---|
| UTL-010 | Peugeot 404 Pick-up T4B | Peugeot 404 Pick-up, 1973–1981 | Mezclaba dos modelos |
| UTL-032 | No existía | Peugeot T4B, 1967–1973 | Deriva del 403, con carrocería propia |
| UTL-023 | F-1000, 1969–1979 | F-1000, 1969 | IASFSA dejó el mercado en 1969 según el estudio académico (https://dialnet.unirioja.es/descarga/articulo/5635577.pdf); la fecha 1979 solo se encontró en Wikipedia y la misma fila decía «discontinuado antes de 1978» |
| CAR-034 | Taunus L/GXL/GT | Sedán L/GXL | La GT es la coupé, ya registrada en CAR-102 |
| CAR-102 | 1975–1978 | 1975–1980 | La primera serie siguió hasta 1980 |
| CAR-103 | Polara Coupé 1970–1972 | Desde 1970, cierre pendiente | No hay respaldo para 1972; la RT de 1974 se sumó a la gama, no la renombró (https://parabrisas.perfil.com/noticias/novedades/dodge-polara-rt-coupe-test-prueba-manejo-argentina-retro-1974.phtml) |

CAR-097, CAR-100, CAR-101, CAR-104 y CAR-105 solo cambiaron su nota, para dejar escrita la duda.

## 3. Cotejo de la investigación pendiente

| Afirmación | Resultado |
|---|---|
| Fiat 1100: 23.152 unidades, 1960–1963 | Coincide en Autoweb y Autocosmos, que reproducen una lista difundida por Fiat. Autoweb avisa que puede diferir de ADEFA. Planta en contradicción: Caseros o El Palomar |
| Fiat 770/800: 7.807 unidades, 1965–1970 | Coincide. Autoweb dice que el 770 **luego se llamó 800**: CAR-100 y CAR-101 podrían no ser variantes propias |
| Fiat 1500 Coupé: 5.228 unidades, 1966–1970 | Coincide en tres fuentes |
| Fiat 1500 Coupé: restyling fastback en 1968 | **Sin confirmar** |
| Total de la gama Fiat 1500 | Contradicción: 123.059 (lista de Fiat) o 124.309 (Autocosmos y Autoweb 2023) |
| Fiat 125 Sport desde 1972 | Contradicción entre dos notas de Autoweb: 1972 o 1973 |
| Peugeot 403: unas 22.000 unidades, 1960–1965 | Coincide: 22.120 según Autoweb con cifras de ADEFA |
| T4B: 15.878 unidades | Coincide |
| 404 Pick-up hasta 1979 | Contradicción: Autoweb indica 1981 |
| Taunus Coupé: 30-01-1975 y 101 unidades previas | Coincide |
| Caja automática Taunus desde agosto de 1978 | Coincide: 1-08-1978, en GT y GXL |
| «Polara Coupé evolucionó a RT» | **No se sostiene**: eran versiones de una misma gama |
| Chevrolet 400 SS desde 1968 | Contradicción: Parabrisas indica 1967–1969 y Autocosmos 1968 |
| Dodge GTX V8: 230 HP | Hay valores de 212, 224 y 230 según año y fuente; falta el dato de 1978 |

No se cotejaron motos, camiones, colectivos, emergencias, IKA, Rastrojero ni Citroën.

### Fuentes del cotejo (consulta: 23-12-2026)

Página consultada:

- Autoweb, modelos Fiat, 22-05-2019: https://www.autoweb.com.ar/2019/05/22/100-anos-todos-los-modelos-que-fiat-produjo-en-la-argentina/
- Club Taunus Argentina, cronología: https://www.clubtaunus.com.ar/English/History_Taunus-Arg.htm
- 16 Válvulas, Fiat 1500 Coupé, 11-10-2026: enlace en la ficha CAR-095

Solo extracto del buscador:

- Fiat 1100: https://noticias.autocosmos.com.ar/2019/05/23/asi-fueron-los-100-anos-de-fiat-en-argentina
- Fiat 1500: https://noticias.autocosmos.com.ar/2024/10/31/autos-clasicos-de-argentina-fiat-1500 y https://www.autoweb.com.ar/2023/09/01/fiat-festeja-los-60-anos-del-1500-en-la-argentina/
- Fiat 125 Sport: https://www.autoweb.com.ar/?p=14428 (1972) y https://www.autoweb.com.ar/?p=31182 (1973)
- Peugeot: https://www.autoweb.com.ar/2024/04/26/2008-nacional-todos-los-peugeot-que-se-hicieron-en-la-argentina/
- Chevrolet 400: https://parabrisas.perfil.com/noticias/novedades/chevrolet-400-super-sport-impecable-autos-argentina.phtml , https://noticias.autocosmos.com.ar/2025/08/29/autos-clasicos-de-argentina-chevrolet-400 y https://parabrisas.perfil.com/noticias/clasicos/asi-probabamos-al-chevrolet-400-test-argentina-retro-rally-sport-rs-prueba-de-manejo-lanzamiento.phtml
- Dodge GTX: https://www.losandes.com.ar/mas-deportes/dodge-gtx-un-auto-que-dejo-su-marca (212 y 230 HP) y https://parabrisas.perfil.com/noticias/novedades/dodge-gtx-v8-coleccion-argentina-impecable-autos.phtml (224 CV)
- Dodge Polara RT y Auto Union F-1000: enlaces en la sección 2, también vistos solo como extracto

## 4. Límites de las fuentes

- **ADEFA 1978:** el PDF abre, pero es un escaneo sin texto. Hay que leerlo página por página.
- **ADEFA 1982:** devolvió error en dos intentos. Las cifras de `docs/hallazgos-fuentes-historicas-dic-2026.md` que lo citan **no fueron revisadas**.
- **Autocosmos:** las páginas no abrieron; se usó solo el extracto del buscador, y así consta en cada ficha.
- No se consultó ninguna fuente primaria de fábrica. Por eso ninguna afirmación pasó a VERIFICADO.
- No se encontró evidencia nueva de circulación en CABA.

## 5. Decisiones para el propietario

Posibles duplicados. No se borró ni fusionó nada.

1. MOT-002 y MOT-009: ambos cubren la Siambretta 125/150/175.
2. UTL-007 y UTL-015: UTL-007 incluye la Estanciera Utilitario, que es UTL-015.
3. UTL-009 y UTL-029: ambos cubren el Citroën AK/AK 400.
4. CAR-098/099 y CAR-100/101: 800 y 770 podrían ser el mismo modelo con otro nombre.
5. `docs/registro-activos-3d.md` usa IDs iguales a los del catálogo para otros vehículos: allí CAR-010 es la Chevy y en el catálogo es la Dodge GTX. Conviene renumerar esa tabla.

## 6. Plan priorizado

| Orden | Tarea | Terminado cuando |
|---|---|---|
| 1 | Leer ADEFA 1978 y 1982 página por página | Cada cifra tiene número de página |
| 2 | Resolver los cinco puntos de la sección 5 | El propietario decide y se registra |
| 3 | Fichas P1 en `backlog`: Chevy sedán, Fiat 128, Renault 12, Peugeot 404 y 504, Dodge 1500 | Cronología, versiones, cotas y fuentes, o el campo marcado PENDIENTE |
| 4 | Fotos porteñas fechadas 1977–1979, empezando por taxis y colectivos | Cada foto tiene fecha, lugar, archivo y derechos |
| 5 | Carrocerías LO 1114: El Cóndor, El Detalle, La Favorita | Una unidad identificada por línea, interno y año |
| 6 | Coupés: 1600 Sport, 125 Sport, Dodge RT y Polara, Chevrolet 400 SS/RS | Contradicciones de la sección 3 resueltas |
| 7 | Utilitarios y camiones: Rastrojero, F-100, L 608 D | Generaciones y carrocerías separadas |
| 8 | Importados presentes en Buenos Aires hasta 1980 | Lista con evidencia local por modelo |
| 9 | Motos y ciclomotores | Variantes separadas por año |

La producción 3D de un modelo empieza cuando su ficha tiene cotas confirmadas y vistas suficientes. Hoy ninguna ficha nueva llega a eso.
