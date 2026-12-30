import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import {
  chmodSync,
  existsSync,
  mkdtempSync,
  mkdirSync,
  readFileSync,
  rmSync,
  unlinkSync,
  writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";

const repository = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const preflight = join(repository, "scripts", "preflight.py");
const bootstrap = join(repository, "scripts", "bootstrap.py");
const legacy = join(repository, "scripts", "legacy_bootstrap.py");
const isWindows = process.platform === "win32";
const bootstrapTest = isWindows ? test.skip : test;
const pythonLookup = isWindows ? { status: 0, stdout: "python" } : spawnSync("python3", ["-c", "import sys; print(sys.executable)"], {
  encoding: "utf8",
});
assert.equal(pythonLookup.status, 0, pythonLookup.stderr);
const python = pythonLookup.stdout.trim();

function writeExecutable(path, body) {
  writeFileSync(path, `#!/bin/sh\n${body}\n`, { mode: 0o755 });
  chmodSync(path, 0o755);
}

function fixture() {
  const root = mkdtempSync(join(tmpdir(), "sll-preflight-"));
  const bin = join(root, "bin");
  mkdirSync(bin);
  for (const file of [
    ".nvmrc",
    ".node-version",
    "Cargo.toml",
    "Cargo.lock",
    "package.json",
    "package-lock.json",
    "rust-toolchain.toml",
    "toolchain.json",
  ]) {
    writeFileSync(join(root, file), "");
  }
  const config = {
    schema_version: 1,
    r0: {
      node: "22.13.0",
      npm: "10.9.2",
      python: "3.12.3",
      rust: "1.100.1",
    },
    legacy: {
      repository: "example/legacy",
      commit: "0123456789abcdef0123456789abcdef01234567",
      archive_url: "https://example.invalid/source.tar.gz",
      archive_sha256: "0".repeat(64),
      python: "3.12.3",
    },
    platforms: {
      linux: {
        architectures: [process.arch === "x64" ? "x86_64" : process.arch],
        native_commands: ["gcc"],
      },
    },
  };
  const configPath = join(root, "config.json");
  writeFileSync(configPath, `${JSON.stringify(config)}\n`);
  writeExecutable(join(bin, "node"), "echo v22.13.0");
  writeExecutable(
    join(bin, "npm"),
    'if [ "${1-}" = "--version" ]; then echo 10.9.2; exit 0; fi\nexit "${NPM_CI_EXIT_CODE:-0}"',
  );
  writeExecutable(join(bin, "python"), "echo Python 3.12.3");
  writeExecutable(join(bin, "rustc"), "echo rustc 1.100.1");
  writeExecutable(join(bin, "cargo"), "echo cargo 1.100.1");
  writeExecutable(join(bin, "gcc"), "exit 0");
  return {
    root,
    bin,
    config,
    configPath,
    env: { ...process.env, PATH: bin, PYTHONNOUSERSITE: "1" },
    cleanup() {
      rmSync(root, { recursive: true, force: true });
    },
  };
}

function runPreflight(context, extra = []) {
  return spawnSync(
    python,
    [
      preflight,
      "--root",
      context.root,
      "--toolchain-file",
      context.configPath,
      ...extra,
    ],
    { env: context.env, encoding: "utf8" },
  );
}

test("Windows-Legacy-Build verwendet PowerShell 7 und propagiert Fehler", () => {
  const script = `
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, ${JSON.stringify(join(repository, "scripts"))})
import legacy_bootstrap as legacy
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    venv = root / "venv"
    calls = []
    def run(command, cwd, label, env):
        calls.append(command)
    with patch.object(legacy.sys, "platform", "win32"), \\
         patch.object(legacy, "run", side_effect=run), \\
         patch.object(legacy.subprocess, "run") as process:
        process.return_value.stdout = str(venv)
        legacy.install_locked_environment(root / "python", root, venv, {})
        assert calls[1][0] == "pwsh", calls[1]
        assert calls[1][-1] == str(root / "backend/scripts/build_sqlcipher_windows.ps1")
    def fail_build(command, cwd, label, env):
        if command[0] == "pwsh":
            raise subprocess.CalledProcessError(1, command)
    with patch.object(legacy.sys, "platform", "win32"), \\
         patch.object(legacy, "run", side_effect=fail_build):
        try:
            legacy.install_locked_environment(root / "python", root, venv, {})
        except subprocess.CalledProcessError:
            pass
        else:
            raise AssertionError("Windows-Buildfehler wurde nicht propagiert")
`;
  const result = spawnSync(python, ["-c", script], { encoding: "utf8" });
  assert.equal(result.status, 0, result.stderr);
  const toolchain = JSON.parse(readFileSync(join(repository, "toolchain.json"), "utf8"));
  assert.ok(toolchain.platforms.windows.native_commands.includes("pwsh"));
});

test("SQLCipher-Smoke-Test verwendet den isolierten Loader und Falschschlüssel", () => {
  const script = `
import sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, ${JSON.stringify(join(repository, "scripts"))})
import legacy_bootstrap as legacy
with patch.object(legacy, "run") as run:
    legacy.verify_sqlcipher(Path("python"), Path("legacy"), {"PATH": "isolated"})
commands = [call.args[0] for call in run.call_args_list]
assert commands[0][-1] == "legacy/backend/scripts/sqlcipher_preflight.py"
smoke = commands[1][-1]
assert "import sqlite3" in smoke
assert "from lifeledger.sqlcipher_driver import sqlite as dbapi2" in smoke
assert "from sqlcipher3 import dbapi2" not in smoke
assert "wrong_key" in smoke
`;
  const result = spawnSync(python, ["-c", script], { encoding: "utf8" });
  assert.equal(result.status, 0, result.stderr);
});

test("Identity-Matrix bindet alle Pflichtfälle und erzeugt reproduzierbare Zustände", () => {
  const script = `
import tempfile
import sys
from pathlib import Path
sys.path.insert(0, ${JSON.stringify(join(repository, "scripts"))})
import legacy_bootstrap as legacy
manifest = legacy.load_identity_manifest()
assert manifest["legacy_commit"] == "5b703d54cab68a9f6ce818089e83441fe1c48a2e"
assert len(manifest["cases"]) == 17
assert len(manifest["pytest_selections"]) > 10
with tempfile.TemporaryDirectory() as directory:
    junit = Path(directory) / "tests.xml"
    junit.write_text("""
<testsuites>
  <testsuite name="pytest">
    <testcase classname="tests.test_identity_store"
              name="test_totp_state_is_independent_and_replay_protected"/>
    <testcase classname="tests.test_windows_key_wrapper"
              name="test_windows_wrapper_roundtrip_and_context_integrity">
      <skipped message="Requires Windows DPAPI"/>
    </testcase>
  </testsuite>
</testsuites>
""", encoding="utf-8")
    report = legacy.identity_matrix_report(
        manifest, junit, "linux", manifest["legacy_commit"]
    )
by_id = {case["id"]: case for case in report["cases"]}
assert by_id["TOTP-001"]["status"] == "PASS"
assert by_id["DPAPI-001"]["status"] == "SKIP"
assert by_id["AUTH-004"]["status"] == "NOT_IMPLEMENTED"
assert by_id["HELLO-001"]["status"] == "NOT_RUN"
`;
  const result = spawnSync(python, ["-c", script], { encoding: "utf8" });
  assert.equal(result.status, 0, result.stderr);
});

test("Nostr-/Lifecycle-Matrix bindet alle SYNC- und DEV-Fälle", () => {
  const script = `
import sys
sys.path.insert(0, ${JSON.stringify(join(repository, "scripts"))})
import legacy_bootstrap as legacy
manifest = legacy.load_nostr_manifest()
ids = {case["id"] for case in manifest["cases"]}
assert ids == {*(f"SYNC-{number:03d}" for number in range(1, 9)),
               *(f"DEV-{number:03d}" for number in range(1, 9))}
assert manifest["pytest_selections"] == ["backend/tests/test_nostr_sync.py"]
`;
  const result = spawnSync(python, ["-c", script], { encoding: "utf8" });
  assert.equal(result.status, 0, result.stderr);
});

test("Nostr-Report kennzeichnet unsichere Altsemantik als FAIL", () => {
  const script = `
import sys
import tempfile
from pathlib import Path
sys.path.insert(0, ${JSON.stringify(join(repository, "scripts"))})
import legacy_bootstrap as legacy
manifest = legacy.load_nostr_manifest()
with tempfile.TemporaryDirectory() as directory:
    junit = Path(directory) / "tests.xml"
    junit.write_text("""
<testsuites><testsuite>
  <testcase classname="tests.test_nostr_sync"
    name="test_unknown_lifeledger_transport_kind_is_ignored_not_rejected"/>
</testsuite></testsuites>
""", encoding="utf-8")
    report = legacy.nostr_matrix_report(
        manifest, junit, "linux", manifest["legacy_commit"]
    )
by_id = {case["id"]: case for case in report["cases"]}
assert by_id["SYNC-008"]["status"] == "FAIL"
assert by_id["SYNC-006"]["status"] == "NOT_RUN"
`;
  const result = spawnSync(python, ["-c", script], { encoding: "utf8" });
  assert.equal(result.status, 0, result.stderr);
});

test("fehlender Windows-DLL-Ladepfad beendet den Funktionsnachweis", () => {
  const script = `
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, ${JSON.stringify(join(repository, "scripts"))})
import legacy_bootstrap as legacy
def fail_on_smoke(command, cwd, label, env):
    if label == "SQLCipher-Funktionsnachweis":
        raise subprocess.CalledProcessError(1, command)
with patch.object(legacy, "run", side_effect=fail_on_smoke):
    try:
        legacy.verify_sqlcipher(Path("python"), Path("legacy"), {})
    except subprocess.CalledProcessError:
        pass
    else:
        raise AssertionError("fehlender DLL-Ladepfad wurde nicht propagiert")
`;
  const result = spawnSync(python, ["-c", script], { encoding: "utf8" });
  assert.equal(result.status, 0, result.stderr);
});

bootstrapTest("Preflight akzeptiert die exakt gepinnte Toolchain", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  const result = runPreflight(context);
  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stdout, /PREFLIGHT: PASS/);
});

bootstrapTest("falsche Node-Major-Version liefert einen Nicht-Null-Exit-Code", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  writeExecutable(join(context.bin, "node"), "echo v26.13.1");
  const result = runPreflight(context);
  assert.equal(result.status, 10);
  assert.match(result.stderr, /Node\.js 22\.13\.0 ist erforderlich/);
});

bootstrapTest("fehlendes Python wird fail-closed abgelehnt", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  unlinkSync(join(context.bin, "python"));
  const result = runPreflight(context);
  assert.equal(result.status, 10);
  assert.match(result.stderr, /Pflichtwerkzeug fehlt: python/);
});

bootstrapTest("nicht unterstützte Python-Version wird abgelehnt", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  writeExecutable(join(context.bin, "python"), "echo Python 3.11.9");
  const result = runPreflight(context);
  assert.equal(result.status, 10);
  assert.match(result.stderr, /Python 3\.12\.3 ist erforderlich/);
});

bootstrapTest("fehlendes Lockfile blockiert den Bootstrap", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  unlinkSync(join(context.root, "package-lock.json"));
  const result = runPreflight(context);
  assert.equal(result.status, 11);
  assert.match(result.stderr, /package-lock\.json/);
});

bootstrapTest("fehlende native Build-Abhängigkeit blockiert den Legacy-Pfad", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  unlinkSync(join(context.bin, "gcc"));
  const result = runPreflight(context, ["--mode", "legacy"]);
  assert.equal(result.status, 13);
  assert.match(result.stderr, /Native Build-Abhängigkeit fehlt: gcc/);
});

bootstrapTest("fehlgeschlagener Wiederholungslauf verwirft alte PASS-Artefakte", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  const work = join(context.root, "legacy-work");
  const source = join(work, "source");
  mkdirSync(source, { recursive: true });
  writeFileSync(join(work, "legacy-summary.json"), '{"status":"PASS"}\n');
  writeFileSync(join(work, "legacy-tests.xml"), "<testsuite tests=\"1\"/>\n");
  unlinkSync(join(context.bin, "gcc"));
  const result = spawnSync(
    python,
    [
      legacy,
      "--toolchain-file",
      context.configPath,
      "--work-dir",
      work,
    ],
    { env: context.env, encoding: "utf8" },
  );
  assert.equal(result.status, 13);
  assert.equal(existsSync(join(work, "legacy-summary.json")), false);
  assert.equal(existsSync(join(work, "legacy-tests.xml")), false);
  assert.equal(existsSync(source), false);
});

bootstrapTest("ungültige Toolchain verwirft alte PASS-Artefakte", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  const work = join(context.root, "legacy-work");
  mkdirSync(work);
  writeFileSync(join(work, "legacy-summary.json"), '{"status":"PASS"}\n');
  writeFileSync(join(work, "legacy-tests.xml"), "<testsuite tests=\"1\"/>\n");
  writeFileSync(context.configPath, '{"schema_version":999}\n');
  const result = spawnSync(
    python,
    [
      legacy,
      "--toolchain-file",
      context.configPath,
      "--work-dir",
      work,
    ],
    { env: context.env, encoding: "utf8" },
  );
  assert.equal(result.status, 11);
  assert.equal(existsSync(join(work, "legacy-summary.json")), false);
  assert.equal(existsSync(join(work, "legacy-tests.xml")), false);
});

bootstrapTest("manipulierter Legacy-Archiv-Hash wird abgelehnt", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  const archive = join(context.root, "source.tar.gz");
  writeFileSync(archive, "manipuliert");
  const result = spawnSync(
    python,
    [
      legacy,
      "--toolchain-file",
      context.configPath,
      "--verify-archive",
      archive,
    ],
    { env: context.env, encoding: "utf8" },
  );
  assert.equal(result.status, 21);
  assert.match(result.stderr, /verletzt den gepinnten SHA-256-Wert/);
});

bootstrapTest("fehlendes SQLCipher-Binding wird nicht übersprungen", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  const venv = join(context.root, "empty-venv");
  const created = spawnSync(python, ["-m", "venv", venv], { encoding: "utf8" });
  assert.equal(created.status, 0, created.stderr);
  const emptyPython = join(venv, "bin", "python");
  assert.equal(existsSync(emptyPython), true);
  const result = spawnSync(
    emptyPython,
    [legacy, "--toolchain-file", context.configPath, "--verify-sqlcipher-only"],
    { env: context.env, encoding: "utf8" },
  );
  assert.notEqual(result.status, 0);
  assert.match(result.stderr, /lifeledger|sqlcipher3|No module named/);
});

test("Only-Preflight verwendet den vollständigen Legacy-Preflight", () => {
  const script = `
import sys
from unittest.mock import patch
sys.path.insert(0, ${JSON.stringify(join(repository, "scripts"))})
import legacy_bootstrap as legacy
with patch.object(legacy.sys, "executable", "python"), \\
     patch.object(legacy, "load_toolchain", return_value={"legacy": {"archive_sha256": "0" * 64}}), \\
     patch.object(legacy.subprocess, "run") as run:
    assert legacy.main(["--toolchain-file", "toolchain.json", "--verify-sqlcipher-only"]) == 0
probe = run.call_args.args[0][-1]
assert "from lifeledger.sqlcipher_preflight import run_preflight" in probe
assert "run_preflight()" in probe
assert "from sqlcipher3 import dbapi2" not in probe
`;
  const result = spawnSync(python, ["-c", script], { encoding: "utf8" });
  assert.equal(result.status, 0, result.stderr);
});

bootstrapTest("fehlgeschlagene Dependency-Installation beendet den Bootstrap sichtbar", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  context.env = { ...context.env, NPM_CI_EXIT_CODE: "47" };
  const result = spawnSync(python, [bootstrap], {
    env: context.env,
    encoding: "utf8",
  });
  assert.equal(result.status, 47, `${result.stdout}\n${result.stderr}`);
  assert.match(result.stderr, /BOOTSTRAP: FEHLER \[47\]/);
});
