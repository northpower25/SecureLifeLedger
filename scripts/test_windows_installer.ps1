[CmdletBinding()]
param(
    [string]$InstallerDirectory = "target/x86_64-pc-windows-msvc/release/bundle/nsis"
)

$ErrorActionPreference = "Stop"

$installer = Get-ChildItem (Join-Path $InstallerDirectory "*.exe") |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1
if (-not $installer) {
    throw "NSIS-Installer wurde nicht gefunden."
}

& $installer.FullName /S
if ($LASTEXITCODE -ne 0) {
    throw "Installer beendete sich mit Exitcode $LASTEXITCODE."
}

$installRoot = Join-Path $env:LOCALAPPDATA "Programs"
$application = Get-ChildItem $installRoot -Recurse -Filter "securelifeledger-test-host.exe" -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1
if (-not $application) {
    throw "Installierte SecureLifeLedger-Testanwendung wurde nicht gefunden."
}

$process = Start-Process $application.FullName -PassThru
Start-Sleep -Seconds 5
if ($process.HasExited) {
    throw "Installierte Anwendung beendete sich während des Smoke-Tests (Exitcode $($process.ExitCode))."
}
Stop-Process -Id $process.Id -ErrorAction Stop

$uninstallEntry = Get-ItemProperty "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*" -ErrorAction SilentlyContinue |
    Where-Object DisplayName -eq "SecureLifeLedger M2 Development Test" |
    Select-Object -First 1
if (-not $uninstallEntry -or -not $uninstallEntry.UninstallString) {
    throw "Registrierter Deinstallationspfad wurde nicht gefunden."
}

$uninstallString = $uninstallEntry.UninstallString
$uninstallExecutable = if ($uninstallString.StartsWith('"')) {
    $uninstallString.Split('"')[1]
} else {
    $uninstallString.Split(' ')[0]
}
& $uninstallExecutable /S
if ($LASTEXITCODE -ne 0) {
    throw "Deinstallation beendete sich mit Exitcode $LASTEXITCODE."
}
Start-Sleep -Seconds 3
if (Test-Path $application.FullName) {
    throw "Anwendung ist nach der Deinstallation weiterhin installiert."
}

Write-Host "WINDOWS-INSTALLER-SMOKE: PASS (Installieren, Start, Beenden, Deinstallieren)"
