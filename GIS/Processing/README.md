# Procesamiento GIS

Los procesos deben ser reproducibles y locales. No subir datos originales grandes a Git por defecto.

## Herramientas
- QGIS para inspección, reproyección, georreferenciación y validación.
- GDAL/OGR para operaciones por lotes cuando haga falta.
- BlenderGIS como puente opcional hacia Blender.
- RoadForge/OpenDRIVE como candidatos de importación a Unreal, pendientes de prueba.

## Reglas
1. No modificar el original descargado.
2. Registrar checksum SHA-256.
3. No asumir CRS: leerlo del archivo o metadatos.
4. Guardar capas derivadas con nombres y CRS explícitos.
5. Separar datos actuales, históricos confirmados, hipótesis y decisiones de diseño.
6. Guardar parámetros y versiones de herramientas.
7. No publicar datos con licencia o derechos no confirmados.
