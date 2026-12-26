// Puts the four town previews on their sky colours in one picture: node tools/roofsheet.cjs out.png
const sharp = require('sharp'); const c = 'studio/check/roof-';
const bg = (f, col, w, h) => sharp({ create: { width: w, height: h, channels: 3, background: col } }).composite([{ input: f }]).png().toBuffer();
(async () => {
  const d = await bg(c + 'day-all.png', '#1E88E5', 1280, 550), n = await bg(c + 'night-all.png', '#150E38', 1280, 550);
  const dt = await sharp(await bg(c + 'day-tall-all.png', '#1E88E5', 702, 975)).resize({ height: 1100 }).png().toBuffer(), nt = await sharp(await bg(c + 'night-tall-all.png', '#150E38', 702, 975)).resize({ height: 1100 }).png().toBuffer();
  const w = (await sharp(dt).metadata()).width;
  await sharp({ create: { width: 1290 + w * 2 + 10, height: 1100, channels: 3, background: '#fff' } }).composite([{ input: d, left: 0, top: 0 }, { input: n, left: 0, top: 550 }, { input: dt, left: 1290, top: 0 }, { input: nt, left: 1300 + w, top: 0 }]).png().toFile(process.argv[2]);
})();
