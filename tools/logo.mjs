// MJ mark: a kite sits in the notch of the M with the same slit around it as between the letters. Units: cap height 1000, y down, baseline at 0.
import pc from 'polygon-clipping'; import { glyph, toPath, GAP } from './glyphs.mjs';
const P = (...p) => [[...p, p[0]]]; const W = 980, NW = 282, ND = 330, cx = W / 2, slit = GAP * 1.15;
const M = pc.difference([P([0, 0], [W, 0], [W, 1000], [0, 1000])], [P([cx - NW, 1001], [cx, 1000 - ND], [cx + NW, 1001])], [P([W * .27, -1], [W * .27, 560], [W * .4, -1])], [P([W * .73, -1], [W * .73, 560], [W * .6, -1])]);
const J = glyph('J', 640); export const LOGO_W = W + GAP + 640;
const hw = NW - 6, hh = hw * (ND / NW), kb = 1000 - ND + slit * 1.15, ky = kb + hh; // kite: lower edges parallel to the notch
export const LOGO_TOP = ky + hh;
export const letters = toPath(M) + toPath(J, W + GAP);
export const kite = { l: `M${cx} ${-(ky + hh)}L${cx - hw} ${-ky}L${cx} ${-(ky - hh)}Z`, r: `M${cx} ${-(ky + hh)}L${cx + hw} ${-ky}L${cx} ${-(ky - hh)}Z`, bow: `M${cx - hw + 8} ${-ky}Q${cx} ${-(ky + hh * 1.45)} ${cx + hw - 8} ${-ky}` };
export const logo = (ink, a, b) => `<path fill="${ink}" fill-rule="evenodd" d="${letters}"/><path fill="${a}" d="${kite.l}"/><path fill="${b}" d="${kite.r}"/>`;
export const logoSVG = (ink, a, b, h = 100) => `<svg xmlns="http://www.w3.org/2000/svg" height="${h}" viewBox="0 ${-LOGO_TOP} ${LOGO_W} ${LOGO_TOP}">${logo(ink, a, b)}</svg>`;
