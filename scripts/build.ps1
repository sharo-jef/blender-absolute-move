#Requires -Version 5.1
<#
.SYNOPSIS
    Package the Absolute Move Blender addon into a distributable zip.

.DESCRIPTION
    Reads the version from bl_info in __init__.py, then creates
    dist/absolute_move-vX.Y.Z.zip containing the addon directory.

.PARAMETER Version
    Override the version string (e.g. "1.2.3"). Defaults to the value
    found in __init__.py.

.EXAMPLE
    .\build.ps1
    .\build.ps1 -Version 1.2.3
#>
param(
    [string]$Version
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$Root = Split-Path $PSScriptRoot -Parent
$InitFile = Join-Path $Root '__init__.py'
$DistDir = Join-Path $Root 'dist'
$AddonName = 'absolute_move'

# --- Resolve version ---
if (-not $Version) {
    $content = Get-Content $InitFile -Raw
    if ($content -match '"version":\s*\((\d+),\s*(\d+),\s*(\d+)\)') {
        $Version = "$($Matches[1]).$($Matches[2]).$($Matches[3])"
    }
    else {
        Write-Error "Could not read version from bl_info in __init__.py"
    }
}

# --- Build zip ---
$null = New-Item -ItemType Directory -Force -Path $DistDir

$ZipPath = Join-Path $DistDir "${AddonName}-v${Version}.zip"
$StageDir = Join-Path ([System.IO.Path]::GetTempPath()) $AddonName

# Clean any previous staging dir
if (Test-Path $StageDir) { Remove-Item $StageDir -Recurse -Force }
$null = New-Item -ItemType Directory -Path $StageDir

Copy-Item $InitFile (Join-Path $StageDir '__init__.py')

if (Test-Path $ZipPath) { Remove-Item $ZipPath -Force }
Compress-Archive -Path $StageDir -DestinationPath $ZipPath

Remove-Item $StageDir -Recurse -Force

Write-Host "Built: $ZipPath"
