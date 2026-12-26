// npm run type : writes public/fonts/mj-block.woff2 from tools/glyphs.mjs (needs python fonttools + brotli; see README)
import { writeFileSync } from 'fs'; import { execFileSync } from 'child_process'; import { glyph, natural, CHARS, GAP, SPACE, kern } from './glyphs.mjs';
const g = Object.fromEntries(CHARS.map((c) => [c, { w: natural(c), polys: glyph(c) }])); const pairs = []; for (const a of CHARS) for (const b of CHARS) { const k = kern(a, b); if (k) pairs.push([a, b, k]); }
writeFileSync(new URL('./.glyphs.json', import.meta.url), JSON.stringify({ g, pairs, GAP, SPACE })); execFileSync(process.env.PY ?? 'python3', [new URL('./build-type.py', import.meta.url).pathname], { stdio: 'inherit' });
