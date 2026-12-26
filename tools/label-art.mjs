// The printed wrap of a 250 ml can, in millimetres: 175.9 round, 120 tall. Front in the middle, small print on the back.
import { wordPath } from './glyphs.mjs'; import { logo, LOGO_W, LOGO_TOP } from './logo.mjs'; import { kiteArt } from '../src/kites.js'; import { PACK, NUTRITION, ingredients } from '../src/data.js';
export const LW = 175.93, LH = 120; const cx = LW / 2, KY = 50.5, KR = 36; // kite centre and half diagonal
const T = (x, y, s, t, o = '') => `<text x="${x}" y="${y}" font-size="${s}" ${o}>${t}</text>`;
const wrap = (t, n) => { const out = []; let l = ''; for (const w of t.split(' ')) { if ((l + ' ' + w).length > n) { out.push(l); l = w; } else l = l ? l + ' ' + w : w; } return [...out, l]; };
const lines = (x, y, s, lh, arr, o) => arr.map((t, i) => T(x, y + i * lh, s, t, o)).join('');
const veg = (x, y, s = 6) => `<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="#fff"/><rect x="${x + .45}" y="${y + .45}" width="${s - .9}" height="${s - .9}" fill="none" stroke="#0B8A2E" stroke-width=".7"/><circle cx="${x + s / 2}" cy="${y + s / 2}" r="${s * .27}" fill="#0B8A2E"/>`;
const vword = (t, side, len, size, fill) => { const p = wordPath(t.toUpperCase(), { length: len, size }); return `<path fill="${fill}" fill-rule="evenodd" d="${p.d}" transform="${side < 0 ? `rotate(45)` : `rotate(-45)`}"/>`; };
export function labelSVG(f, { mr = false } = {}) {
  const rm = (r, m) => `rgb(0,${Math.round(r * 255)},${Math.round(m * 255)})`; const paint = rm(.46, 0), foil = rm(.3, .82), white = rm(.42, 0);
  const V = 35, gap = 2, st = 1.4; // the name runs along the lower edges of the kite; short words are cut taller
  const cut = (t) => { const nat = wordPath(t, { size: 1 }).width; const cap = Math.min(12.8, V / (nat * .66)); return { cap, d: wordPath(t, { length: V, size: cap }).d }; }; const a = cut(f.name[0].toUpperCase()), b = cut(f.name[1].toUpperCase());
  const vy = KY + KR + gap * Math.SQRT2; const words = mr ? '' : `<g fill="${f.word ?? f.ink}" fill-rule="evenodd"><path transform="translate(${cx} ${vy}) rotate(45) translate(${-V - st} ${a.cap})" d="${a.d}"/><path transform="translate(${cx} ${vy}) rotate(-45) translate(${st} ${b.cap})" d="${b.d}"/></g>`;
  const LOGO = 42.5, LS = LOGO / LOGO_W, LY = KY + 13; const bx = 3, ax = 134.6; const s1 = 1.86;
  if (mr) return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${LW} ${LH}"><rect width="${LW}" height="${LH}" fill="${paint}"/><path fill="${foil}" d="M${cx} ${KY - KR}L${cx + KR} ${KY}L${cx} ${KY + KR}L${cx - KR} ${KY}Z"/><g transform="translate(${cx - LOGO / 2} ${LY}) scale(${LS})">${logo(white, white, white)}</g></svg>`;
  const nut = NUTRITION.map((r, i) => { const y = 23.6 + i * 3.05; return T(bx, y, s1, `${r[0]} (${r[1]})`) + T(bx + 23.5, y, s1, r[2], 'text-anchor="end"') + T(bx + 31, y, s1, r[3], 'text-anchor="end"') + T(bx + 38, y, s1, r[4], 'text-anchor="end"') + `<path d="M${bx} ${y + .85}h38" stroke="${f.ink}" stroke-width=".12" opacity=".6"/>`; }).join('');
  const boxed = (x, y, w, h, arr, s = 1.9, lh = 2.35, b = 0) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="${f.ink}" stroke-width=".28"/>` + arr.map((t, i) => T(x + 1, y + 2.45 + i * lh, s, t, i < b ? 'font-weight="700"' : '')).join('');
  const bars = [...'2113121123112212131221113212211231121311223'].reduce(([x, o, k], w) => [x + w * .36, k ? o + `<rect x="${x.toFixed(2)}" y="0" width="${(w * .36).toFixed(2)}" height="8.4"/>` : o, !k], [0, '', true])[1];
  const ing = wrap('Ingredients: ' + ingredients(f), 41);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${LW} ${LH}" font-family="Hind" fill="${f.ink}">
<rect width="${LW}" height="${LH}" fill="${f.can}"/>
<g transform="translate(${cx} ${KY}) scale(${KR})">${kiteArt(f, { fin: false, sticks: f.stick ?? '#241433', width: .016 })}</g>
<g transform="translate(${cx - LOGO / 2} ${LY}) scale(${LS})">${logo(f.logo, f.logoK?.[0] ?? f.can, f.logoK?.[1] ?? f.logo)}</g>
${words}
${veg(cx - 25.5, 16.4, 6.2)}${T(cx + 25.5, 19.2, 3.4, '250 ml', 'font-weight="700" text-anchor="end"')}${T(cx + 25.5, 22.2, 2.2, 'Low sugar', 'text-anchor="end"')}
${T(cx, 106.6, 3, 'Caffeinated Beverage', 'font-weight="700" text-anchor="middle"')}${T(cx, 109.9, 2.15, `${f.name.join(' ')} flavour. Contains no fruit.`, 'text-anchor="middle"')}
<g>${T(bx, 13.4, 2.5, 'Nutritional information', 'font-weight="700"')}${T(bx, 16.2, 1.7, 'Approximate values. 1 serving per can (250 ml).')}${T(bx + 23.5, 20, 1.7, '100 ml', 'text-anchor="end" font-weight="700"')}${T(bx + 31, 20, 1.7, 'Can', 'text-anchor="end" font-weight="700"')}${T(bx + 38, 20, 1.7, '% RDA', 'text-anchor="end" font-weight="700"')}${nut}
${lines(bx, 50.2, 1.62, 2.1, ['% RDA per serve on a 2000 kcal diet, 50 g added', 'sugar and 2000 mg sodium for an average adult per day.'])}
${lines(bx, 57.2, 1.8, 2.42, ing)}
${lines(bx, 57.2 + ing.length * 2.42 + 1.4, 1.8, 2.42, ['Store in a cool, dry place. Serve chilled.', 'Do not freeze.'])}</g>
<g>${boxed(ax, 10.6, 38.6, 15.2, ['HIGH CAFFEINE: 70 mg per 250 ml can', 'CONTAINS CAFFEINE', 'Consume not more than 500 ml per day.', 'Not recommended for children, pregnant or', 'lactating women, persons sensitive to caffeine.'], 1.74, 2.6, 2)}
${boxed(ax, 27.6, 38.6, 7.6, ['This contains Steviol Glycosides.', 'CONTAINS NON-CALORIC SWEETENER'], 1.82, 2.6, 0)}
${lines(ax, 39.6, 1.8, 2.5, [`MRP ₹${PACK.mrp}.00 (incl. of all taxes). ₹0.40 per ml`, `Net quantity: 250 ml. Batch: ${PACK.batch}`, `Mfg: ${PACK.made}. Use by: ${PACK.useBy}`, `Lic. No. ${PACK.fssai} (sample)`, `Made in ${PACK.origin} and marketed by:`, PACK.maker, 'Plot 00, Sample Industrial Area,', 'Sample Nagar 000000, India', `Consumer care: ${PACK.care.phone}`, PACK.care.email])}
<g transform="translate(${ax} 71)"><rect width="29.6" height="13.4" fill="#fff"/><g transform="translate(1.6 1.3)" fill="#111">${bars}</g>${T(14.8, 12.3, 2, '8 900000 000000', 'text-anchor="middle" fill="#111"')}</g>
<g transform="translate(${ax + 32} 74) scale(.92)" fill="none" stroke="${f.ink}" stroke-width=".7" stroke-linejoin="round"><path d="M3.4 0L6.8 5.9H0Z"/></g>${T(ax + 35.1, 78.3, 1.5, '41', 'text-anchor="middle" font-weight="700"')}${T(ax + 35.1, 82.8, 1.8, 'ALU', 'text-anchor="middle" font-weight="700"')}
${T(ax, 88.6, 1.8, 'Sample pack for a demo website. Not for sale.')}</g></svg>`;
}
