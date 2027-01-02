#!/usr/bin/env node

import { promises as fs } from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import MarkdownIt from "markdown-it";

const markdown = new MarkdownIt({ html: true, linkify: false });
const ignoredDirectories = new Set([
  ".bootstrap",
  ".git",
  "dist",
  "node_modules",
  "target",
]);

function slugify(value) {
  return value
    .normalize("NFKC")
    .trim()
    .toLocaleLowerCase("de")
    .replace(/[^\p{Letter}\p{Number}\s_-]/gu, "")
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-");
}

async function listMarkdownFiles(directory, root) {
  const files = [];
  for (const entry of await fs.readdir(directory, { withFileTypes: true })) {
    if (entry.isDirectory() && ignoredDirectories.has(entry.name)) continue;
    const entryPath = path.join(directory, entry.name);
    if (entry.isDirectory()) {
      files.push(...(await listMarkdownFiles(entryPath, root)));
    } else if (entry.isFile() && entry.name.endsWith(".md")) {
      files.push(entryPath);
    }
  }
  return files;
}

function hrefsFromMarkdown(source) {
  const hrefs = [];
  for (const token of markdown.parse(source, {})) {
    if (token.type !== "inline" || !token.children) continue;
    for (const child of token.children) {
      if (child.type !== "link_open" && child.type !== "image") continue;
      const href = child.attrGet(child.type === "image" ? "src" : "href");
      if (href) hrefs.push(href);
    }
  }
  return hrefs;
}

function anchorsFromMarkdown(source) {
  const tokens = markdown.parse(source, {});
  const anchors = new Set();
  const occurrences = new Map();

  for (let index = 0; index < tokens.length; index += 1) {
    if (tokens[index].type !== "heading_open" || tokens[index + 1]?.type !== "inline") {
      continue;
    }
    const inlineText = tokens[index + 1].children
      ?.map((child) => {
        if (child.type === "text" || child.type === "code_inline") {
          return child.content;
        }
        if (child.type === "softbreak" || child.type === "hardbreak") return " ";
        if (child.type === "image") return child.content;
        return "";
      })
      .join("") ?? tokens[index + 1].content;
    const base = slugify(inlineText);
    const occurrence = occurrences.get(base) ?? 0;
    occurrences.set(base, occurrence + 1);
    anchors.add(occurrence === 0 ? base : `${base}-${occurrence}`);
  }

  return anchors;
}

function splitHref(href) {
  const hashIndex = href.indexOf("#");
  const target = hashIndex === -1 ? href : href.slice(0, hashIndex);
  const fragment = hashIndex === -1 ? "" : href.slice(hashIndex + 1);
  const queryIndex = target.indexOf("?");
  return {
    pathname: queryIndex === -1 ? target : target.slice(0, queryIndex),
    fragment,
  };
}

function decodePath(value) {
  try {
    return decodeURIComponent(value);
  } catch {
    return null;
  }
}

function isOutside(root, target) {
  const relative = path.relative(root, target);
  return relative === ".." || relative.startsWith(`..${path.sep}`) || path.isAbsolute(relative);
}

async function validateFile(root, filePath) {
  const errors = [];
  const source = await fs.readFile(filePath, "utf8");

  for (const href of hrefsFromMarkdown(source)) {
    if (
      href.startsWith("#") ||
      /^(?:https?:|mailto:|tel:|data:|javascript:)/iu.test(href)
    ) {
      const fragment = href.startsWith("#") ? href.slice(1) : "";
      if (!fragment) continue;
      const anchor = decodePath(fragment);
      if (!anchor || !anchorsFromMarkdown(source).has(anchor)) {
        errors.push(
          `${path.relative(root, filePath)}: fehlender interner Anker "${fragment}"`,
        );
      }
      continue;
    }

    const { pathname, fragment } = splitHref(href);
    const decodedPath = decodePath(pathname);
    if (decodedPath === null) {
      errors.push(`${path.relative(root, filePath)}: ungültige Pfadkodierung in "${href}"`);
      continue;
    }
    if (!decodedPath) {
      errors.push(`${path.relative(root, filePath)}: ungültiges Linkziel "${href}"`);
      continue;
    }

    const target = decodedPath.startsWith("/")
      ? path.resolve(root, `.${decodedPath}`)
      : path.resolve(path.dirname(filePath), decodedPath);
    if (isOutside(root, target)) {
      errors.push(
        `${path.relative(root, filePath)}: Link verlässt das Repository: "${href}"`,
      );
      continue;
    }

    let targetStat;
    let realTarget;
    try {
      targetStat = await fs.stat(target);
      realTarget = await fs.realpath(target);
    } catch {
      errors.push(
        `${path.relative(root, filePath)}: Linkziel fehlt: "${decodedPath}"`,
      );
      continue;
    }

    if (isOutside(root, realTarget)) {
      errors.push(
        `${path.relative(root, filePath)}: Symlink verlässt das Repository: "${href}"`,
      );
      continue;
    }

    if (!fragment || !targetStat.isFile() || !target.endsWith(".md")) continue;
    const decodedFragment = decodePath(fragment);
    const targetSource = await fs.readFile(target, "utf8");
    if (!decodedFragment || !anchorsFromMarkdown(targetSource).has(decodedFragment)) {
      errors.push(
        `${path.relative(root, filePath)}: fehlender Anker "${fragment}" in "${decodedPath}"`,
      );
    }
  }

  return errors;
}

export async function validateLinks(root = process.cwd(), files = null) {
  const resolvedRoot = await fs.realpath(path.resolve(root));
  const markdownFiles =
    files === null
      ? await listMarkdownFiles(resolvedRoot, resolvedRoot)
      : files.map((file) => path.resolve(resolvedRoot, file));
  const errors = (
    await Promise.all(
      markdownFiles.map((file) => validateFile(resolvedRoot, file)),
    )
  ).flat();
  return errors.sort();
}

async function main() {
  const errors = await validateLinks(process.argv[2] ?? process.cwd());
  if (errors.length > 0) {
    for (const error of errors) console.error(`LINKS: FEHLER: ${error}`);
    process.exitCode = 1;
    return;
  }
  console.log("LINKS: PASS");
}

const isMain =
  process.argv[1] &&
  import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href;
if (isMain) {
  await main();
}
