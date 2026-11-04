import { readdir, readFile, stat } from 'node:fs/promises';
import path from 'node:path';

const ROOT = path.resolve(import.meta.dirname, '..');
const CONTENT = path.join(ROOT, 'src', 'content');
const PUBLIC = path.join(ROOT, 'public');

async function exists(dir) {
  try {
    await stat(dir);
    return true;
  } catch {
    return false;
  }
}

async function walk(dir, ext) {
  if (!(await exists(dir))) return [];
  const entries = await readdir(dir, { withFileTypes: true });
  const files = [];
  for (const entry of entries) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) files.push(...(await walk(full, ext)));
    else if (entry.name.endsWith(ext)) files.push(full);
  }
  return files;
}

function checkMarkdown(text) {
  const issues = [];
  // Raw HTML tags that can execute or embed content in markdown.
  for (const match of text.matchAll(/<\/?(script|iframe|object)\b[^>]*>/gi)) {
    issues.push(`raw <${match[1].toLowerCase()}> tag`);
  }
  // Inline event handlers in any raw HTML attribute.
  for (const match of text.matchAll(/\bon([a-z]+)\s*=/gi)) {
    issues.push(`inline on${match[1].toLowerCase()} handler`);
  }
  return issues;
}

function checkSvg(text) {
  const issues = [];
  if (/<script[\s>]/i.test(text)) issues.push('contains <script>');
  for (const match of text.matchAll(/\bon([a-z]+)\s*=/gi)) {
    issues.push(`inline on${match[1].toLowerCase()} handler`);
  }
  return issues;
}

const failures = [];

for (const file of await walk(CONTENT, '.md')) {
  const text = await readFile(file, 'utf8');
  const rel = path.relative(ROOT, file).replace(/\\/g, '/');
  for (const issue of checkMarkdown(text)) {
    failures.push(`${rel}: ${issue}`);
  }
}

for (const file of await walk(PUBLIC, '.svg')) {
  const text = await readFile(file, 'utf8');
  const rel = path.relative(ROOT, file).replace(/\\/g, '/');
  for (const issue of checkSvg(text)) {
    failures.push(`${rel}: ${issue}`);
  }
}

if (failures.length) {
  console.error('Markup audit failed. Remove executable markup from content and SVGs:\n');
  for (const failure of failures) console.error(`- ${failure}`);
  process.exit(1);
}

console.log('Markup audit passed.');
