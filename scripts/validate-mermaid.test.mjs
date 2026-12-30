import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import {
  extractMermaidBlocks,
  formatFailure,
  resolveMarkdownFiles,
  validateFile,
} from "./validate-mermaid.mjs";

const projectRoot = new URL("..", import.meta.url).pathname;

function withFixture(source, callback) {
  const directory = mkdtempSync(join(tmpdir(), "securelifeledger-mermaid-test-"));
  const file = join(directory, "fixture.md");
  writeFileSync(file, source);

  try {
    return callback(file, directory);
  } finally {
    rmSync(directory, { recursive: true, force: true });
  }
}

function requireValidRendering(source) {
  return withFixture(source, (file) => {
    const result = validateFile(file, { root: projectRoot });
    assert.deepEqual(result.failures, []);
    return result;
  });
}

test("ignoriert lokale Bootstrap-Artefakte bei der Dokumentensuche", () => {
  const directory = mkdtempSync(join(tmpdir(), "securelifeledger-mermaid-ignore-"));
  try {
    mkdirSync(join(directory, ".bootstrap"));
    writeFileSync(join(directory, "project.md"), "");
    writeFileSync(join(directory, ".bootstrap", "legacy.md"), "");
    assert.deepEqual(resolveMarkdownFiles([], directory), [join(directory, "project.md")]);
  } finally {
    rmSync(directory, { recursive: true, force: true });
  }
});

test("validiert ein gültiges Flowchart", () => {
  const result = requireValidRendering("```mermaid\nflowchart LR\n  A --> B\n```\n");
  assert.equal(result.diagrams, 1);
});

test("validiert ein gültiges Sequenzdiagramm", () => {
  const result = requireValidRendering(
    "```mermaid\nsequenceDiagram\n  Client->>Core: Anfrage\n  Core-->>Client: Antwort\n```\n",
  );
  assert.equal(result.diagrams, 1);
});

test("validiert ein gültiges Zustandsdiagramm", () => {
  const result = requireValidRendering(
    "```mermaid\nstateDiagram-v2\n  [*] --> Aktiv\n  Aktiv --> [*]\n```\n",
  );
  assert.equal(result.diagrams, 1);
});

test("erkennt fehlerhafte Mermaid-Syntax", () => {
  withFixture("```mermaid\nflowchart LR\n  A -->\n```\n", (file) => {
    const result = validateFile(file, { root: projectRoot });
    assert.equal(result.failures.length, 1);
  });
});

test("prüft mehrere Diagramme in einer Datei", () => {
  withFixture(
    [
      "```mermaid\nflowchart LR\n  A --> B\n```",
      "",
      "````mermaid\nsequenceDiagram\n  A->>B: Nachricht\n````",
      "",
    ].join("\n"),
    (file) => {
      const result = validateFile(file, { root: projectRoot });
      assert.equal(result.diagrams, 2);
      assert.deepEqual(result.failures, []);
      assert.deepEqual(extractMermaidBlocks(
        "```mermaid\nflowchart LR\n  A --> B\n```\n```mermaid\nflowchart LR\n  C --> D\n```\n",
      ).map(({ number }) => number), [1, 2]);
    },
  );
});

test("akzeptiert Dateien ohne Mermaid-Diagramme", () => {
  withFixture("# Titel\n\nNur Dokumentation.\n", (file) => {
    assert.deepEqual(validateFile(file, { root: projectRoot }), { diagrams: 0, failures: [] });
  });
});

test("ein defektes Diagramm lässt die Dateiprüfung scheitern", () => {
  withFixture(
    "```mermaid\nflowchart LR\n  A --> B\n```\n\n```mermaid\nflowchart LR\n  C -->\n```\n",
    (file) => {
      const result = validateFile(file, { root: projectRoot });
      assert.equal(result.diagrams, 2);
      assert.equal(result.failures.length, 1);
      assert.equal(result.failures[0].number, 2);
    },
  );
});

test("der CLI-Check endet mit Non-Zero und nennt die fehlerhafte Datei", () => {
  withFixture("```mermaid\nflowchart LR\n  A -->\n```\n", (file) => {
    const result = spawnSync(
      process.execPath,
      ["scripts/validate-mermaid.mjs", file],
      { cwd: projectRoot, encoding: "utf8" },
    );

    assert.notEqual(result.status, 0);
    assert.match(result.stderr, /fixture\.md:1: Mermaid-Diagramm 1 ist ungültig:/);
  });
});

test("Fehlerbericht nennt die betroffene Datei und Zeile", () => {
  withFixture("# Titel\n\n```mermaid\nflowchart LR\n  A -->\n```\n", (file, directory) => {
    const [failure] = validateFile(file, { root: projectRoot }).failures;
    const report = formatFailure(file, failure, directory);
    assert.match(report, /^fixture\.md:3: Mermaid-Diagramm 1 ist ungültig:/);
  });
});

test("ignoriert Mermaid-Syntax in ausdrücklich markierten Beispielen", () => {
  const source = [
    "````markdown",
    "```mermaid",
    "flowchart LR",
    "  A -->",
    "```",
    "````",
    "",
    "<!-- mermaid-example -->",
    "```mermaid",
    "flowchart LR",
    "  C -->",
    "```",
    "",
    "```mermaid-example",
    "flowchart LR",
    "  E -->",
    "```",
  ].join("\n");

  withFixture(source, (file) => {
    const result = validateFile(file, { root: projectRoot });
    assert.equal(result.diagrams, 0);
    assert.deepEqual(result.failures, []);
  });
});

test("findet eingerückte Mermaid-Fences und verschiedene Fence-Längen", () => {
  const source = [
    "- Dokumentation:",
    "  `````mermaid",
    "  flowchart LR",
    "    A --> B",
    "  `````",
  ].join("\n");

  assert.equal(extractMermaidBlocks(source).length, 1);
});
