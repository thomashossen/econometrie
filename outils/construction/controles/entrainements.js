// Entraînements (assets/js/flash.js) : chaque énoncé est tiré pour de nombreuses graines, en français et en
// anglais ; aucune réponse attendue ne doit être infinie ou indéfinie, aucun texte ne doit contenir
// « undefined », « NaN » ou « Infinity ».
// Usage : node entrainements.js <racine du site> [nombre de graines, 200 par défaut]
const fs = require('fs');
const path = require('path');
const site = process.argv[2];
const graines = parseInt(process.argv[3] || '200', 10);
let problemes = 0, tirages = 0;
for (const [langue, dossier] of [['fr', ''], ['en', 'en']]) {
  global.window = {};
  global.document = { documentElement: { lang: langue }, querySelectorAll: () => [], getElementById: () => null };
  global.location = { search: '', href: 'http://x/' };
  window.ECO = { esc: s => s, randomSeed: () => 1 };
  global.ECO = window.ECO;
  eval(fs.readFileSync(path.join(site, 'assets', 'js', 'stats.js'), 'utf8').replace(/var ECO = window\.ECO[^;]*;/, 'var ECO = window.ECO;'));
  let src = fs.readFileSync(path.join(site, dossier, 'assets', 'js', 'flash.js'), 'utf8');
  if (src.indexOf('ECO.renderFlash = render;') < 0) { console.log('flash.js : point d’accroche introuvable'); process.exit(2); }
  src = src.replace('ECO.renderFlash = render;', 'ECO.renderFlash = render; ECO.T = T;');
  eval(src);
  const T = window.ECO.T, S = window.ECO.stats;
  const ids = Object.keys(T);
  for (const id of ids) {
    for (let g = 1; g <= graines; g++) {
      let ex;
      tirages++;
      try { ex = T[id].gen(S.rng(g)); } catch (e) { problemes++; console.log(langue, id, 'graine', g, 'ERREUR', e.message); break; }
      for (const c of ex.champs) {
        if (c.type === 'num' && !isFinite(c.v)) { problemes++; console.log(langue, id, 'graine', g, 'réponse non finie', c.label); }
      }
      const tout = ex.enonce + ex.corrige;
      const m = tout.match(/.{0,40}(undefined|NaN|Infinity).{0,20}/);
      if (m) { problemes++; console.log(langue, id, 'graine', g, 'texte :', m[0]); }
    }
  }
  console.log(langue, ':', ids.length, 'entraînements');
}
console.log(tirages, 'tirages,', problemes, 'problèmes');
process.exit(problemes ? 1 : 0);
