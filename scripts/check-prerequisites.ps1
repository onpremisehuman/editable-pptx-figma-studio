#requires -Version 7.0

$ErrorActionPreference = "Stop"

function Test-CommandAvailable {
    param([Parameter(Mandatory = $true)][string]$Name)
    return $null -ne (Get-Command $Name -ErrorAction SilentlyContinue)
}

function Get-InstalledFontNames {
    $registryPaths = @(
        "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts",
        "HKCU:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts"
    )

    $names = foreach ($registryPath in $registryPaths) {
        if (Test-Path -LiteralPath $registryPath) {
            (Get-ItemProperty -LiteralPath $registryPath).PSObject.Properties |
                Where-Object { $_.Name -notmatch '^PS' } |
                ForEach-Object { $_.Name }
        }
    }

    return @($names | Sort-Object -Unique)
}

$fontNames = Get-InstalledFontNames
$requiredFonts = @(
    "Paperlogy 8 ExtraBold",
    "Paperlogy 6 SemiBold",
    "Paperlogy 4 Regular",
    "비트로 코어 TTF"
)

$fontStatus = foreach ($requiredFont in $requiredFonts) {
    [pscustomobject]@{
        name = $requiredFont
        installed = [bool]($fontNames | Where-Object { $_ -like "*$requiredFont*" })
    }
}

$figmaCandidates = @("$env:LOCALAPPDATA\Figma\Figma.exe")
$figmaDesktop = $figmaCandidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
$powerPointInstalled = $null -ne [type]::GetTypeFromProgID("PowerPoint.Application")

$result = [pscustomobject]@{
    runtimes = [pscustomobject]@{
        git = Test-CommandAvailable -Name "git"
        gh = Test-CommandAvailable -Name "gh"
        node = Test-CommandAvailable -Name "node"
        bun = Test-CommandAvailable -Name "bun"
    }
    optionalApplications = [pscustomobject]@{
        powerPoint = $powerPointInstalled
        figmaDesktop = [bool]$figmaDesktop
        figmaDesktopPath = $figmaDesktop
    }
    fonts = $fontStatus
    allRequiredFontsInstalled = -not ($fontStatus.installed -contains $false)
    notes = @(
        "PowerPoint is optional for generation and recommended for final manual PPTX QA.",
        "Figma Desktop is optional for remote MCP generation and required for the local-font plugin route.",
        "Figma MCP connection and account font-upload capability require separate manual verification."
    )
}

$result | ConvertTo-Json -Depth 6
