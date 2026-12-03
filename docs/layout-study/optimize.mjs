// Exploratory 26-position search. See ../13-key-layout-research.md for limits and provenance.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const data = fileURLToPath(new URL('./letter-bigrams.tsv', import.meta.url));
const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
const rows = readFileSync(data, 'utf8').trim().split('\n').slice(1);
if (rows.length !== 676) throw new Error(`Expected 676 pairs, got ${rows.length}`);
const raw = Array.from({length: 4}, () => ({}));
for (const line of rows) {
  const [pair, ...values] = line.split('\t');
  if (!/^[A-Z]{2}$/.test(pair) || values.length !== 4) throw new Error('Invalid pair');
  for (let i = 0; i < 4; i++) raw[i][pair] = Number(values[i]);
}
const mixes = {
  prose: [0.90, 0.05, 0.025, 0.025],
  'prose-95': [0.95, 0.025, 0.0125, 0.0125],
  balanced: [0.50, 0.25, 0.125, 0.125],
  'prose-only': [1, 0, 0, 0],
};
const mixName = process.argv[2] ?? 'prose';
if (!Object.hasOwn(mixes, mixName)) throw new Error(`Unknown mix: ${mixName}. Choose prose, prose-95, balanced, or prose-only.`);
const weights = mixes[mixName];
const pairs = Array.from({length: 26}, () => Array(26).fill(0));
for (let t = 0; t < 4; t++) {
  const total = Object.values(raw[t]).reduce((a, b) => a + b, 0);
  for (let a = 0; a < 26; a++) for (let b = 0; b < 26; b++)
    pairs[a][b] += weights[t] * (raw[t][chars[a] + chars[b]] || 0) / total;
}
const symmetric = pairs.map((row, a) => row.map((_, b) => pairs[a][b] + pairs[b][a]));
// Estimate letter frequency by averaging incoming and outgoing bigram marginals.
const freq = chars.split('').map((_, a) =>
  pairs[a].reduce((x, y) => x + y, 0) / 2 + pairs.reduce((s, row) => s + row[a], 0) / 2);
// Physical order: left top 4, home 5, bottom 4; right top 4, home 5, bottom 4.
const finger = [0,1,2,3, 0,1,2,3,3, 0,1,2,3, 4,5,6,7, 4,4,5,6,7, 4,5,6,7];
const row = [0,0,0,0, 1,1,1,1,1, 2,2,2,2, 0,0,0,0, 1,1,1,1,1, 2,2,2,2];
const reachModel = process.argv[4] ?? 'standard';
if (!['standard', 'historical-index-penalty'].includes(reachModel))
  throw new Error('Reach model must be standard or historical-index-penalty');
const positionCost = finger.map((f, i) =>
  (row[i] === 1 ? 0 : 0.016) + ((i === 8 || i === 17) ? 0.020 : 0) +
  ((f === 0 || f === 7) ? 0.025 : 0) + (((f === 3 || f === 4) && row[i] !== 1 && reachModel === 'historical-index-penalty') ? 0.035 : 0));
// Higher score means more same-finger bigrams and/or assumed physical effort.
function evaluate(layout) {
  let score = 0, left = 0;
  for (let x = 0; x < 26; x++) {
    const a = layout[x];
    score += freq[a] * positionCost[x];
    if (finger[x] < 4) left += freq[a];
    for (let y = 0; y < x; y++)
      if (finger[x] === finger[y]) score += symmetric[a][layout[y]];
  }
  return [score + 0.10 * (left - 0.5) ** 2, left];
}
const initialSeed = Number(process.argv[3] ?? 20261203);
if (!Number.isInteger(initialSeed) || initialSeed <= 0 || initialSeed > 0xffffffff)
  throw new Error('Seed must be an integer from 1 to 4294967295');
let seed = initialSeed;
function rand() {
  seed ^= seed << 13; seed ^= seed >>> 17; seed ^= seed << 5;
  return (seed >>> 0) / 4294967296;
}
function shuffle() {
  const arr = Array.from({length: 26}, (_, i) => i);
  for (let i = 25; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}
// Provisional moderate use: both inner keys at least 1% each and 4-8% together.
function allowedInner(a, b) {
  return freq[a] >= 0.01 && freq[b] >= 0.01 && freq[a] + freq[b] >= 0.04 && freq[a] + freq[b] <= 0.08;
}
function fingerLoads(layout) {
  const loads = Array(8).fill(0);
  for (let i = 0; i < 26; i++) loads[finger[i]] += freq[layout[i]];
  return loads;
}
const solutions = [];
for (let restart = 0; restart < 70; restart++) {
  let layout;
  do { layout = shuffle(); } while (!allowedInner(layout[8], layout[17]) || fingerLoads(layout)[1] > 0.17 || fingerLoads(layout)[6] > 0.17);
  const loads = fingerLoads(layout);
  let [score, left] = evaluate(layout), bestScore = score, best = layout.slice();
  for (let step = 0; step < 30000; step++) {
    const x = Math.floor(rand() * 26);
    let y = Math.floor(rand() * 25); if (y >= x) y++;
    const a = layout[x], b = layout[y], fx = finger[x], fy = finger[y];
    const innerLeft = x === 8 ? b : y === 8 ? a : layout[8];
    const innerRight = x === 17 ? b : y === 17 ? a : layout[17];
    if (!allowedInner(innerLeft, innerRight)) continue;
    const d = freq[b] - freq[a];
    const nextLeftRing = loads[1] + (fx === 1 ? d : 0) - (fy === 1 ? d : 0);
    const nextRightRing = loads[6] + (fx === 6 ? d : 0) - (fy === 6 ? d : 0);
    if (nextLeftRing > 0.17 || nextRightRing > 0.17) continue;
    let delta = (freq[a] - freq[b]) * (positionCost[y] - positionCost[x]);
    const nextLeft = left + (fx < 4 ? freq[b] - freq[a] : 0) + (fy < 4 ? freq[a] - freq[b] : 0);
    delta += 0.10 * ((nextLeft - 0.5) ** 2 - (left - 0.5) ** 2);
    if (fx !== fy) for (let k = 0; k < 26; k++) {
      if (k === x || k === y) continue;
      const fk = finger[k], v = layout[k];
      if (fk === fx) delta += symmetric[b][v] - symmetric[a][v];
      else if (fk === fy) delta += symmetric[a][v] - symmetric[b][v];
    }
    const temperature = 0.0025 * (0.000004 / 0.0025) ** (step / 29999);
    if (delta < 0 || rand() < Math.exp(-delta / temperature)) {
      [layout[x], layout[y]] = [layout[y], layout[x]];
      loads[fx] += d; loads[fy] -= d;
      score += delta; left = nextLeft;
      if (score < bestScore) { bestScore = score; best = layout.slice(); }
    }
  }
  solutions.push({score: bestScore, layout: best});
}
solutions.sort((a, b) => a.score - b.score);
const winner = solutions[0];
if (Math.abs(evaluate(winner.layout)[0] - winner.score) > 1e-10) throw new Error('Score mismatch');
const s = winner.layout.map(i => chars[i]).join('');
console.log(`Mix: ${mixName} (${weights.join(', ')}); seed: ${initialSeed}; reach model: ${reachModel}`);
console.log(`Left:  ${s.slice(0,4)} / ${s.slice(4,9)} / ${s.slice(9,13)}`);
console.log(`Right: ${s.slice(13,17)} / ${s.slice(17,22)} / ${s.slice(22)}`);
console.log(`Composite exploratory score: ${winner.score.toFixed(8)}`);
console.log('Estimated finger loads (%), left pinky to right pinky:', fingerLoads(winner.layout).map(x => (100*x).toFixed(1)).join(' '));

function pairPercent(layout, table) {
  const byLetter = {};
  for (let i = 0; i < 26; i++) byLetter[chars[layout[i]]] = finger[i];
  const total = Object.values(table).reduce((a, b) => a + b, 0);
  let same = 0;
  for (const [pair, value] of Object.entries(table))
    if (pair[0] !== pair[1] && byLetter[pair[0]] === byLetter[pair[1]]) same += value;
  return 100 * same / total;
}
const previous = [...'YVIKUSETDWFJBXHQGLRNACZMOP'].map(c => chars.indexOf(c));
for (const [label, layout] of [['previous balanced draft', previous], ['new draft', winner.layout]]) {
  const counts = raw.map(table => pairPercent(layout, table));
  const mixture = counts.reduce((sum, value, i) => sum + value * weights[i], 0);
  const loads = fingerLoads(layout);
  const eligible = allowedInner(layout[8], layout[17]) && loads[1] <= 0.17 && loads[6] <= 0.17;
  console.log(`${label}: english/go/ts/js=${counts.map(x => x.toFixed(3)).join('/')}%, weighted=${mixture.toFixed(3)}%, score=${evaluate(layout)[0].toFixed(8)}, constraints=${eligible ? 'pass' : 'fail'}`);
}
