[CmdletBinding()]
param(
    [int]$MaxMb = 700
)

$ErrorActionPreference = "Continue"
$Failures = @()

$gisScript = Join-Path $PSScriptRoot "download_gtba_data.ps1"
$historicalScript = Join-Path $PSScriptRoot "download_historical_references.ps1"
$censusScript = Join-Path $PSScriptRoot "download_indec_census_1970.ps1"

$tasks = @(
    @{ Name = "BA Data GIS (calles, manzanas, espacios verdes y barrios)"; Script = $gisScript; Kind = "GIS" },
    @{ Name = "Referencias aéreas históricas CC BY 2.5 AR"; Script = $historicalScript; Kind = "HISTORICAL" },
    @{ Name = "Cartografía censal INDEC 1970 (referencia de investigación)"; Script = $censusScript; Kind = "HISTORICAL" }
)

foreach ($task in $tasks) {
    Write-Host ""
    Write-Host "============================================================"
    Write-Host $task.Name
    Write-Host "============================================================"
    try {
        if (!(Test-Path $task.Script)) {
            throw "No se encuentra el script: $($task.Script)"
        }
        $global:LASTEXITCODE = 0
        if ($task.Kind -eq "GIS") {
            & $task.Script -MaxMb $MaxMb
        } else {
            & $task.Script
        }
        if ($LASTEXITCODE -ne 0) {
            throw "El proceso devolvió código $LASTEXITCODE."
        }
    }
    catch {
        $Failures += [pscustomobject]@{ Task = $task.Name; Error = $_.Exception.Message }
        Write-Warning "Falló esta tarea: $($_.Exception.Message)"
        Write-Warning "Se continuará con la siguiente descarga."
    }
}

Write-Host ""
if ($Failures.Count -gt 0) {
    Write-Host "RESULTADO: PARCIAL. Una o más descargas requieren revisión."
    $Failures | Format-Table -AutoSize
    $global:LASTEXITCODE = 1
    throw "Una o más descargas fallaron. Revisar los mensajes anteriores."
}
Write-Host "RESULTADO: las tres tareas terminaron sin errores. Revisar los manifiestos antes de procesar los datos."
$global:LASTEXITCODE = 0
return
