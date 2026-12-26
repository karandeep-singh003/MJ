// node tools/shot.mjs <url> <out.png> [w h dpr] [js to run before the shot] : one picture of a page in Firefox
import puppeteer from 'puppeteer-core';
const [,, url, out, w = '1920', h = '1080', dpr = '1', js = '', wait = '400'] = process.argv;
const br = await puppeteer.launch({ browser: 'firefox', executablePath: '/Applications/Firefox.app/Contents/MacOS/firefox', headless: true, defaultViewport: { width: +w, height: +h, deviceScaleFactor: +dpr } });
try { const pg = await br.newPage(); pg.on('console', (m) => /error|warn/.test(m.type()) && console.log(m.type(), m.text().slice(0, 400))); pg.on('pageerror', (e) => console.log('ERR', e.message)); await pg.goto(url, { waitUntil: 'load' }); await pg.evaluate(() => document.fonts.ready.then(() => 1)); if (js) console.log(await pg.evaluate(js)); await new Promise((r) => setTimeout(r, +wait)); await pg.screenshot({ path: out }); console.log('ok', out); } finally { await br.close(); }
