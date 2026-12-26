// node tools/loader.mjs <out.png> [w h] : pictures of the loader while it counts
import puppeteer from 'puppeteer-core'; import sharp from 'sharp'; const [,, out, w = '1905', h = '970'] = process.argv, W = +w, H = +h;
const br = await puppeteer.launch({ browser: 'firefox', executablePath: '/Applications/Firefox.app/Contents/MacOS/firefox', headless: true, defaultViewport: { width: W, height: H } });
try { const pg = await br.newPage(); await pg.goto('http://localhost:5200/', { waitUntil: 'domcontentloaded' }); const a = []; for (let i = 0; i < 4; i++) { a.push(await sharp(await pg.screenshot()).resize(Math.round(W / 2)).png().toBuffer()); await new Promise((r) => setTimeout(r, 250)); }
  const w2 = Math.round(W / 2), h2 = Math.round(H / 2); await sharp({ create: { width: 2 * w2 + 6, height: 2 * h2 + 6, channels: 3, background: '#888' } }).composite(a.map((input, i) => ({ input, left: (i % 2) * (w2 + 6), top: (i >> 1) * (h2 + 6) }))).png().toFile(out); } finally { await br.close(); }
