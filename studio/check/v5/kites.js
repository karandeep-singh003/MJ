// The Indian fighter kite, drawn once in a -1..1 box (y down) and used for icons, can labels and the 3D kites.
export const DIAMOND = 'M0 -1L1 0L0 1L-1 0Z', FIN = 'M0 .84L.2 1.2L-.2 1.2Z', BOW = 'M-.97 -.015Q0 -1.12 .97 -.015', SPINE = 'M0 -1V1';
const PATTERN = {
  corners: ([a, b, c]) => `<path fill="${a}" d="${DIAMOND}"/><path fill="${b}" d="M-1 0L-.52 -.48V.48ZM1 0L.52 -.48V.48Z"/><path fill="${c}" d="M0 -1L.27 -.73H-.27Z"/>`,
  moon: ([a, b, c]) => `<path fill="${a}" d="${DIAMOND}"/><circle fill="${b}" cx="0" cy="-.02" r=".5"/><path fill="${c}" d="M0 1L.3 .7H-.3Z"/>`,
  stripe: ([a, b, c]) => `<path fill="${a}" d="${DIAMOND}"/><path fill="${b}" d="M-1 0L-.8 -.2V.2ZM1 0L.8 -.2V.2ZM-.62 -.38L-.44 -.56V.56L-.62 .38ZM.62 -.38L.44 -.56V.56L.62 .38Z"/><path fill="${c}" d="M0 -1L.2 -.8H-.2ZM0 1L.2 .8H-.2Z"/>`,
  quarters: ([a, b, c]) => `<path fill="${a}" d="${DIAMOND}"/><path fill="${b}" d="M0 -1L.5 -.5L0 0L-.5 -.5ZM0 0L.5 .5L0 1L-.5 .5Z"/><path fill="${c}" d="M-1 0L-.82 -.18L-.64 0L-.82 .18ZM1 0L.82 -.18L.64 0L.82 .18Z"/>`,
  lattice: ([a, b, c]) => `<path fill="${b}" d="${DIAMOND}"/>${[...Array(5)].flatMap((_, i) => [...Array(5)].map((_, j) => { const s = .2, x = (i - j) * s, y = (i + j - 4) * s, h = s * .8; return `<path fill="${(i === 0 && j === 0) || (i === 4 && j === 4) || (i === 0 && j === 4) || (i === 4 && j === 0) ? c : a}" d="M${x} ${y - h}L${x + h} ${y}L${x} ${y + h}L${x - h} ${y}Z"/>`; })).join('')}`,
  nested: ([a, b, c]) => `<path fill="${a}" d="${DIAMOND}"/><path fill="${b}" d="M0 -.8L.8 0L0 .8L-.8 0Z"/><path fill="${a}" d="M0 -.66L.66 0L0 .66L-.66 0Z"/><path fill="${c}" d="M0 -1L.12 -.88L0 -.76L-.12 -.88ZM0 1L.12 .88L0 .76L-.12 .88Z"/>`,
};
// seams: where two sheets of coloured paper are glued, the paper is double and looks darker
const seam = (svg) => svg.replace(/<(path|circle) fill="[^"]+"/g, '<$1 fill="none" stroke="#1a0830" stroke-opacity=".2" stroke-width=".026"');
export const kiteArt = (f, { seams = false, sticks = '#3a2412', width = .022, fin = true } = {}) => `${fin ? `<path fill="${f.k[2]}" d="${FIN}"/>` : ''}${PATTERN[f.kite](f.k)}${seams ? seam(PATTERN[f.kite](f.k)) : ''}${sticks ? `<g fill="none" stroke="${sticks}" stroke-width="${width}" stroke-linecap="round"><path d="${SPINE}"/><path d="${BOW}"/></g>` : ''}`;
export const kiteSVG = (f, size = 64, o) => `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size * 1.12}" viewBox="-1.02 -1.02 2.04 2.28" aria-hidden="true">${kiteArt(f, o)}</svg>`;
// the paper tail takes the kite colour that stands out most from the flavour's background, unless its own colour already does
const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), far = (a, b) => Math.hypot(...rgb(a).map((v, i) => v - rgb(b)[i])), tailColour = (f) => (far(f.k[2], f.bg) > 110 ? f.k[2] : [...f.k].sort((a, b) => far(b, f.bg) - far(a, f.bg))[0]);
// the whole sheet of paper for the 3D kite, tail included
export const kitePaper = (f) => `<path fill="${f.k[0]}" d="M-2 -2H2V2H-2Z"/>${kiteArt(f, { sticks: '', seams: true })}<path fill="${tailColour(f)}" d="M-.1 1H.1L.24 1.3H-.24Z"/>`;
