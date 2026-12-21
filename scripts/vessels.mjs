// Example boats against the Port River's opening bridges, by Plotlay's own bridge engine (src/core/bridges.js, the same
// code as Check a vessel in the app and the connector's bridge_clearance): boats 4 to 12 m tall and 8 m wide at the
// lowest tide, mean sea level and the highest tide. Run from a Plotlay checkout:
//   node <this file> tables/bridges.json tables/vessels.json
import fs from 'node:fs';
const B = await import(process.cwd() + '/src/core/bridges.js');
const br = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).bridges.filter((b) => b.model && !b.estimated);
const p = { mode: 'geo', settings: {} };
B.setBridges(p, { bridges: br.map((b) => b.model), water_m: 0 });
const S = p.settings.bridges3d, rows = [];
for (const [lab, w] of [['lowest tide', 0], ['mean sea level', 1.3], ['highest tide', 2.8]]) for (const ad of [4, 7, 10, 12]) {
    const r = B.clearances({ ...S, water_m: w }, { water_m: w, air_draft_m: ad, beam_m: 8 });
    rows.push({ tide: lab, water_m: w, air_draft_m: ad, ...Object.fromEntries(r.rows.map((x) => [x.name, x.verdict])) });
}
console.log(JSON.stringify(rows.slice(0, 2), null, 1));
fs.writeFileSync(process.argv[3], JSON.stringify(rows, null, 1));
