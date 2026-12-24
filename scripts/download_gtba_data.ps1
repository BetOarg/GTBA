[CmdletBinding()]
param(
    [int]$MaxMb = 700
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot

$PythonLauncher = Get-Command py -ErrorAction SilentlyContinue
if (-not $PythonLauncher) {
    throw "No se encontró el lanzador 'py'. Instala Python 3.10+ y vuelve a ejecutar."
}

$PythonVersion = & py -3 --version 2>&1
if ($LASTEXITCODE -ne 0) {
    throw "No se pudo ejecutar Python 3. Comprueba que Python 3.10+ esté instalado."
}
Write-Host "Python detectado: $PythonVersion"

$VenvPython = Join-Path $RepoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $VenvPython)) {
    Write-Host "Creando entorno virtual local..."
    & py -3 -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw "Falló la creación del entorno virtual." }
}

Write-Host "Iniciando descarga de los recursos vectoriales seleccionados de BA Data..."
& $VenvPython scripts/fetch_badata_resources.py --max-mb $MaxMb
$DownloadExitCode = $LASTEXITCODE

$Manifest = Join-Path $RepoRoot "GIS\WorkingData\BAData\download-manifest.json"
if (Test-Path $Manifest) {
    Write-Host "Manifiesto de descarga: $Manifest"
} else {
    Write-Warning "No se generó el manifiesto. Revisar conectividad y salida del descargador."
}

if ($DownloadExitCode -ne 0) {
    throw "La descarga terminó con errores. Consulta el manifiesto y los mensajes anteriores; no se considera completa."
}

Write-Host "Descarga finalizada sin errores. Los datos quedan en GIS/WorkingData/BAData y no se suben a Git."
