import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

const root = new URL("./", import.meta.url);

test("Oberfläche kennzeichnet den Build und zeigt keine Scheinintegration", async () => {
  const [html, script] = await Promise.all([
    readFile(new URL("index.html", root), "utf8"),
    readFile(new URL("status.js", root), "utf8"),
  ]);

  assert.match(html, /Development\/Test Build – Not for Production Use/);
  assert.match(html, /Keine produktiven Credentials oder Gesundheitsdaten/);
  assert.match(script, /invoke\("get_host_status"\)/);
  assert.match(script, /Hoststatus nicht verfügbar/);
});

test("Oberfläche rendert Inhalte nur als Text", async () => {
  const script = await readFile(new URL("status.js", import.meta.url), "utf8");

  assert.match(script, /textContent = component\.name/);
  assert.match(script, /textContent = component\.detail/);
  assert.doesNotMatch(script, /innerHTML/);
});
