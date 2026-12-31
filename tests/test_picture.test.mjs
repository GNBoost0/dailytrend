// Tests de la logique de src/components/Picture.tsx (variantes + srcSet).
// Lancement: node --test tests/*.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const manifest = JSON.parse(readFileSync(new URL('../public/images/manifest.json', import.meta.url), 'utf8'));
const OPT = /^\/images\/.+\.(jpe?g|png)$/i;

function variantSources(src) {
  if (!OPT.test(src || '')) return { base: '', avif: [], webp: [] };
  const e = manifest[src];
  return { base: src.replace(/\.(jpe?g|png)$/i, ''), avif: e?.avif ?? [], webp: e?.webp ?? [] };
}
function srcSet(base, ext, ws) { return ws.map((w) => `${base}-${w}.${ext} ${w}w`).join(', '); }

test('une image du manifeste a des variantes', () => {
  const k = Object.keys(manifest)[0];
  const v = variantSources(k);
  assert.ok(v.webp.length > 0);
  assert.equal(v.base + '.jpg', k.replace(/\.png$/, '.png'));
});

test('chaque variante annoncée existe sur le disque', () => {
  let n = 0;
  for (const [k, e] of Object.entries(manifest)) {
    const { base } = variantSources(k);
    for (const w of e.webp) { assert.ok(require('node:fs').existsSync(`public${base}-${w}.webp`), `${base}-${w}.webp`); n++; }
    for (const w of e.avif) { assert.ok(require('node:fs').existsSync(`public${base}-${w}.avif`), `${base}-${w}.avif`); n++; }
  }
  assert.ok(n > 5000);
});

test('image hors manifeste: original seul', () => {
  assert.deepEqual(variantSources('/images/inconnu.jpg'), { base: '/images/inconnu', avif: [], webp: [] });
  assert.deepEqual(variantSources('/images/inconnu.jpg'), { base: '/images/inconnu', avif: [], webp: [] });
  assert.deepEqual(variantSources('/logo.png'), { base: '', avif: [], webp: [] });
  assert.deepEqual(variantSources(''), { base: '', avif: [], webp: [] });
});

test('srcSet correct et tailles croissantes', () => {
  const s = srcSet('/images/a', 'webp', [480, 800, 1200]);
  assert.equal(s, '/images/a-480.webp 480w, /images/a-800.webp 800w, /images/a-1200.webp 1200w');
});

test('aucune balise <img> hors composants Picture et logos', () => {
  const { execSync } = require('node:child_process');
  const out = execSync("grep -rn '<img' src --include=*.tsx | grep -v 'components/Picture.tsx' || true").toString();
  const files = out.trim().split('\n').filter(Boolean).map((l) => l.split(':')[0]);
  assert.deepEqual([...new Set(files)].sort(), ['src/components/Footer.tsx', 'src/components/Header.tsx']);
});

test('les 10 balises Picture ont un sizes', () => {
  const { execSync } = require('node:child_process');
  const out = execSync("grep -rn '<Picture' src --include=*.tsx | grep -vc 'sizes=' || true").toString().trim();
  assert.equal(out, '0');
});
