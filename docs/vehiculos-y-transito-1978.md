# Vehículos y tránsito — Buenos Aires, 1978

**Estado:** especificación de diseño e investigación inicial. No implica que los modelos 3D, físicas, sonidos o IA estén implementados.

## Objetivo

Construir una circulación urbana reconocible de Buenos Aires alrededor de 1978. La fidelidad buscada es visual, sonora y funcional; el mapa puede ser aproximado. El tráfico no debe parecer una exhibición de autos clásicos: debe reproducir una mezcla verosímil de vehículos particulares, taxis, colectivos, utilitarios, camiones y motocicletas.

## Regla histórica fundamental

Distinguir tres fechas:
1. **Año de fabricación/lanzamiento:** cuándo se produjo o presentó el vehículo.
2. **Presencia en circulación en 1978:** un modelo discontinuado podía seguir trabajando como taxi, colectivo o auto particular.
3. **Variante exacta:** carrocería, parrilla, ópticas, paragolpes, interiores, llantas, emblemas y accesorios deben corresponder al año/versión elegidos.

No asignar porcentajes de aparición como si fueran estadísticas históricas sin consultar fuentes primarias. Las frecuencias iniciales del juego serán parámetros artísticos y se ajustarán con fotografías, anuarios y registros.

## Catálogo inicial de vehículos

### Particulares y deportivos

| Familia/modelo | Papel en el mundo | Tratamiento histórico |
|---|---|---|
| Ford Falcon sedán | Particular, taxi y flota | Variantes de época; no usar una única versión para todos |
| Ford Falcon Rural | Familiar y utilitario liviano | Presencia secundaria |
| Ford Falcon Sprint | Deportivo de calle | Menor frecuencia que Falcon común |
| Chevrolet Chevy sedán / Coupé | Particular y deportivo | La Coupé debe ser una variante separada |
| IKA-Renault Torino sedán / Coupé | Particular y deportivo | Variantes TS/TSX/ZX según evidencia del año |
| Dodge Polara / Coronado | Sedán mediano/grande | Diferenciar acabados |
| Dodge GTX / RT | Coupé deportiva | Baja frecuencia en tráfico general |
| Dodge 1500 | Sedán familiar | Modelo argentino de gran presencia potencial |
| Ford Taunus L/GXL/GT | Sedán y coupé | La coupé SP corresponde a 1979; no colocarla como modelo 1978 |
| Ford Fairlane | Sedán grande | Presencia minoritaria |
| Peugeot 504 / 404 | Particular, taxi y flota | Separar generaciones y variantes |
| Fiat 128 / 125 / 600 | Particulares | Variantes locales |
| Renault 12 | Particular y taxi potencial | Incluir versiones de época |
| Citroën 3CV | Particular y utilitario | Incluir furgón cuando corresponda |
| Opel K-180 | Particular | Modelo local desde 1974 |
| Fiat 133 | Particular pequeño | Lanzado en 1977 |
| Rastrojero y pick-ups nacionales | Trabajo y reparto | Tránsito utilitario |
| Ford F-100 y Chevrolet C-10 | Pick-ups de trabajo | Carga, reparto y servicios |

La lista es una selección de producción y circulación plausible, no un ranking cuantitativo del parque automotor. La presencia y variante final se documentarán por evidencia.

### Taxis

- SIAM Di Tella 1500: incluir como unidad veterana todavía en servicio, no como vehículo nuevo de 1978.
- Peugeot 404 y 504.
- Ford Falcon.
- Otros modelos solo cuando haya evidencia de uso como taxi en el período.

Representar la identidad visual porteña de taxi negro con techo amarillo, reloj/taxímetro, cartel y detalles propios de la época. La proporción de taxis veteranos debe ser menor que la de modelos más recientes.

### Colectivos y transporte urbano

**Prioridad alta**
- Mercedes-Benz LO 1114 con varias carrocerías argentinas.
- Mercedes-Benz LO 1112 como unidad más antigua todavía en servicio cuando la evidencia fotográfica lo justifique.

**Unidades veteranas / frecuencia baja y validación por línea**
- Mercedes-Benz LO 911.
- Ford B-600 y otros chasis Ford carrozados.
- Chevrolet y Bedford carrozados, según evidencia de supervivencia en servicio durante 1978.

No tratar LO 1112, Ford o Chevrolet antiguos como si fueran todos colectivos recién incorporados en 1978. Las carrocerías son parte esencial de la identidad del vehículo: documentar fabricante, diseño frontal, ventanillas, luneta, puerta, cartelera, paragolpes, pasarruedas e interior.

Cada colectivo tendrá:
- Línea y ramal plausibles para el corredor.
- Número de interno.
- Esquema de pintura y tipografía de la empresa.
- Cartel de destino legible.
- Paradas, detención, apertura de puertas y tiempo de ascenso/descenso.
- Sonido de motor, transmisión, frenos y campanilla cuando corresponda.

No inventar una librea real ni atribuir un coche a una línea sin fuente. Para prototipos se usarán empresas ficticias inspiradas en convenciones visuales de época, claramente marcadas como recreación.

### Otros vehículos de calle

- Camiones de reparto y carga de marcas/modelos compatibles con el período.
- Furgones y utilitarios.
- Vehículos de servicios públicos, mantenimiento y emergencia.
- Motocicletas y ciclomotores.
- Bicicletas, carros y peatones.

## Sistema de tráfico autónomo

El tráfico debe componerse mediante perfiles de zona y horario, no por una selección aleatoria uniforme.

| Zona | Composición orientativa |
|---|---|
| San Telmo y centro | Taxis, colectivos, autos particulares, utilitarios, peatones |
| Retiro y Libertador | Más colectivos, taxis, autos medianos y tráfico de paso |
| Recoleta | Particulares, taxis, colectivos y vehículos de servicio |
| Palermo y lagos | Particulares, familias, taxis, colectivos en avenidas |
| Costanera Norte | Tránsito de paseo, particulares, utilitarios y buses |
| Belgrano y Núñez | Particulares, colectivos, taxis y reparto |

Los perfiles por zona son reglas de diseño, no estadísticas históricas. La densidad debe variar por hora, día, clima y evento.

### Comportamientos mínimos

1. Seguir carriles y respetar sentido de circulación.
2. Detenerse ante semáforos y cruces.
3. Ceder paso, mantener distancias y evitar colisiones.
4. Cambiar de carril con anticipación y señalización.
5. Colectivos: aproximación a parada, detención, puertas y reincorporación.
6. Taxis: circulación, detención breve y recogida/descenso de pasajeros.
7. Peatones: cruces y espera en esquinas.
8. Tráfico reactivo: colas, embotellamientos y recuperación después de una obstrucción.
9. Vehículos estacionados y en doble fila con límites para no bloquear el mundo.
10. Variación de conducción por tipo de vehículo: masa, radio de giro, aceleración y frenado.

## Arquitectura técnica propuesta

- Datos de rutas y carriles: red vial simplificada del escenario; no depender de un mapa exacto.
- Simulación: lógica de tráfico propia en Unreal, con control de densidad y niveles de detalle.
- Vehículos: Chaos Vehicles para el auto del jugador y vehículos seleccionados que requieran física; tráfico distante con movimiento simplificado.
- IA: máquinas de estado para seguir ruta, detenerse, girar, parar en estación y recuperarse de bloqueos.
- Optimización: instanciación/LOD, pooling de actores, actualización escalonada y reducción de simulación fuera de cámara.
- Sonido: bancos de audio originales o con licencia compatible; no extraer audio protegido de películas o grabaciones comerciales.

## Producción de modelos 3D

Cada activo tendrá una ficha con:
- Nombre interno y modelo/variante.
- Año de referencia.
- Fuentes fotográficas y bibliográficas.
- Vistas frontal, trasera, lateral, tres cuartos e interior.
- Dimensiones verificadas cuando estén disponibles.
- Detalles visuales confirmados y detalles interpretados.
- Licencia del modelo/texturas/sonido y permiso de uso comercial.
- Nivel de detalle: jugador, tráfico cercano o tráfico lejano.
- Estado: investigación, blockout, modelado, texturas, rig/física, sonido, validación.

No incorporar modelos descargados de sitios de mods, Sketchfab u otros repositorios sin comprobar licencia y permiso de uso comercial. Priorizar modelos propios en Blender y recursos CC0/compatibles, conservando atribución y condiciones.

## Alcance del primer prototipo

**Vertical slice recomendado:**
- Sector compacto de Palermo/Libertador.
- Un vehículo del jugador: Ford Falcon.
- Tráfico IA inicial: Falcon, Peugeot 504, Fiat 128 y un colectivo LO 1114 con una carrocería documentada.
- Taxi con identidad visual de época.
- Semáforos, una parada, peatones y flujo de día.
- Repetir la misma escena de noche con iluminación y faros.
- Medir rendimiento en el hardware objetivo antes de ampliar densidad.

No modelar toda la flota ni construir toda la ciudad antes de comprobar conducción, IA, rendimiento y pipeline de importación.

## Investigación y referencias

- ADEFA, Anuario de la Industria Automotriz 1978: https://adefa.org.ar/upload/anuarios/anuarios_old/1978.pdf
- Historia de la industria automotriz argentina 1976–2001, investigación académica UBA: https://ojs.economicas.uba.ar/CEEED/article/download/1977/2793/6802?inline=1
- Mercedes-Benz Argentina, cronología industrial: https://www.daimlerchrysler.com.ar/argentina.html
- Colectivos de Buenos Aires, chasis y cronología: https://es.wikipedia.org/wiki/Colectivos_de_Buenos_Aires
- Bus América, archivo de carrocerías y unidades históricas: https://bus-america.com/
- Autocosmos, línea Dodge argentina: https://noticias.autocosmos.com.ar/2024/11/07/autos-clasicos-de-argentina-linea-dodge
- Autocosmos, Peugeot 504 argentino: https://especiales.autocosmos.com.ar/autos-clasicos-argentina/noticias/2025/01/02/autos-clasicos-de-argentina-peugeot-504
- Autoweb, Ford Taunus argentino: https://www.autoweb.com.ar/2024/10/09/el-ford-taunus-argentino-cumple-50-anos/
- Carburando, SIAM Di Tella y uso como taxi: https://www.carburando.com/notas/siam-di-tella-el-taxi-mas-famoso
- Colectivos Ford en Argentina: https://colectivosford.blogspot.com/2015/03/colectivos-ford-en-la-argentina-entre.html

Las fuentes secundarias sirven para orientar la investigación; validar datos sensibles de año/variante con anuarios, folletos, catálogos, fotografías fechadas y archivos de líneas. El Anuario ADEFA 1978 es una fuente primaria prioritaria para extraer producción, ventas, edad del parque y transporte.

## Criterios de aceptación

- Ningún modelo posterior a 1978 aparece como vehículo estándar del mundo de 1978, salvo que se documente explícitamente una licencia temporal de diseño.
- Los modelos antiguos que sobreviven en servicio se etiquetan como veteranos, no como unidades nuevas.
- Variantes y carrocerías se validan con referencias de época.
- No se publican porcentajes de flota sin evidencia estadística.
- Todos los recursos externos tienen licencia y procedencia verificadas.
- El tráfico mantiene continuidad, evita colisiones sistemáticas y respeta reglas básicas.
- La escena funciona con presupuesto cero y sin servicios externos pagos.
