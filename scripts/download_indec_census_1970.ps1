[CmdletBinding()]
param(
    [string]$Destination = "GIS/WorkingData/HistoricalCensus1970"
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$destinationPath = Join-Path $repoRoot $Destination
New-Item -ItemType Directory -Force -Path $destinationPath | Out-Null

$source = "https://biblioteca.indec.gob.ar/bases/minde/1c1970x5.pdf"
$catalog = "https://biblioteca.indec.gob.ar/cgi-bin/wxis.exe/iah/scripts/?IsisScript=iah.xis&base=minde&exprSearch=DISTRITOS+ESCOLARES&indexSearch=DD&lang=es&nextAction=lnk"
$fileName = "indec_censo_1970_capital_federal_cartografia_tomo_II.pdf"
$target = Join-Path $destinationPath $fileName

[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Write-Host "Descargando cartografía censal INDEC 1970 (Tomo II)..."
Invoke-WebRequest -Uri $source -OutFile $target -UseBasicParsing

if (!(Test-Path $target)) {
    throw "No se creó el archivo esperado: $target"
}
$item = Get-Item $target
if ($item.Length -lt 10000) {
    throw "El archivo descargado es demasiado pequeño ($($item.Length) bytes)."
}

$bytes = [System.IO.File]::ReadAllBytes($target)
$header = [System.Text.Encoding]::ASCII.GetString($bytes, 0, [Math]::Min(5, $bytes.Length))
if ($header -ne "%PDF-") {
    throw "El archivo no tiene cabecera PDF válida. No se considera una descarga correcta."
}

$hash = (Get-FileHash -Path $target -Algorithm SHA256).Hash.ToLowerInvariant()
$manifest = [pscustomobject]@{
    title = "Censo Nacional de Población, Familias y Viviendas 1970 - Capital Federal: cartografía de los distritos escolares con fracciones y radios"
    institution = "Instituto Nacional de Estadística y Censos (INDEC)"
    edition = "Buenos Aires, 1970; Tomo II"
    file = $fileName
    bytes = $item.Length
    sha256 = $hash
    source_url = $source
    catalog_url = $catalog
    downloaded_utc = (Get-Date).ToUniversalTime().ToString("o")
    license_status = "Not verified for commercial redistribution; research reference only pending rights review"
    modifications = "None"
}
$manifestPath = Join-Path $destinationPath "manifest.json"
$manifest | ConvertTo-Json -Depth 5 | Set-Content -Path $manifestPath -Encoding UTF8

Write-Host "Descarga PDF verificada. SHA-256: $hash"
Write-Host "Manifiesto: $manifestPath"
Write-Warning "El acceso público al PDF no equivale a una licencia de redistribución comercial. Mantener fuera del juego distribuido hasta verificar derechos."
