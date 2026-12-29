# Install the F/A-18E module into the user's Saved Games DCS profile.
# Never writes into the DCS World program folder.

[CmdletBinding()]
param(
    [string]$SavedGamesPath,
    [switch]$WhatIf
)

$ErrorActionPreference = "Stop"

function Get-RepoRoot {
    return (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
}

function Get-ProfileRoot {
    param([string]$Override)

    if ($Override) {
        return (Resolve-Path $Override).Path
    }

    $savedGames = Join-Path $env:USERPROFILE "Saved Games"
    $stable = Join-Path $savedGames "DCS"
    $openBeta = Join-Path $savedGames "DCS.openbeta"

    $stableExists = Test-Path $stable
    $betaExists = Test-Path $openBeta

    if ($stableExists -and $betaExists) {
        $stableTime = (Get-Item $stable).LastWriteTimeUtc
        $betaTime = (Get-Item $openBeta).LastWriteTimeUtc
        if ($betaTime -gt $stableTime) {
            return $openBeta
        }
        return $stable
    }

    if ($stableExists) {
        return $stable
    }

    if ($betaExists) {
        return $openBeta
    }

    # No profile yet. Create the stable Saved Games profile folder, not a program-folder install.
    New-Item -ItemType Directory -Force -Path $stable | Out-Null
    return $stable
}

$repoRoot = Get-RepoRoot
$source = Join-Path $repoRoot "mod\FA-18E"
if (-not (Test-Path (Join-Path $source "entry.lua"))) {
    throw "Module source is missing entry.lua: $source"
}

$profileRoot = Get-ProfileRoot -Override $SavedGamesPath
$destination = Join-Path $profileRoot "Mods\aircraft\FA-18E"

$programFiles = @(
    ${env:ProgramFiles},
    ${env:ProgramFiles(x86)}
) | Where-Object { $_ }

foreach ($root in $programFiles) {
    $dcsRoot = Join-Path $root "Eagle Dynamics"
    if ($destination.StartsWith($dcsRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Refusing to install into the DCS program folder: $destination"
    }
}

Write-Output "Source: $source"
Write-Output "Destination: $destination"

if ($WhatIf) {
    Write-Output "WhatIf: no files copied."
    return
}

if (Test-Path $destination) {
    Remove-Item -Recurse -Force $destination
}

New-Item -ItemType Directory -Force -Path (Split-Path $destination) | Out-Null
Copy-Item -Path $source -Destination $destination -Recurse -Force

$installedEntry = Join-Path $destination "entry.lua"
if (-not (Test-Path $installedEntry)) {
    throw "Install failed: $installedEntry was not created."
}

Write-Output "Installed FA-18E to $destination"
