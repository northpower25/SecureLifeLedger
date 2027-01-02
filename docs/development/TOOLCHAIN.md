# Gepinnte Toolchain

## Verbindliche R0-Versionen

`toolchain.json` ist die maschinenlesbare Quelle. Die kleinen
Versionsdateien und `package.json` halten dieselben Pins für
Standardwerkzeuge sichtbar.

| Bestandteil | Version | Herkunft / Beleg |
| --- | --- | --- |
| Node.js | `22.13.0` | vorhandener Engine-Bereich `>=22.13.0 <23`; `.nvmrc`, `.node-version` |
| npm | `10.9.2` | Version des für Node 22.13.0 eingerichteten Paketanbieters; `packageManager` |
| Python | `3.12.3` | Legacy-Manifest `backend/toolchain/sqlcipher.json` im Referenzcommit |
| Rust / Cargo | `1.100.1` | `rust-toolchain.toml`, minimales Profil |
| rustfmt / Clippy | Komponenten von Rust `1.100.1` | gleiche Rust-Version; in `rust-toolchain.toml` festgelegt |
| Linux-Runner | Ubuntu 24.04, x86_64 | Legacy-Toolchain-Manifest |
| GCC | `13.3.0` | Linux-Toolchain des Referenzstands |
| Windows-Runner | Windows Server 2022, x64 | vorhandener Legacy-Buildpfad |
| Visual Studio | 2022 / Major 17 | vorhandener Legacy-Buildpfad und VS-Selektor |

Der Rust-Pin macht die Prüfung des aktuellen Tauri-Workspaces reproduzierbar.
`rustfmt` und `clippy` sind für Agenten- und Entwicklungsarbeiten verfügbar,
werden aber nicht als neuer Pflichtcheck für den vorhandenen, noch nicht
formatbereinigten Produktcode behauptet. Der Pin bestätigt weder die
vorgeschlagene Rust-Architektur noch eine spätere Produkttoolchain.

## Legacy-native Komponenten

Diese Pins gelten ausschließlich für den isolierten Testpfad:

| Komponente | Pin am Legacy-Commit `5b703d54cab68a9f6ce818089e83441fe1c48a2e` |
| --- | --- |
| SQLCipher | `4.17.0`, Commit `810db22f575ee7cf94ea96a3e91622b5fcece3dc` |
| SQLCipher-Python-Binding | `sqlcipher3 0.6.3` |
| SQLite-Einbettung | `3.53.3` |
| OpenSSL | `3.0.13`, Commit `85cf92f55d9e2ac5aacf92bedd33fb890b9f8b4c` |
| Python-Buildwerkzeuge | pip `24.0`, setuptools `80.9.0`, wheel `0.45.1` |

Das Legacy-Quellarchiv wird aus GitHub codeload am vollständigen Commit
bezogen und in `toolchain.json` mit SHA-256
`226df5abf4f107c8b90ed7d0970172f156328d9f00e395e61513c0dd03b6ecc5`
gepinnt. SQLCipher-, OpenSSL- und `sqlcipher3`-Quellarchive werden anschließend
erneut durch die Hashes im versionierten Legacy-Toolchain-Manifest geprüft.

## Plattformvoraussetzungen

Linux benötigt zusätzlich zu den Sprachwerkzeugen `gcc 13.3.0`, `make`, `perl`,
`tar`, `ldd` sowie die vom Ubuntu-Runner installierten Header `libreadline-dev`,
`tcl8.6-dev` und `zlib1g-dev`. Der Preflight installiert nichts; er meldet
fehlende Bestandteile mit Exit-Code `13`.

Windows benötigt PowerShell 7 (`pwsh`), `tar.exe`, `vswhere.exe`, Visual Studio 2022 mit
der Komponente `Microsoft.VisualStudio.Component.VC.Tools.x86.x64` sowie ein
passendes Windows SDK. Der Legacy-Build lädt Strawberry Perl nur in gepinnter
Version und mit dem im Legacy-Manifest festgelegten Hash herunter.

## Reproduzierbarkeit

- npm: ausschließlich `npm ci` und `package-lock.json`;
- Python: nur Hash-gesicherte Lockfiles in einer repositorylokalen venv;
- Legacy: vollständiger Commit-Pin und SHA-256-Prüfung vor Entpacken;
- Rust: `rust-toolchain.toml`, no dependencies im leeren Workspace;
- Build: keine globale Python-Installation, kein `sudo pip` und kein
  `--break-system-packages`;
- CI: vollständige Action-Commit-SHAs und `contents: read`.
