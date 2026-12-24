# Atlas histórico de estadios y entornos — GTBA (1970–1979)

**Motor:** Unreal Engine 5  
**Estado:** investigación documental inicial; no constituye geometría aprobada.  
**Criterio temporal:** seleccionar un año o estado de escena concreto. No mezclar configuraciones de 1970, 1975, 1977 y 1978.

## 1. Estadio Monumental — River Plate (Belgrano / Bajo Belgrano, junto al límite de Núñez)

### Secuencia histórica comprobada

- **1970:** existe una fotografía catalogada en Wikimedia Commons como *Estadio monumental antes 78*, fechada en 1970. La vista muestra el estado previo a la ampliación final de la tribuna Sívori. La ficha Commons declara dominio público en Argentina por vencimiento del plazo fotográfico; el autor es desconocido y la procedencia original debe verificarse antes de reutilizar el archivo.
- **1975:** *Viejo Monumental* figura en Commons con fecha 1975 y fuente atribuida al Museo River. La ficha declara PD-AR; mantener la atribución y comprobar la procedencia institucional.
- **1977–mayo de 1978:** el estadio fue remodelado para la Copa Mundial. Una nota de investigación publicada por Deportea recoge que las obras comenzaron en febrero de 1977 y finalizaron en mayo de 1978, incluyendo la finalización de la tribuna Sívori alta/tercera bandeja, instalaciones de prensa, iluminación y otras reformas.
- **1 de junio de 1978:** hay una fotografía catalogada de la ceremonia inaugural del Mundial en el Monumental.
- **25 de junio de 1978:** otra fotografía catalogada documenta el estadio durante la final de la Copa Mundial.

### Remodelación para el Mundial: cronología y componentes (1977–1978)

El Club Atlético River Plate publica una cronología institucional que sitúa en **1978** la construcción de la Sívori Alta y el cierre del anillo de tribunas. La reseña histórica de GCBA también afirma que la tribuna Sívori terminó de construirse en 1978. Una reconstrucción periodística de Deportea, basada en el testimonio de un responsable de la obra, sitúa la remodelación entre febrero de 1977 y mayo de 1978. Enumera la finalización de la tercera bandeja Sívori, instalaciones para prensa, autotrol, vestuarios, iluminación interior y exterior, circulación en planta baja, cambio de calderas, renovación de capas del campo y riego automático; informa una capacidad de 74.650 espectadores. Sin embargo, la cronología institucional actual de River presenta para 1978 una cifra de 61.321; las fuentes no explican si miden aforo habilitado, capacidad nominal u otra etapa de obra. La capacidad histórica queda **DISPUTADA** y no se utilizará para calcular densidad de público, aforo de eventos ni distribución de NPC.

Referencias: [River Plate — historia oficial del Monumental](https://www.riverplate.com/estadio-monumental/); [GCBA — Historias de mi Comuna: Estadio Monumental](https://buenosaires.gob.ar/gcaba_historico/noticias/historias-de-mi-comuna-estadio-monumental); [Deportea — Hallazgo Mundial, marzo de 2019](https://elequipo-deportea.com/wp-content/uploads/papers/EAM78.pdf#page=60).

**Nivel de uso:** la cronología y el estado general son utilizables como base documental. Las dimensiones de la tribuna, alturas, estructura exacta, materiales, accesos exteriores y geometría de calles siguen pendientes de planos/fotos medibles. La capacidad publicada está en conflicto (61.321 vs. 74.650) y no se adopta como parámetro del juego.

### Decisión de modelado

No construir una única versión del Monumental para toda la década:
- Para una escena de 1970–1976, utilizar la configuración previa al completamiento de 1978 y verificar con imágenes de ese año.
- Para 1977, representar obra en curso solo si el diseño incluye ese momento histórico.
- Para 1978–1979, representar la configuración posterior a la remodelación mundialista, incluyendo la tribuna Sívori alta terminada.

El dato de que el estadio fue sede de la final de 1978 no basta para validar medidas, accesos, cartelería, estacionamientos, luminarias o calles perimetrales. Esos componentes requieren evidencia específica.

## 2. La Bombonera — Boca Juniors (La Boca)

### Evidencia visual encontrada

- **6 de septiembre de 1977:** fotografía catalogada en Wikimedia Commons de Boca–Cruzeiro, con la descripción de una jugada dentro de La Bombonera. Fuente declarada: *El Gráfico Extra*. La ficha Commons la marca como dominio público en Argentina por vencimiento del plazo fotográfico; autor desconocido.
- **28 de noviembre de 1978:** fotografía catalogada de la hinchada en La Bombonera, fuente declarada *El Gráfico*. La ficha Commons declara PD-AR; autor desconocido.
- **Vuelta de Rocha, circa 1970:** Buenos Aires Historia / Asociación Civil Rumbo Sur publica una fotografía acreditada a Foto Weiner. La página no informa una licencia de reutilización. Es evidencia visual de consulta, no un asset autorizado.

### Estado arquitectónico y cambios de 1970–1979

La fuente oficial del GCBA describe la Bombonera como una planta en D: tres lados con bandejas curvas y un cuarto lado vertical. Un estudio tipológico universitario alojado por la UPV afirma que entre 1970 y 1973 se agregaron palcos y plateas sobre Del Valle Iberlucea; sin embargo, otras síntesis históricas consultadas atribuyen las reformas visibles de palcos sobre esa calle a 1996 y afirman que no hubo reformas importantes entre 1953 y 1997. La afirmación 1970–1973 queda **DISPUTADA** y no se debe modelar como hecho hasta cotejarla con fotografías fechadas, planos o documentación del club.

Referencias: [GCBA — Historias de mi Comuna: La Bombonera](https://buenosaires.gob.ar/gcaba_historico/noticias/historias-de-mi-comuna-la-bombonera); [UPV — Estudio tipológico y estructural del estadio, cronología](https://riunet.upv.es/server/api/core/bitstreams/91ae53e1-186f-4f3b-bbbc-cf629a8f7a62/content#page=17); [TyC Sports — historia de La Bombonera](https://www.tycsports.com/al-angulo/boca-de-fiesta-82-anos-de-latidos-un-mito-llamado-la-bombonera-id437706.html).

### Decisión de modelado

La forma general en D y las tres bandejas curvas con el cuarto lado vertical están descritas por la reseña histórica del GCBA. La reseña también confirma que el nombre oficial Alberto J. Armando es posterior al período: fue adoptado en 2000. En 1970–1979 no rotular el estadio con ese nombre oficial posterior; usar «Estadio de Boca Juniors» o «La Bombonera» en la documentación y señalética diegética que corresponda.

Las fotografías de 1977 y 1978 son principalmente vistas interiores/de partido: sirven para tribunas, ambiente y estado del estadio, pero no resuelven fachadas, manzanas, accesos ni relación con Caminito. Esos elementos siguen pendientes de fotos exteriores y planos fechados.

## 3. La Boca — Vuelta de Rocha, Caminito y entorno urbano

### Nuevas referencias fechadas

- **Brandsen, 1971:** fotografía catalogada en Commons del paso a nivel de calle Brandsen con La Bombonera al fondo. La ficha declara PD-AR, pero la carga se atribuye a una cuenta de Instagram y el autor/procedencia original no están claros; tratarla como evidencia C y corroborar antes de derivar geometría.
- **DiFilm C-01889, 1973:** filmación protegida cuya descripción enumera barcos amarrados en Vuelta de Rocha, el transbordador viejo, colectivos de línea 64 en un playón, tránsito en Av. Pedro de Mendoza, Caminito y una calle adoquinada. Es una fuente de consulta, no reutilizable sin permiso.
- **DiFilm D-00620, 1973:** filmación protegida con Caminito, esculturas y arte al aire libre, conventillo con fachada de chapa, tránsito de Av. Almirante Brown, cantinas, Vuelta de Rocha y tramos de rieles ferroviarios. Consulta únicamente hasta permiso.
- **Caminito del 70:** Sur Capitalino publica una fotografía atribuida al fotoperiodista Eduardo Grossman y la identifica como una imagen de Caminito durante los setenta. No se encontró licencia explícita en la referencia consultada; no reutilizar sin autorización.

Estas descripciones aportan observaciones concretas para una futura reconstrucción: pavimento adoquinado en una calle observada, presencia de embarcaciones y playón de colectivos en Vuelta de Rocha, tránsito sobre Pedro de Mendoza y Almirante Brown, y aspecto de Caminito diferente del paseo turístico actual. No permiten generalizar esos rasgos a todas las calles ni a todos los años de la década.

- Existe una fotografía de Caminito fechada en 1960 y atribuida a Juan Di Sandro. Es anterior a 1970 y solo funciona como antecedente; no debe presentarse como prueba de la década.
- Existe una fotografía de Vuelta de Rocha catalogada circa 1970, de Foto Weiner. No se encontró licencia abierta explícita en la página consultada; no copiar ni redistribuir sin permiso.
- La geometría del borde portuario, calles, galpones, frentes y trazas ferroviarias permanece pendiente de evidencia reutilizable.

## 4. Cronología estructurada para el pipeline

La matriz editable [Data/Reference/stadium-state-timeline.csv](../../Data/Reference/stadium-state-timeline.csv) consolida los estados fechados del Monumental y La Bombonera, enlazando cada decisión de modelado con un `source_id` del registro histórico. Debe tratarse como una lista de estados de evidencia, no como una secuencia de geometría aprobada. Las filas marcadas DISPUTADO o con derechos no resueltos no habilitan la creación de assets.

## 5. Fuentes y condiciones de uso

| ID | Fuente | Fecha | Uso documental | Condición |
|---|---|---:|---|---|
| RIV-PH-1970 | [Wikimedia: Estadio monumental antes 78](https://commons.wikimedia.org/wiki/File:Estadio_monumental_antes_78.jpg) | 1970 | Estado previo al Mundial | Commons declara PD-AR; autor/procedencia por verificar |
| RIV-PH-1975 | [Wikimedia: Viejo Monumental](https://commons.wikimedia.org/wiki/File:Viejo_Monumental.jpg) | 1975 | Estado previo a remodelación | Commons declara PD-AR; fuente atribuida a Museo River |
| RIV-PH-1978-FINAL | [Wikimedia: Estadio Monumental 2, 1978](https://commons.wikimedia.org/wiki/File:Estadio_Monumental_2,_1978.jpg) | 1978 | Estado mundialista | Commons declara PD-AR; autor desconocido |
| RIV-PH-1978-OPENING | [Wikimedia: Estadio Monumental Mundial 78](https://commons.wikimedia.org/wiki/File:Estadio_Monumental_Mundial_78.jpg) | 1978 | Ceremonia inaugural | Commons declara PD-AR; autor desconocido |
| BOC-PH-1977 | [Wikimedia: Boca v Cruzeiro Bombonera](https://commons.wikimedia.org/wiki/File:Boca_v_cruzeiro_bombonera.jpg) | 1977 | Interior del estadio | Commons declara PD-AR; fuente El Gráfico Extra |
| BOC-PH-1978 | [Wikimedia: Hinchada de Boca celebrando Libertadores](https://commons.wikimedia.org/wiki/File:Hinchada_de_boca_celebrando_libertadores.jpg) | 1978 | Interior/ambiente del estadio | Commons declara PD-AR; fuente El Gráfico |
| BOC-PH-BRANDSEN-1971 | [Wikimedia: paso a nivel Brandsen](https://commons.wikimedia.org/wiki/File:Paso_nivel_calle_brandsen_bombonera_1971.jpg) | 1971 | Paso a nivel y Bombonera al fondo | Commons declara PD-AR; cadena de procedencia débil |
| BOC-VIDEO-DIFILM-1973 | [DiFilm C-01889](https://www.youtube.com/watch?v=_iTQ6GPy5h8) | 1973 | Vuelta de Rocha, Pedro de Mendoza, Caminito y colectivos | Protegido; consulta solamente |
| BOC-VIDEO-DIFILM-1973B | [DiFilm D-00620](https://www.youtube.com/watch?v=yy5cYS4wYO4) | 1973 | Caminito, Almirante Brown, cantinas y rieles | Protegido; consulta solamente |
| BOC-PH-CAMINITO-1970S | [Sur Capitalino: Caminito del 70](https://www.surcapitalino.com.ar/images/ediciones/86/file0000.pdf#page=17) | 1970s | Paisaje de Caminito | Foto atribuida a Eduardo Grossman; derechos no indicados |
| BOC-PH-VUELTA-1970 | [Buenos Aires Historia: Vuelta de Rocha](https://buenosaireshistoria.org/fotografias/vuelta-de-rocha/) | c.1970 | Paisaje ribereño | Derechos no indicados; solo consulta |

Las etiquetas de dominio público de Wikimedia Commons son metadatos de cada ficha, no una garantía universal para todos los países ni una validación independiente de la cadena de titularidad. Antes de distribuir un asset comercial, conservar la ficha, procedencia y fundamento jurídico de reutilización.

## 6. Precisión geográfica del Monumental

Aunque el uso popular dice «Monumental de Núñez», el sitio oficial de Turismo de Buenos Aires aclara que el estadio está ubicado entre Belgrano y Núñez y que técnicamente corresponde a Belgrano. El inventario lo denomina **Belgrano / Bajo Belgrano, límite con Núñez** para evitar asignación barrial incorrecta. «Monumental de Núñez» puede conservarse como nombre coloquial, no como dato administrativo.

## 7. Pendientes de levantamiento

- Resolver la discrepancia sobre supuestos palcos/plateas de Del Valle Iberlucea en 1970–1973 frente a la cronología que ubica reformas importantes en 1996. Mantener el detalle arquitectónico de esa fachada como PENDIENTE/DISPUTADO.

1. Fotos exteriores del Monumental y accesos por Figueroa Alcorta, Udaondo y Libertador, diferenciadas por año.
2. Planos o fotografías de la Bombonera desde Brandsen, Iberlucea, Del Valle Iberlucea y calles inmediatas.
3. Fotos de Caminito y Vuelta de Rocha entre 1970 y 1979 con licencia reutilizable o permiso expreso.
4. Configuración histórica de veredas, pavimentos, iluminación, señalización y arbolado.
5. Cartografía abierta y georreferenciable para ubicar ambos estadios y conectarlos con el corredor vial.
6. Confirmar los cambios de nombre oficial del estadio de Boca y evitar rotulación anacrónica.

**No aprobado todavía:** geometría métrica de ninguno de los dos estadios, malla vial histórica de los entornos, fachadas, accesos, circulación, mobiliario o señalización.
