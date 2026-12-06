#!/usr/bin/env node
// Every shopify.app*.toml in the repo root must declare identical [metaobjects.*]
// tables. Hand-synced TOMLs drift; a field missing from one app's definition
// makes saves fail there with userErrors.
// Usage: node check-toml-sync.mjs [repo-root]   (exit 1 on any difference)
import { readFileSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";

const root = resolve(process.argv[2] ?? process.cwd());
const tomls = readdirSync(root).filter((f) => /^shopify\.app(\..+)?\.toml$/.test(f)).sort();
if (tomls.length < 2) {
  console.log(`only ${tomls.length} app TOML(s) in ${root}; nothing to compare`);
  process.exit(0);
}

function metaobjectTables(text) {
  const tables = new Map();
  let current = null;
  for (const raw of text.split("\n")) {
    const line = raw.replace(/\s+#.*$/, "").replace(/^#.*$/, "").trim();
    if (!line) continue;
    const header = line.match(/^\[([^\]]+)\]$/);
    if (header) {
      current = header[1].startsWith("metaobjects.") ? header[1] : null;
      if (current) tables.set(current, new Map());
      continue;
    }
    if (!current) continue;
    const kv = line.match(/^([A-Za-z0-9_.-]+)\s*=\s*(.+)$/);
    if (kv) tables.get(current).set(kv[1], kv[2].trim());
  }
  return tables;
}

const parsed = tomls.map((f) => [f, metaobjectTables(readFileSync(join(root, f), "utf8"))]);
const [baseName, base] = parsed[0];
const problems = [];
for (const [name, tables] of parsed.slice(1)) {
  for (const t of new Set([...base.keys(), ...tables.keys()])) {
    const a = base.get(t), b = tables.get(t);
    if (!a) { problems.push(`${name}: extra table [${t}] (not in ${baseName})`); continue; }
    if (!b) { problems.push(`${name}: missing table [${t}] (in ${baseName})`); continue; }
    for (const k of new Set([...a.keys(), ...b.keys()])) {
      if (a.get(k) !== b.get(k)) {
        problems.push(`${name}: [${t}] ${k} = ${b.get(k) ?? "<missing>"}  (${baseName}: ${a.get(k) ?? "<missing>"})`);
      }
    }
  }
}
if (problems.length) {
  console.error(`metaobject definitions differ across app TOMLs:\n  ` + problems.join("\n  "));
  process.exit(1);
}
const count = base.size;
console.log(`${tomls.length} app TOMLs, ${count} metaobject tables, all identical`);
