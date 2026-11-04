import { readdir, readFile, stat } from 'node:fs/promises';
import path from 'node:path';

const ROOT = path.resolve(import.meta.dirname, '..');
const DIRS = [path.join(ROOT, '.cursor', 'skills'), path.join(ROOT, '.cursor', 'rules')];
const EXT = new Set(['.md', '.mdc']);
const URL_RE = /https?:\/\/[^\s)\]>'"`]+/gi;

async function exists(dir) {
  try {
    await stat(dir);
    return true;
  } catch {
    return false;
  }
}

async function walk(dir) {
  if (!(await exists(dir))) return [];
  const entries = await readdir(dir, { withFileTypes: true });
  const files = [];
  for (const entry of entries) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) files.push(...(await walk(full)));
    else if (EXT.has(path.extname(entry.name))) files.push(full);
  }
  return files;
}

const findings = [];
for (const dir of DIRS) {
  for (const file of await walk(dir)) {
    const text = await readFile(file, 'utf8');
    const urls = [...new Set(text.match(URL_RE) ?? [])];
    if (urls.length) {
      findings.push({ file: path.relative(ROOT, file).replace(/\\/g, '/'), urls });
    }
  }
}

if (!findings.length) {
  console.log('Skill URL audit: no http(s) links in .cursor/skills or .cursor/rules.');
  process.exit(0);
}

console.log('Skill URL audit (informational — does not fail verify):\n');
for (const { file, urls } of findings) {
  console.log(`  ${file}`);
  for (const url of urls) console.log(`    ${url}`);
}
console.log('\nReview these links. A skill that points at a page you do not control can change after install.');
process.exit(0);
