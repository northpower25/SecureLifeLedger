import assert from "node:assert/strict";
import { promises as fs } from "node:fs";
import os from "node:os";
import path from "node:path";
import test from "node:test";
import { validateLinks } from "./validate-links.mjs";

async function withFixture(run) {
  const root = await fs.mkdtemp(path.join(os.tmpdir(), "sll-links-"));
  try {
    await fs.mkdir(path.join(root, "docs"));
    await fs.writeFile(
      path.join(root, "docs", "guide.md"),
      [
        "# [Einrichtung](https://example.invalid/setup)",
        "",
        "Zurück zur [Startseite](../README.md#securelifeledger).",
      ].join("\n"),
    );
    await run(root);
  } finally {
    await fs.rm(root, { recursive: true, force: true });
  }
}

test("validiert vorhandene Dateien, Verzeichnisse und Anker", async () => {
  await withFixture(async (root) => {
    await fs.writeFile(
      path.join(root, "README.md"),
      [
        "# SecureLifeLedger",
        "",
        "[Einrichtung](docs/guide.md#einrichtung)",
        "[Dokumentation](docs/)",
        "[Externer Bezug](https://example.invalid/guide)",
      ].join("\n"),
    );

    assert.deepEqual(await validateLinks(root), []);
  });
});

test("meldet fehlende Dateien und Anker", async () => {
  await withFixture(async (root) => {
    await fs.writeFile(
      path.join(root, "README.md"),
      [
        "# SecureLifeLedger",
        "",
        "[Fehlende Datei](docs/missing.md)",
        "[Fehlender Anker](docs/guide.md#unbekannt)",
      ].join("\n"),
    );

    const errors = await validateLinks(root);
    assert.equal(errors.length, 2);
    assert.match(errors[0], /Linkziel fehlt|fehlender Anker/);
    assert.match(errors[1], /Linkziel fehlt|fehlender Anker/);
  });
});

test("verhindert Links außerhalb des Repositorys", async () => {
  await withFixture(async (root) => {
    await fs.writeFile(
      path.join(root, "README.md"),
      "# SecureLifeLedger\n\n[Außerhalb](../outside.md)\n",
    );

    const errors = await validateLinks(root);
    assert.match(errors[0], /verlässt das Repository/);
  });
});

test("verhindert Symlinks außerhalb des Repositorys", async () => {
  await withFixture(async (root) => {
    const outside = path.join(os.tmpdir(), `sll-links-outside-${Date.now()}.md`);
    await fs.writeFile(outside, "# Outside\n");
    try {
      await fs.symlink(outside, path.join(root, "outside.md"));
      await fs.writeFile(
        path.join(root, "README.md"),
        "# SecureLifeLedger\n\n[Symlink](outside.md)\n",
      );

      const errors = await validateLinks(root);
      assert.match(errors[0], /Symlink verlässt das Repository/);
    } finally {
      await fs.rm(outside, { force: true });
    }
  });
});
