# Fuentes visuales históricas y descargas — GTBA

**Fecha de verificación:** 22-12-2026  
**Objetivo:** referencias visuales de Buenos Aires entre 1970 y 1978 para documentar el blockout y los vehículos. No son un mosaico continuo ni una ortofoto georreferenciada.

## Descargas aprobadas para el paquete local de investigación

Se identificaron dos fotografías aéreas del GCBA de 1978 alojadas en Wikimedia Commons con licencia individual **CC BY 2.5 Argentina**. Se pueden descargar para investigación y adaptar respetando atribución, enlace a licencia e indicación de cambios.

| ID | Imagen | Área | Dimensiones publicadas | Licencia |
|---|---|---|---:|---|
| BA1978-RET-001 | [Pasaje Seaver y Plaza Tedín](https://commons.wikimedia.org/wiki/File:Pasaje_Seaver_y_Plaza_Ted%C3%ADn_vistos_desde_el_aire_(1978).png) | Retiro, Plaza Tedín y Avenida del Libertador | 2164 × 2025 | CC BY 2.5 AR |
| BA1978-RET-002 | [Empalme Norte](https://commons.wikimedia.org/wiki/File:Empalme_Norte_(1978).png) | Infraestructura ferroviaria/portuaria de Retiro | 287 × 594 | CC BY 2.5 AR |

Atribución que debe acompañar cualquier copia o derivado:
> Gobierno de la Ciudad Autónoma de Buenos Aires, fotografía aérea de 1978, vía Wikimedia Commons, CC BY 2.5 AR. Se debe enlazar la ficha original y https://creativecommons.org/licenses/by/2.5/ar/ e indicar las modificaciones realizadas.

La primera imagen contiene rótulos superpuestos en la versión disponible y ambas son recortes locales. No se deben usar para inferir escala, coordenadas o cobertura sin georreferenciación y puntos de control independientes.

## Descarga local reproducible

Desde la raíz del repositorio en Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\download_historical_references.ps1
```

El script:
- descarga solo las dos imágenes con licencia CC BY 2.5 AR identificada en sus fichas;
- comprueba que cada archivo exista y tenga tamaño no trivial;
- calcula SHA-256;
- genera `GIS/ReferenceImages/Historical1978/manifest.json` con procedencia, licencia, URL, tamaño y hash;
- no sube los binarios al repositorio público: el directorio queda excluido por `.gitignore`.

El script está preparado, pero la descarga desde el entorno de esta sesión no se pudo ejecutar: la resolución DNS de `upload.wikimedia.org` falla. Por tanto, no se afirma que los binarios estén descargados. El usuario podrá ejecutarlo desde Windows con conexión a Internet.

## Material de consulta excluido de la descarga automática

### ATC / Canal 7, 1978
[Ficha Wikimedia Commons](https://commons.wikimedia.org/wiki/File:ATC_Vista_A%C3%A9rea_(1978).jpg). La ficha declara dominio público en Argentina porque habría vencido el plazo fotográfico y cita *Summa* n.º 127 (agosto de 1978). También advierte que la obra puede seguir protegida en Estados Unidos. Se conserva como referencia documental; se excluye del descargador y de la redistribución internacional hasta una revisión jurídica territorial.

### Tránsito cerca del Correo Central, 1970
[Ficha Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Transito_en_buenos_aires_cerca_correo_central_1970.jpg). La ficha declara dominio público en Argentina para obra anónima, pero el enlace de origen conduce a una publicación en redes sociales y la cadena de custodia es débil. Útil para observación preliminar de colectivos, automóviles, pavimento y mobiliario; no se incluye en assets redistribuibles hasta reforzar la procedencia.

### Filmación DiFilm — Buenos Aires 1978
[“Tomas aéreas de la ciudad de Buenos Aires 1978”](https://www.youtube.com/watch?v=cvUIdehOLqI), código C-00243, duración 5:22. La descripción del archivo indica vistas desde helicóptero de Avenida del Libertador, Bosques de Palermo, Planetario, River, ESMA, Plaza de Mayo, Plaza San Martín, Puerto Madero y tránsito. Es una fuente audiovisual de gran valor para estudiar volumetría, vegetación, flujo vial, vehículos y señalización del período.

**Restricción:** DiFilm identifica el material como de su archivo y ofrece consultas para licenciarlo. No descargar ni extraer fotogramas para redistribuir en el juego sin autorización. Puede utilizarse el enlace como referencia de investigación y tomar notas descriptivas propias.

## Otras fuentes cartográficas

- [Plano mural oficial de 1968 — FADU-UBA](https://sites.google.com/fadu.uba.ar/atvp/inicio/sudoeste-de-la-ciudad-de-buenos-aires/cartograf%C3%ADas): fuente cercana al período; archivo digital en alta resolución y derechos pendientes.
- [Mapa Oficial de Buenos Aires 2009](https://buenosaires.gob.ar/gcaba_historico/archivo-de-publicaciones-2010-al-2016/actualizacion-del-mapa-oficial-1-2-y-3): la página informa que la edición anterior databa de 1970. Es necesario localizar la edición de 1970, no reemplazarla por 2009.
- [AGN — Cartografía Histórica](https://www.argentina.gob.ar/interior/archivo-general/cartografia-historica): colección para localizar planos históricos. La consulta pública no equivale a permiso de reproducción.
- [BA Data — acceso gratuito](https://buenosaires.gob.ar/innovacionytransformaciondigital/datos-abiertos-de-buenos-aires/como-empiezo-usar-ba-data): permite descargar datasets sin registro. Confirmar licencia del recurso concreto antes de incorporarlo a un juego comercial.

## Consecuencia para el diseño de GTBA

1. Las dos imágenes aéreas CC BY son referencias válidas para el sector Retiro/Libertador, no para reconstruir Palermo.
2. La filmación DiFilm es la fuente visual más prometedora para Palermo y el corredor norte en 1978, pero su uso debe limitarse a consulta hasta obtener permiso.
3. No inventar geometría georreferenciada a partir de fotografías oblicuas o recortes.
4. Palermo seguirá como piloto de blockout con datos espaciales contemporáneos y verificación histórica independiente.
5. Cada asset derivado deberá registrar fuente, fecha, licencia, atribución, modificaciones y estado histórico: VERIFICADO / APROXIMADO / ARTÍSTICO / PENDIENTE.
