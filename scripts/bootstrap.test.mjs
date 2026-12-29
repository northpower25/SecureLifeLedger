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
const pythonLookup = spawnSync("python3", ["-c", "import sys; print(sys.executable)"], {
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

test("Preflight akzeptiert die exakt gepinnte Toolchain", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  const result = runPreflight(context);
  assert.equal(result.status, 0, result.stderr);
  assert.match(result.stdout, /PREFLIGHT: PASS/);
});

test("falsche Node-Major-Version liefert einen Nicht-Null-Exit-Code", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  writeExecutable(join(context.bin, "node"), "echo v26.13.1");
  const result = runPreflight(context);
  assert.equal(result.status, 10);
  assert.match(result.stderr, /Node\.js 22\.13\.0 ist erforderlich/);
});

test("fehlendes Python wird fail-closed abgelehnt", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  unlinkSync(join(context.bin, "python"));
  const result = runPreflight(context);
  assert.equal(result.status, 10);
  assert.match(result.stderr, /Pflichtwerkzeug fehlt: python/);
});

test("nicht unterstützte Python-Version wird abgelehnt", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  writeExecutable(join(context.bin, "python"), "echo Python 3.11.9");
  const result = runPreflight(context);
  assert.equal(result.status, 10);
  assert.match(result.stderr, /Python 3\.12\.3 ist erforderlich/);
});

test("fehlendes Lockfile blockiert den Bootstrap", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  unlinkSync(join(context.root, "package-lock.json"));
  const result = runPreflight(context);
  assert.equal(result.status, 11);
  assert.match(result.stderr, /package-lock\.json/);
});

test("fehlende native Build-Abhängigkeit blockiert den Legacy-Pfad", (t) => {
  const context = fixture();
  t.after(context.cleanup);
  unlinkSync(join(context.bin, "gcc"));
  const result = runPreflight(context, ["--mode", "legacy"]);
  assert.equal(result.status, 13);
  assert.match(result.stderr, /Native Build-Abhängigkeit fehlt: gcc/);
});

test("manipulierter Legacy-Archiv-Hash wird abgelehnt", (t) => {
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

test("fehlendes SQLCipher-Binding wird nicht übersprungen", (t) => {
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
  assert.match(result.stderr, /sqlcipher3|No module named/);
});

test("fehlgeschlagene Dependency-Installation beendet den Bootstrap sichtbar", (t) => {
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
