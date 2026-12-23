[CmdletBinding()]
param(
    [int]$MaxMb = 700
)

$ErrorActionPreference = "Continue"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$Failures = @()

$tasks = @(
    @{ Name = "BA Data GIS (calles, manzanas, espacios verdes y barrios)"; Script = (Join-Path $PSScriptRoot "download_gtba_data.ps1"); Args = @("-MaxMb", "$MaxMb") },
    @{ Name = "Referencias aéreas históricas CC BY 2.5 AR"; Script = (Join-Path $PSScriptRoot "download_historical_references.ps1"); Args = @() }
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
        & $task.Script @($task.Args)
        if ($LASTEXITCODE -and $LASTEXITCODE -ne 0) {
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
    exit 1
}
Write-Host "RESULTADO: ambas descargas terminaron sin errores. Revisar los manifiestos antes de procesar los datos."
exit 0
