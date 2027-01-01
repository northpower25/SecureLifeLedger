[CmdletBinding()]
param(
    [string]$InstallerDirectory = "target/x86_64-pc-windows-msvc/release/bundle/nsis"
)

$ErrorActionPreference = "Stop"

$installRoot = Join-Path $env:LOCALAPPDATA "SecureLifeLedger M2 Development Test"
$uninstallKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*"
if ((Get-ChildItem $installRoot -Recurse -Filter "securelifeledger-test-host.exe" -ErrorAction SilentlyContinue) -or
    (Get-ItemProperty $uninstallKey -ErrorAction SilentlyContinue |
        Where-Object DisplayName -eq "SecureLifeLedger M2 Development Test")) {
    throw "Eine bestehende Installation verhindert einen eindeutigen Smoke-Test."
}

$installer = Get-ChildItem (Join-Path $InstallerDirectory "*.exe") |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1
if (-not $installer) {
    throw "NSIS-Installer wurde nicht gefunden."
}

$installProcess = Start-Process -FilePath $installer.FullName -ArgumentList "/S" -Wait -PassThru
if ($null -eq $installProcess -or $null -eq $installProcess.ExitCode -or $installProcess.ExitCode -ne 0) {
    throw "Installer beendete sich mit ungültigem oder fehlerhaftem Exitcode $($installProcess.ExitCode)."
}

Write-Host "Installer-Exitcode: $($installProcess.ExitCode); erwarteter Installationspfad: $installRoot"
$uninstallEntry = Get-ItemProperty $uninstallKey -ErrorAction SilentlyContinue |
    Where-Object DisplayName -eq "SecureLifeLedger M2 Development Test" |
    Select-Object -First 1
if ($uninstallEntry) {
    Write-Host "HKCU-Uninstall: DisplayName=$($uninstallEntry.DisplayName); InstallLocation=$($uninstallEntry.InstallLocation); UninstallString=$($uninstallEntry.UninstallString)"
} else {
    Write-Host "HKCU-Uninstall: kein passender Eintrag gefunden."
}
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
if (-not $process.WaitForExit(15000)) {
    throw "Installierte Anwendung wurde nicht beendet."
}

if (-not $uninstallEntry -or -not $uninstallEntry.UninstallString) {
    throw "Registrierter Deinstallationspfad wurde nicht gefunden."
}

$uninstallString = $uninstallEntry.UninstallString
$uninstallExecutable = if ($uninstallString.StartsWith('"')) {
    $uninstallString.Split('"')[1]
} else {
    $uninstallString.Split(' ')[0]
}
$uninstallProcess = Start-Process -FilePath $uninstallExecutable -ArgumentList "/S" -Wait -PassThru
if ($null -eq $uninstallProcess -or $null -eq $uninstallProcess.ExitCode -or $uninstallProcess.ExitCode -ne 0) {
    throw "Deinstallation beendete sich mit ungültigem oder fehlerhaftem Exitcode $($uninstallProcess.ExitCode)."
}
Start-Sleep -Seconds 3
if (Test-Path $application.FullName) {
    throw "Anwendung ist nach der Deinstallation weiterhin installiert."
}
if (Get-ItemProperty $uninstallKey -ErrorAction SilentlyContinue |
    Where-Object DisplayName -eq "SecureLifeLedger M2 Development Test") {
    throw "Der Deinstallationseintrag ist weiterhin vorhanden."
}

Write-Host "WINDOWS-INSTALLER-SMOKE: PASS (Installieren, Start, Beenden, Deinstallieren)"
