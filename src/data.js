// Everything about MJ that is made up lives here. All of it is sample data: change it here and the site and the can labels follow.
export const PACK = {
  legalName: 'Caffeinated Beverage', ml: 250, mrp: 99, caffeinePerCan: 70, caffeinePer100: 28, caffeinePerLitre: 280, sugarPer100: 2.4, maxPerDayMl: 500,
  maker: 'MJ Beverages (sample company)', address: 'Plot 00, Sample Industrial Area, Sample Nagar 000000, India', care: { phone: '1800-000-0000', email: 'care@mj.example' }, fssai: '00000000000000', batch: 'SAMPLE-01', made: 'DEC 2026', useBy: 'SEP 2027', origin: 'India',
};
export const NUTRITION = [ // per 100 ml, per 250 ml can, % of the daily allowance per can (2000 kcal, 50 g added sugar, 2000 mg sodium)
  ['Energy', 'kcal', '10', '24', '1%'], ['Protein', 'g', '0', '0', ''], ['Carbohydrate', 'g', '2.4', '6.0', ''], ['Total sugars', 'g', '2.4', '6.0', ''], ['Added sugars', 'g', '2.4', '6.0', '12%'], ['Total fat', 'g', '0', '0', '0%'], ['Sodium', 'mg', '12', '30', '2%'], ['Caffeine', 'mg', '28', '70', ''],
];
export const WARNINGS = ['High caffeine: 70 mg per 250 ml can', 'Consume not more than 500 ml per day', 'Not recommended for children, pregnant or lactating women, persons sensitive to caffeine', 'Contains caffeine', 'This contains steviol glycosides. Contains non-caloric sweetener', 'Contains no fruit'];
export const ingredients = (f) => `Carbonated water, sugar, acidity regulators (INS 330, INS 331(iii)), caffeine from tea leaves (0.028%), ${f.extra ? f.extra + ', ' : ''}sweetener (INS 960a), colour (${f.colour[0]}), preservative (INS 211). Contains added flavour (natural flavouring substances).`;
// bg: the sky behind the can. can: the can. ink: small print on the can. k: the kite's paper colours. on: text on bg.
export const FLAVOURS = [
  { id: 'mango-chilli', name: ['Mango', 'Chilli'], note: 'Ripe mango first, then the red chilli you shake on at the cart. The heat turns up late and leaves early.', kite: 'corners', bg: '#E5331F', on: '#FFFFFF', can: '#FFB612', ink: '#2A0F3D', k: ['#E5331F', '#2A0F3D', '#FFF1CF'], logo: '#FFFFFF', colour: ['INS 160a(ii)', 'carrot'], extra: 'chilli extract' },
  { id: 'jamun-black-salt', name: ['Jamun', 'Black Salt'], note: 'Dark, sharp and a little dry on the tongue, with a pinch of kala namak that makes you go back and check.', kite: 'moon', bg: '#C9B4EA', on: '#2B0F4A', can: '#3B1760', ink: '#FFFFFF', k: ['#F0559A', '#2B0F4A', '#C9B4EA'], logo: '#FFFFFF', colour: ['INS 163(ii)', 'grape skin'], extra: 'black salt' },
  { id: 'kinnow-ginger', name: ['Kinnow', 'Ginger'], note: 'Winter orange with the peel left on. Then ginger, straight to the back of the throat, like it was sent there.', kite: 'stripe', bg: '#1547C0', on: '#FFFFFF', can: '#FF6A13', ink: '#FFFFFF', k: ['#1547C0', '#FFD08A', '#0B2A7A'], logo: '#FFFFFF', colour: ['INS 160a(ii)', 'carrot'], extra: 'ginger extract' },
  { id: 'kokum-lime', name: ['Kokum', 'Lime'], note: 'Sour from both ends. Kokum takes the low notes, lime takes the high ones, and nobody sings the middle.', kite: 'quarters', bg: '#C9E265', on: '#4A0820', can: '#8E123C', ink: '#FFFFFF', k: ['#C9E265', '#F6FBD8', '#4A0820'], logo: '#8E123C', colour: ['INS 162', 'beetroot'] },
  { id: 'pineapple-mint', name: ['Pineapple', 'Mint'], note: 'Sweet, sharp, then cold. The mint arrives at the end and opens every window in the house.', kite: 'lattice', bg: '#FFD62E', on: '#06402C', can: '#0A8F63', ink: '#FFFFFF', k: ['#FFD62E', '#FFFFFF', '#06402C'], logo: '#06402C', colour: ['INS 100(i)', 'turmeric'] },
  { id: 'rose-cardamom', name: ['Rose', 'Cardamom'], note: 'Smells like a cousin’s wedding and drinks like a soda. Cardamom keeps the rose from getting carried away.', kite: 'nested', bg: '#0E5A45', on: '#FFFFFF', can: '#FF86AE', ink: '#0A3A2C', k: ['#0E5A45', '#FFE3EC', '#F2B632'], logo: '#FFFFFF', colour: ['INS 162', 'beetroot'], extra: 'cardamom extract' },
];
export const NIGHT = { bg: '#150E38' }, SKY = '#1E88E5', INK = '#17103D';
