[CmdletBinding()]
param(
    [string]$Destination = "GIS/ReferenceImages/Historical1978"
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$destinationPath = Join-Path $repoRoot $Destination
New-Item -ItemType Directory -Force -Path $destinationPath | Out-Null

# Original files are downloaded from Wikimedia Commons.
# Only items with an individually documented reusable license are included.
$sources = @(
    @{
        id = "BA1978-RET-001"
        file = "pasaje_seaver_plaza_tedin_1978.png"
        url = "https://upload.wikimedia.org/wikipedia/commons/7/72/Pasaje_Seaver_y_Plaza_Ted%C3%ADn_vistos_desde_el_aire_%281978%29.png"
        page = "https://commons.wikimedia.org/wiki/File:Pasaje_Seaver_y_Plaza_Ted%C3%ADn_vistos_desde_el_aire_(1978).png"
        title = "Pasaje Seaver y Plaza Tedín vistos desde el aire (1978)"
        creator = "Gobierno de la Ciudad Autónoma de Buenos Aires"
        license = "CC BY 2.5 AR"
        licenseUrl = "https://creativecommons.org/licenses/by/2.5/ar/"
        date = "1978"
        area = "Retiro; Plaza Tedín; Avenida del Libertador"
    },
    @{
        id = "BA1978-RET-002"
        file = "empalme_norte_1978.png"
        url = "https://upload.wikimedia.org/wikipedia/commons/a/ac/Empalme_Norte_%281978%29.png"
        page = "https://commons.wikimedia.org/wiki/File:Empalme_Norte_(1978).png"
        title = "Empalme Norte (1978)"
        creator = "Gobierno de la Ciudad Autónoma de Buenos Aires"
        license = "CC BY 2.5 AR"
        licenseUrl = "https://creativecommons.org/licenses/by/2.5/ar/"
        date = "1978"
        area = "Retiro; infraestructura ferroviaria/portuaria"
    }
)

[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$manifest = @()
foreach ($source in $sources) {
    $target = Join-Path $destinationPath $source.file
    Write-Host "Descargando $($source.title)..."
    Invoke-WebRequest -Uri $source.url -OutFile $target -UseBasicParsing
    if (!(Test-Path $target) -or (Get-Item $target).Length -lt 1024) {
        throw "Descarga incompleta o inválida: $($source.file)"
    }
    $hash = (Get-FileHash -Path $target -Algorithm SHA256).Hash.ToLowerInvariant()
    $manifest += [pscustomobject]@{
        id = $source.id
        file = $source.file
        bytes = (Get-Item $target).Length
        sha256 = $hash
        title = $source.title
        date = $source.date
        area = $source.area
        creator = $source.creator
        source_page = $source.page
        source_url = $source.url
        license = $source.license
        license_url = $source.licenseUrl
        downloaded_utc = (Get-Date).ToUniversalTime().ToString("o")
        modifications = "None"
    }
}
$manifestPath = Join-Path $destinationPath "manifest.json"
$manifest | ConvertTo-Json -Depth 5 | Set-Content -Path $manifestPath -Encoding UTF8
Write-Host ""
Write-Host "Descargas verificadas. Manifiesto: $manifestPath"
Write-Host "Los archivos quedan fuera de Git por .gitignore. No redistribuir sin conservar atribución y licencia."
