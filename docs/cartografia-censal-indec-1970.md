# Cartografía censal INDEC — Capital Federal, 1970

**Estado:** fuente digital primaria localizada; descarga binaria en el entorno de trabajo no verificada.  
**Uso previsto:** reconstrucción de la trama urbana anterior a 1978 y control cruzado del blockout de GTBA.

## Fuente primaria

- **Publicación:** *Censo Nacional de Población, Familias y Viviendas — 1970. Capital Federal: cartografía de los distritos escolares con fracciones y radios*.
- **Institución:** Instituto Nacional de Estadística y Censos (INDEC).
- **Edición:** Buenos Aires, 1970; Tomo II.
- **Catálogo oficial:** https://biblioteca.indec.gob.ar/cgi-bin/wxis.exe/iah/scripts/?IsisScript=iah.xis&base=minde&exprSearch=DISTRITOS+ESCOLARES&indexSearch=DD&lang=es&nextAction=lnk
- **PDF digitalizado (21 páginas):** https://biblioteca.indec.gob.ar/bases/minde/1c1970x5.pdf
- **Registro bibliográfico de Estadística de la Ciudad:** https://estadisticaciudad.gob.ar/pergamo/documento.php?id=PERGAMO.1.2007&recno=2007&ui=1

La portada del PDF identifica el documento como Tomo II y lo titula “Capital Federal — Cartografía de los Distritos Escolares con Fracciones y Radios”. El catálogo INDEC lo indexa en la colección del Censo 1970, ubicación C/1970 X5.

## Contenido y utilidad

El estudio técnico *Comparabilidad retrospectiva en la cartografía censal digital del INDEC* describe que el Tomo II contiene un plano por distrito escolar con límites de fracciones censales, nombres de calles, numeración de manzanas e inventario de lugares (plazas, edificios públicos y conjuntos de vivienda). Informa además que los 21 planos fueron digitalizados/georreferenciados y que el trabajo produjo 265 fracciones censales de 1970.

Referencias técnicas:
- https://www.estadisticaciudad.gob.ar/eyc/wp-content/uploads/2022/09/poblacion_2021_030.pdf
- https://www.estadisticaciudad.gob.ar/eyc/wp-content/uploads/2021/12/poblacion_2021_art2.pdf

Este material es una fuente primaria de cartografía censal de 1970. Puede servir para:
1. Reconstruir el patrón de manzanas y calles que antecede al escenario de 1978.
2. Identificar nomenclatura y numeración histórica de manzanas.
3. Contrastar la persistencia o transformación de plazas, edificios públicos y conjuntos urbanos.
4. Orientar la georreferenciación de fotografías aéreas y planos posteriores.
5. Delimitar un blockout aproximado del corredor, siempre con fuentes complementarias.

## Límites: no confundir con un plano vial de 1978

- La fecha es 1970, no 1978.
- Los límites de fracciones/radios censales no son límites de calles ni geometría de carriles.
- La publicación no acredita por sí sola sentidos de circulación, semáforos, paradas, anchos de calzada, trazas ferroviarias operativas ni estado de obras en 1978.
- No sustituye las fotos aéreas de 1978 ni el relevamiento de fuentes de cada sector.
- No se ha validado todavía la escala, georreferenciación, resolución de cada hoja ni su error espacial.
- No se ha verificado una licencia abierta específica para reutilizar las páginas escaneadas o derivados en una distribución comercial. Mantener el PDF como referencia de investigación hasta confirmar derechos y condiciones de reproducción.

## Descarga local automatizada

Se agregó `scripts/download_indec_census_1970.ps1`. El lanzador `scripts/download_all_research_data.ps1` ya lo ejecuta como tercera tarea, junto con los recursos BA Data y las dos imágenes aéreas CC BY 2.5 AR.

El script guarda el PDF y `manifest.json` en `GIS/WorkingData/HistoricalCensus1970/`, valida tamaño y cabecera PDF, calcula SHA-256 y registra la fuente. Ese directorio está excluido de Git. El acceso público al archivo no equivale a una licencia de redistribución comercial; el script deja esta advertencia en el manifiesto y en consola.

No se ha confirmado una descarga real en esta sesión. La ejecución local desde Windows sigue pendiente.

## Procedimiento de incorporación GIS

1. Ejecutar el lanzador integral desde la raíz del repositorio:
   ```powershell
   Set-ExecutionPolicy -Scope Process Bypass
   .\scripts\download_all_research_data.ps1
   ```
2. Verificar que el PDF se encuentre en `GIS/WorkingData/HistoricalCensus1970/` y que el manifiesto incluya tamaño y SHA-256.
3. Renderizar las páginas de mapas a resolución suficiente y mantener el PDF original.
4. Identificar el distrito escolar y las hojas que cubren Palermo, Recoleta, Retiro y el resto del corredor.
5. Registrar escala, retícula, puntos de control y sistema de referencia si están indicados.
6. Georreferenciar en QGIS mediante puntos persistentes identificables en fuentes independientes; registrar transformación y residuales.
7. Vectorizar solo elementos necesarios para el blockout, manteniendo cada entidad etiquetada como `VERIFICADO`, `APROXIMADO`, `ARTÍSTICO` o `PENDIENTE`.
8. Contrastar con imágenes aéreas de 1978, fotografías fechadas y planos de época antes de asignar geometría 1978.
9. No incorporar imágenes escaneadas ni derivados al juego distribuido hasta confirmar derechos.

## Estado de validación

| Control | Estado |
|---|---|
| Registro bibliográfico INDEC | VERIFICADO |
| PDF accesible mediante enlace del catálogo | VERIFICADO en navegador |
| Portada y denominación Tomo II | VERIFICADO visualmente |
| Cobertura de los 21 distritos y contenido de manzanas/calles | DOCUMENTADO por estudio técnico; revisar hoja por hoja |
| Script local de descarga y manifiesto | IMPLEMENTADO en rama; no ejecutado |
| Descarga binaria al entorno local | PENDIENTE |
| Identificación de hojas del corredor Palermo–Núñez | PENDIENTE |
| CRS, escala y error de georreferenciación | PENDIENTE |
| Licencia para uso comercial y redistribución | PENDIENTE |
| Vectorización e integración en Unreal | PENDIENTE |

**Conclusión:** la búsqueda de cartografía censal de 1970 deja de ser una pista sin documento: el PDF original del Tomo II está localizado en la Biblioteca Digital del INDEC. Es una base histórica valiosa para reconstruir el tejido urbano, pero su georreferenciación, derechos y correspondencia con 1978 deben validarse antes de convertirla en datos de juego.
