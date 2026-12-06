// Compile une liste de formules avec KaTeX : node katex_lot.js entree.json sortie.json [katex.min.js]
// entree : [[formule, centrée], …] ; sortie : [{ok: true} | {error: "…"}, …]
const fs = require('fs');
const path = process.argv[4];
let katex;
try { katex = require(path); } catch (e) { katex = require('katex'); }
// mêmes macros que la construction du site (katex_batch.js)
let macros = {};
try {
  const src = fs.readFileSync(require('path').join(__dirname, '..', 'katex_batch.js'), 'utf8');
  const m = src.match(/const macros = (\{[\s\S]*?\n\});/);
  if (m) macros = eval('(' + m[1] + ')');
} catch (e) { /* sans macros */ }
const items = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = items.map(function (it) {
  try {
    katex.renderToString(it[0], { displayMode: !!it[1], throwOnError: true, strict: 'ignore', macros: Object.assign({}, macros) });
    return { ok: true };
  } catch (e) {
    return { error: String(e.message || e) };
  }
});
fs.writeFileSync(process.argv[3], JSON.stringify(out));
