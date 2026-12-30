#!/usr/bin/env node

import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, readdirSync, rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { basename, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import MarkdownIt from "markdown-it";

const ignoredDirectories = new Set([".git", ".bootstrap", "node_modules", "dist", "target"]);
const exampleMarkers = new Set(["beispiel", "example", "sample", "skip-validation"]);

function isExampleFence(info, precedingLines) {
  const normalizedInfo = info.trim().toLowerCase();
  const [language, ...attributes] = normalizedInfo.split(/\s+/);

  if (language === "mermaid-example" || attributes.some((value) => exampleMarkers.has(value))) {
    return true;
  }

  return precedingLines.some((line) =>
    /<!--\s*mermaid[- ](?:example|beispiel)\s*-->/i.test(line),
  );
}

export function extractMermaidBlocks(markdown) {
  const parser = new MarkdownIt({ html: true });
  const tokens = parser.parse(markdown, {});
  const lines = markdown.split(/\r?\n/);
  let diagramNumber = 0;

  return tokens.flatMap((token) => {
    if (token.type !== "fence" || !token.map || !Array.isArray(token.map)) {
      return [];
    }

    const [infoLanguage] = token.info.trim().toLowerCase().split(/\s+/);
    if (infoLanguage !== "mermaid" && infoLanguage !== "mermaid-example") {
      return [];
    }

    const startLine = token.map[0];
    const precedingLines = lines.slice(Math.max(0, startLine - 3), startLine);
    if (isExampleFence(token.info, precedingLines)) {
      return [];
    }

    diagramNumber += 1;
    return [{
      content: token.content,
      line: startLine + 1,
      number: diagramNumber,
    }];
  });
}

function collectMarkdownFiles(path) {
  const stats = statSync(path);
  if (stats.isFile()) {
    return path.endsWith(".md") ? [path] : [];
  }

  return readdirSync(path, { withFileTypes: true }).flatMap((entry) => {
    if (entry.isDirectory() && ignoredDirectories.has(entry.name)) {
      return [];
    }

    return collectMarkdownFiles(join(path, entry.name));
  });
}

export function resolveMarkdownFiles(paths, root = process.cwd()) {
  const absoluteRoot = resolve(root);
  const requestedPaths = paths.length > 0 ? paths : [absoluteRoot];

  return [...new Set(requestedPaths.flatMap((path) =>
    collectMarkdownFiles(resolve(absoluteRoot, path)),
  ))].sort();
}

function createPuppeteerConfig(directory) {
  const runsAsRoot = typeof process.getuid === "function" && process.getuid() === 0;
  const needsLinuxCiWorkaround =
    process.platform === "linux" && (runsAsRoot || process.env.CI === "true");

  if (!needsLinuxCiWorkaround) {
    return null;
  }

  // Ephemeral GitHub-Runner und Root-Container stellen keine Chromium-Nutzersandbox bereit.
  const configPath = join(directory, "puppeteer-config.json");
  writeFileSync(configPath, JSON.stringify({ args: ["--no-sandbox", "--disable-setuid-sandbox"] }));
  return configPath;
}

export function validateFile(filePath, options = {}) {
  const root = options.root ? resolve(options.root) : process.cwd();
  const renderer = options.renderer ?? resolve(root, "node_modules/.bin/mmdc");
  const markdown = readFileSync(filePath, "utf8");
  const diagrams = extractMermaidBlocks(markdown);
  const failures = [];

  for (const diagram of diagrams) {
    const temporaryDirectory = mkdtempSync(join(tmpdir(), "securelifeledger-mermaid-"));
    const inputPath = join(temporaryDirectory, "diagram.mmd");
    const outputPath = join(temporaryDirectory, "diagram.svg");
    const puppeteerConfig = createPuppeteerConfig(temporaryDirectory);

    try {
      writeFileSync(inputPath, diagram.content);
      const args = ["--input", inputPath, "--output", outputPath, "--quiet"];
      if (puppeteerConfig) {
        args.push("--puppeteerConfigFile", puppeteerConfig);
      }

      const result = spawnSync(renderer, args, {
        encoding: "utf8",
        timeout: options.timeoutMs ?? 120_000,
      });

      if (result.error || result.status !== 0) {
        const detail = (result.error?.message ?? `${result.stderr}\n${result.stdout}`)
          .trim()
          .replace(/\n+/g, "\n");
        failures.push({
          detail: detail || "Mermaid-Renderer ist ohne Fehlermeldung fehlgeschlagen.",
          line: diagram.line,
          number: diagram.number,
        });
      } else if (!statSync(outputPath, { throwIfNoEntry: false })?.isFile()) {
        failures.push({
          detail: "Mermaid-Renderer hat keine SVG-Ausgabe erzeugt.",
          line: diagram.line,
          number: diagram.number,
        });
      }
    } finally {
      rmSync(temporaryDirectory, { recursive: true, force: true });
    }
  }

  return { diagrams: diagrams.length, failures };
}

export function formatFailure(filePath, failure, root = process.cwd()) {
  const displayPath = relative(root, filePath) || basename(filePath);
  return `${displayPath}:${failure.line}: Mermaid-Diagramm ${failure.number} ist ungültig:\n${failure.detail}`;
}

function main() {
  const root = process.cwd();
  const files = resolveMarkdownFiles(process.argv.slice(2), root);
  let diagramCount = 0;
  let failureCount = 0;

  for (const file of files) {
    const result = validateFile(file, { root });
    diagramCount += result.diagrams;

    for (const failure of result.failures) {
      console.error(formatFailure(file, failure, root));
      failureCount += 1;
    }
  }

  if (failureCount > 0) {
    console.error(`\nMermaid-Validierung fehlgeschlagen: ${failureCount} von ${diagramCount} Diagrammen.`);
    process.exitCode = 1;
    return;
  }

  console.log(
    `Mermaid-Validierung erfolgreich: ${diagramCount} Diagramm(e) in ${files.length} Markdown-Datei(en).`,
  );
}

if (resolve(process.argv[1] ?? "") === fileURLToPath(import.meta.url)) {
  main();
}
