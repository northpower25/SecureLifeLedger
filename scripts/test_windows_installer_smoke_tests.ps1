$ErrorActionPreference = "Stop"
$root = Join-Path ([System.IO.Path]::GetTempPath()) "installer-smoke-$([guid]::NewGuid())"
$previousLocalAppData = $env:LOCALAPPDATA
$env:LOCALAPPDATA = $root
$installerDirectory = Join-Path $root "installer"
$application = Join-Path $root "Programs/SecureLifeLedger/securelifeledger-test-host.exe"
$installer = Join-Path $installerDirectory "setup with spaces.exe"
$uninstaller = Join-Path $root "uninstall with spaces.exe"

function Get-ItemProperty {
    param($Path, $ErrorAction)
    if ($global:installerSmokeRegistered) {
        [pscustomobject]@{
            DisplayName = "SecureLifeLedger M2 Development Test"
            UninstallString = "`"$uninstaller`""
        }
    }
}

function Start-Process {
    param($FilePath, $ArgumentList, [switch]$Wait, [switch]$PassThru)
    if ($FilePath -eq $application) {
        $process = [pscustomobject]@{ Id = 123; HasExited = $false; ExitCode = $null }
        $process | Add-Member -MemberType ScriptMethod -Name WaitForExit -Value { param($timeout) $true }
        return $process
    }
    if (-not $Wait -or -not $PassThru -or $ArgumentList -ne "/S") {
        throw "NSIS-Prozess muss mit /S, -Wait und -PassThru gestartet werden."
    }
    if ($FilePath -eq $installer) {
        if ($global:installerSmokeScenario -ne "missing-application") {
            New-Item -ItemType Directory -Force (Split-Path $application) | Out-Null
            New-Item -ItemType File -Force $application | Out-Null
        }
        $global:installerSmokeRegistered = $global:installerSmokeScenario -ne "missing-registration"
        if ($global:installerSmokeScenario -eq "install-no-process") { return }
        $code = if ($global:installerSmokeScenario -eq "install-null") { $null } elseif ($global:installerSmokeScenario -eq "install-error") { 1 } else { 0 }
    } elseif ($FilePath -eq $uninstaller) {
        if ($global:installerSmokeScenario -ne "remaining-application") { Remove-Item $application }
        if ($global:installerSmokeScenario -ne "remaining-registration") { $global:installerSmokeRegistered = $false }
        if ($global:installerSmokeScenario -eq "uninstall-no-process") { return }
        $code = if ($global:installerSmokeScenario -eq "uninstall-null") { $null } elseif ($global:installerSmokeScenario -eq "uninstall-error") { 1 } else { 0 }
    } else {
        throw "Unerwarteter Prozess: $FilePath"
    }
    [pscustomobject]@{ ExitCode = $code }
}

function Start-Sleep { param($Seconds) }
function Stop-Process { param($Id, $ErrorAction) }

try {
    New-Item -ItemType Directory -Force $installerDirectory, (Join-Path $root "Programs") | Out-Null
    New-Item -ItemType File $installer | Out-Null
    foreach ($case in @(
        @{ Name = "success"; Error = $null }
        @{ Name = "install-null"; Error = "Installer beendete sich" }
        @{ Name = "install-no-process"; Error = "Installer beendete sich" }
        @{ Name = "install-error"; Error = "Installer beendete sich" }
        @{ Name = "missing-application"; Error = "Testanwendung wurde nicht gefunden" }
        @{ Name = "missing-registration"; Error = "Registrierter Deinstallationspfad wurde nicht gefunden" }
        @{ Name = "uninstall-null"; Error = "Deinstallation beendete sich" }
        @{ Name = "uninstall-no-process"; Error = "Deinstallation beendete sich" }
        @{ Name = "uninstall-error"; Error = "Deinstallation beendete sich" }
        @{ Name = "remaining-application"; Error = "weiterhin installiert" }
        @{ Name = "remaining-registration"; Error = "Deinstallationseintrag ist weiterhin vorhanden" }
        @{ Name = "existing-installation"; Error = "bestehende Installation" }
    )) {
        $global:installerSmokeScenario = $case.Name
        $global:installerSmokeRegistered = $false
        Remove-Item (Split-Path $application) -Recurse -Force -ErrorAction SilentlyContinue
        if ($case.Name -eq "existing-installation") { $global:installerSmokeRegistered = $true }
        $actualError = $null
        try {
            & (Join-Path $PSScriptRoot "test_windows_installer.ps1") -InstallerDirectory $installerDirectory
        } catch {
            $actualError = $_.Exception.Message
        }
        if (($null -eq $case.Error -and $null -ne $actualError) -or
            ($null -ne $case.Error -and ($null -eq $actualError -or -not $actualError.Contains($case.Error)))) {
            throw "Test $($case.Name): erwartet '$($case.Error)', erhalten '$actualError'."
        }
        Write-Host "PASS: $($case.Name)"
    }
} finally {
    $env:LOCALAPPDATA = $previousLocalAppData
    Remove-Variable installerSmokeScenario, installerSmokeRegistered -Scope Global -ErrorAction SilentlyContinue
    Remove-Item $root -Recurse -Force -ErrorAction SilentlyContinue
}
