# Validación de hardware y entorno de desarrollo

## Objetivo

Comprobar que el equipo puede abrir, editar, compilar y ejecutar un proyecto mínimo antes de fijar la versión de Unreal Engine o producir assets de gran tamaño.

## Estado conocido del equipo

Los datos registrados para la estación de desarrollo son:

- Windows 11.
- AMD Ryzen 3 3200.
- 8 GB de RAM.
- GPU AMD con 3 GB de memoria gráfica.

Estos datos deben volver a medirse en el equipo antes de tomar una decisión. El nombre comercial de la GPU y su memoria dedicada exacta siguen pendientes.

## Referencia oficial de Unreal Engine

La documentación oficial de Unreal Engine 5.9 recomienda 32 GB de RAM y 8 GB o más de memoria gráfica para desarrollo. La documentación también indica que Windows 11 es compatible y que las funciones modernas de renderizado tienen requisitos adicionales.

Fuente oficial:
- https://dev.epicgames.com/documentation/en-us/unreal-engine/hardware-and-software-specifications-for-unreal-engine

La configuración conocida de GTBA está por debajo de esas recomendaciones. Esto no demuestra que Unreal no pueda abrir ni que un ejecutable final optimizado no pueda funcionar; sí implica un riesgo alto para el editor, la compilación, el modelado y la carga de escenas grandes.

## Regla de decisión

No crear todavía el proyecto Unreal definitivo.

Primero ejecutar una prueba local de bajo costo:

1. Confirmar CPU, RAM, GPU, memoria dedicada, versión de Windows y espacio libre.
2. Identificar si Unreal Engine está instalado y qué versión exacta.
3. Identificar Blender y Visual Studio/Build Tools, si están instalados.
4. Abrir un proyecto vacío de la versión instalada.
5. Crear una escena mínima sin Nanite, Lumen, World Partition ni assets pesados.
6. Medir memoria, FPS, estabilidad y tiempo de apertura.
7. Compilar un ejecutable Windows de prueba, si el toolchain disponible lo permite.

## Comandos de diagnóstico PowerShell

Ejecutar en Windows PowerShell. Son comandos de solo lectura:

```powershell
Write-Host "=== SISTEMA OPERATIVO ==="
Get-CimInstance Win32_OperatingSystem |
  Select-Object Caption, Version, OSArchitecture,
    @{Name="RAM_GB";Expression={[math]::Round($_.TotalVisibleMemorySize / 1MB, 2)}}

Write-Host "`n=== CPU ==="
Get-CimInstance Win32_Processor |
  Select-Object Name, NumberOfCores, NumberOfLogicalProcessors,
    MaxClockSpeed

Write-Host "`n=== GPU ==="
Get-CimInstance Win32_VideoController |
  Select-Object Name,
    @{Name="VRAM_GB_reported";Expression={
      if ($_.AdapterRAM) {[math]::Round($_.AdapterRAM / 1GB, 2)} else {"No disponible"}
    }},
    DriverVersion, DriverDate

Write-Host "`n=== ESPACIO LIBRE ==="
Get-PSDrive -PSProvider FileSystem |
  Select-Object Name,
    @{Name="Free_GB";Expression={[math]::Round($_.Free / 1GB, 2)}}

Write-Host "`n=== UNREAL ENGINE ==="
$ueRegistry = "HKLM:\SOFTWARE\EpicGames\Unreal Engine\Builds"
if (Test-Path $ueRegistry) {
  Get-ItemProperty $ueRegistry | Format-List *
} else {
  Write-Host "No se encontró registro de instalaciones Unreal en la ruta consultada."
}
Get-ChildItem "C:\Program Files\Epic Games" -Directory -ErrorAction SilentlyContinue |
  Select-Object FullName

Write-Host "`n=== BLENDER ==="
Get-Command blender.exe -ErrorAction SilentlyContinue |
  Select-Object Source, Version

Write-Host "`n=== VISUAL STUDIO ==="
$vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
if (Test-Path $vswhere) {
  & $vswhere -all -products '*' -property installationVersion
} else {
  Write-Host "vswhere no encontrado; Visual Studio/Build Tools queda sin verificar."
}
```

Nota: Windows puede reportar de forma incompleta la memoria de algunos adaptadores gráficos. Contrastar el resultado con Administrador de tareas > Rendimiento > GPU.

## Criterios de aprobación del prototipo técnico

| Prueba | Aprobación |
|---|---|
| Editor | Abre el proyecto sin errores críticos |
| Memoria | No mantiene el sistema en paginación constante ni provoca cierres |
| Escena mínima | Navegación estable en una escena vacía con iluminación básica |
| Vehículo de prueba | Movimiento y cámara sin bloqueos |
| Compilación | Build Windows reproducible, si el toolchain está instalado |
| Rendimiento | FPS, memoria y tiempos registrados; no inventar un objetivo hasta medir |
| Repetibilidad | La prueba puede repetirse con instrucciones y versión documentadas |

## Alternativa si Unreal no resulta viable

No cambiar el motor automáticamente. Preparar una comparación técnica de herramientas gratuitas, con prioridad para Godot, usando el mismo alcance mínimo: una manzana urbana, un vehículo conducible, cámara, colisión y tráfico simplificado.

La decisión debe considerar:
- posibilidad real de trabajar en el equipo disponible;
- exportación Windows;
- física vehicular arcade;
- streaming y construcción por sectores;
- herramientas gratuitas de modelado y GIS;
- licencias y dependencias;
- rendimiento medido, no promesas del motor.

## Restricciones

- No alquilar GPU ni contratar servicios remotos.
- No comprar RAM, GPU, plugins ni assets como condición del plan.
- No fijar versión del motor sin comprobar instalación y compatibilidad.
- No declarar el proyecto creado, compilado o validado hasta tener evidencia local.
