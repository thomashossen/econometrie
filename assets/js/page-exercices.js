/* Page « Exercices » : catalogue filtrable de tous les exercices */
(function () {
  'use strict';
  var D = window.ECO_DONNEES, ECO = window.ECO, esc = ECO.esc;
  var app = document.getElementById('exercices-app');
  var P = new URLSearchParams(location.search);
  var state = { q: P.get('q') || '', seed: '', cours: P.get('cours') || 'Tous', epreuve: P.get('epreuve') || 'Toutes', type: P.get('type') || 'Tous' };
  var COURS = { econometrie: 'Économétrie', 'data-mining': 'Data mining', 'econometrie-appliquee': 'Économétrie appliquée' };

  function examYear() { var d = new Date(); return d.getMonth() >= 7 ? d.getFullYear() + 1 : d.getFullYear(); }
  var pair = examYear() % 2 === 0;
  function epreuvesOf(g) {
    return g.epreuves.map(function (e) {
      if (e.indexOf('Data mining') === 0) return (e.indexOf('paires') > 0 && e.indexOf('impaires') < 0) === pair ? 'Data mining ' + examYear() : null;
      return e;
    }).filter(Boolean);
  }
  function chapLabel(c) { return /^\d$/.test(c) ? 'Chapitre ' + c : (c === 'A' ? 'Exercices corrigés' : 'Annexe ' + c); }

  var items = [];
  Object.keys(D.generateurs).forEach(function (k) {
    var g = D.generateurs[k];
    items.push({ type: 'Générateur', titre: g.titre, notions: g.notions, cours: g.cours, ep: epreuvesOf(g), meta: chapLabel(g.chap) + (g.portee ? ' · ' + g.portee : ''),
      href: function (seed) { return 'generateurs/' + k + '.html' + (seed ? '?seed=' + seed : '') + (g.q ? (seed ? '&' : '?') + 'q=' + g.q : ''); },
      cours_url: g.page, action: 'Générer' });
  });
  Object.keys(D.flash).forEach(function (k) {
    var f = D.flash[k];
    var cours = /^B/.test(f.chap) ? 'data-mining' : 'econometrie';
    var ep = [];
    D.epreuves.forEach(function (e) { if ((e.flash || []).indexOf(k) >= 0 && e.id !== 'dm') ep.push(e.titre); if (e.id === 'dm' && (e.flash || []).indexOf(k) >= 0) ep.push('Data mining ' + examYear()); });
    items.push({ type: 'Entraînement', titre: f.titre, notions: 'Exercice court corrigé automatiquement, variantes illimitées.', cours: cours, ep: ep, meta: chapLabel(f.chap),
      href: function (seed) { return f.page + '?flash=' + k + (seed ? '&seed=' + seed : '') + '#flash-' + k; }, action: 'S’entraîner' });
  });
  function epOfNum(num) {
    var out = [];
    D.epreuves.forEach(function (e) {
      if (e.alternance) return;
      if ((e.sections || []).some(function (s) { return num === s.num || num.indexOf(s.num + '.') === 0; })) out.push(e.titre);
    });
    if (/^B\.[1-8]/.test(num)) out.push('Data mining ' + examYear());
    return out;
  }
  (D.comprehension || []).forEach(function (c) {
    items.push({ type: 'Compréhension', titre: c.titre, notions: c.n + ' questions à choix multiples, corrigées et expliquées.', cours: c.cours, ep: epOfNum(c.num), meta: c.num,
      href: function () { return c.url; }, action: 'Répondre' });
  });
  D.corriges.forEach(function (c) {
    items.push({ type: 'Corrigé', titre: c.titre.replace(/\s*\(♠\)\s*$/, ''), notions: c.theme + (c.spade ? ' · hors session 1' : ''), cours: c.cours, ep: [], meta: c.cours === 'econometrie' ? 'Exercices corrigés' : 'Annales de data mining',
      href: function () { return c.url; }, action: 'Lire l’énoncé' });
  });
  D.epreuves.forEach(function (e) {
    var codes = e.exos || (pair ? e.exos_paires : e.exos_impaires) || [];
    codes.forEach(function (code) {
      if (/^A\./.test(code)) {
        var c = D.corriges.filter(function (x) { return x.num === code; })[0];
        var it = items.filter(function (x) { return x.type === 'Corrigé' && c && x.titre === c.titre; })[0];
        if (it && it.ep.indexOf(e.titre) < 0) it.ep.push(e.titre);
      }
    });
  });

  var ORDER = { 'CC1': 0, 'CC2': 1, 'Examen final': 2 };
  function rank(it) { var r = 9; it.ep.forEach(function (e) { r = Math.min(r, ORDER[e] !== undefined ? ORDER[e] : 3); }); return r * 10 + ({ 'Générateur': 0, 'Entraînement': 1, 'Compréhension': 2, 'Corrigé': 3 }[it.type]); }
  items.sort(function (a, b) { return rank(a) - rank(b); });

  var epOptions = ['Toutes', 'CC1', 'CC2', 'Examen final', 'Data mining ' + examYear()];
  function norm(s) { return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function chips(key, opts) {
    return '<div role="group" aria-label="' + key + '" style="display:flex;flex-wrap:wrap;gap:6px;align-items:center">' + opts.map(function (o) {
      return '<button type="button" class="puce" data-k="' + key + '" data-v="' + esc(o) + '" aria-pressed="' + (state[key] === o) + '">' + esc(o === 'Tous' && key === 'cours' ? 'Tous les cours' : o === 'Tous' ? 'Tous les types' : o === 'Toutes' ? 'Toutes les épreuves' : o) + '</button>';
    }).join('') + '</div>';
  }
  function draw() {
    var q = norm(state.q.trim());
    var list = items.filter(function (it) {
      if (state.cours !== 'Tous' && COURS[it.cours] !== state.cours) return false;
      if (state.epreuve !== 'Toutes' && it.ep.indexOf(state.epreuve) < 0) return false;
      if (state.type !== 'Tous' && it.type !== state.type) return false;
      if (q && norm(it.titre + ' ' + it.notions + ' ' + it.meta).indexOf(q) < 0) return false;
      return true;
    });
    var col = { 'Générateur': '#2448c7', 'Entraînement': '#1f7a4d', 'Compréhension': '#6b3fa0', 'Corrigé': '#8a5a00' };
    document.getElementById('ex-liste').innerHTML = list.length ? list.map(function (it) {
      var h = it.href(state.seed);
      return '<article class="ligne"><div style="flex:1 1 380px;min-width:0"><div style="display:flex;flex-wrap:wrap;gap:10px;align-items:baseline;margin-bottom:4px">' +
        '<span class="ltype" style="color:' + col[it.type] + '">' + it.type + '</span><span class="lm">' + esc(it.meta) + '</span></div>' +
        '<div class="lt">' + esc(it.titre) + '</div><div class="ld">' + esc(it.notions) + '</div></div>' +
        '<div style="display:flex;flex-wrap:wrap;gap:6px">' + it.ep.map(function (e) { return '<span class="etiq">' + esc(e) + '</span>'; }).join('') + '</div>' +
        '<div style="flex:0 1 230px;display:flex;flex-direction:column;align-items:flex-end;gap:4px;font-size:14px">' +
        '<a href="' + h + '" style="font-weight:500">' + it.action + ' →</a>' +
        (it.type !== 'Corrigé' && it.type !== 'Compréhension' ? '<button type="button" class="lien-bouton" style="min-height:0;font-size:13px;color:#5f6573" data-lien="' + esc(h) + '">Copier le lien</button>' : '') +
        (it.cours_url ? '<a href="' + it.cours_url + '" style="font-size:13px;color:#5f6573">Voir dans le cours</a>' : '') +
        '</div></article>';
    }).join('') : '<p class="ld" style="padding:24px 0">Aucun exercice ne correspond.</p>';
    document.getElementById('ex-compte').textContent = list.length + (list.length > 1 ? ' exercices' : ' exercice');
    app.querySelectorAll('.puce').forEach(function (b) { b.setAttribute('aria-pressed', String(state[b.getAttribute('data-k')] === b.getAttribute('data-v'))); });
  }
  function blanc(id) {
    var e = D.epreuves.filter(function (x) { return x.id === id; })[0];
    return e;
  }
  app.innerHTML =
    '<div style="display:flex;flex-wrap:wrap;gap:12px;margin:32px 0 20px;font-family:var(--sans)">' +
    '<label style="flex:1 1 420px;display:flex;align-items:center;gap:10px;border:1px solid #d6d9e0;border-radius:12px;padding:0 16px;min-height:52px">' +
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#5f6573" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path></svg>' +
    '<input type="search" id="ex-q" placeholder="Durbin-Watson, élasticité, Lagrange, ACP…" aria-label="Rechercher un exercice" style="flex:1;min-width:0;border:0;outline:none;font:inherit;font-size:16px"></label>' +
    '<label style="display:flex;align-items:center;gap:10px;border:1px solid #d6d9e0;border-radius:12px;padding:0 16px;min-height:52px;font-size:14px;color:#5f6573">Seed' +
    '<input type="text" id="ex-seed" inputmode="numeric" placeholder="aléatoire" aria-label="Seed imposée" style="width:100px;border:0;outline:none;font:inherit;font-size:15px;color:#16181d"></label></div>' +
    '<div style="display:flex;flex-direction:column;gap:12px;margin-bottom:32px">' + chips('cours', ['Tous', 'Économétrie', 'Data mining', 'Économétrie appliquée']) + chips('epreuve', epOptions) + chips('type', ['Tous', 'Générateur', 'Entraînement', 'Compréhension', 'Corrigé']) + '</div>' +
    '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;padding:18px 22px;border-radius:14px;background:#f4f6fb;margin-bottom:28px;font-family:var(--sans)">' +
    '<div><div style="font-weight:600;font-size:16px">CC blanc</div><div style="font-size:14px;color:#5f6573">Deux exercices tirés au sort parmi les quatre du programme, avec des seeds aléatoires.</div></div>' +
    '<div style="display:flex;gap:10px"><a class="bouton bleu" href="revisions.html#cc1">CC1 blanc</a><a class="bouton bleu" href="revisions.html#cc2">CC2 blanc</a></div></div>' +
    '<div id="ex-compte" style="font-family:var(--sans);font-size:13px;color:#5f6573;margin-bottom:4px"></div><div id="ex-liste"></div>';
  var qi = document.getElementById('ex-q'); qi.value = state.q;
  qi.addEventListener('input', function () { state.q = qi.value; draw(); });
  var si = document.getElementById('ex-seed');
  si.addEventListener('input', function () { state.seed = si.value.replace(/\D/g, ''); si.value = state.seed; draw(); });
  app.addEventListener('click', function (e) {
    var b = e.target.closest('.puce');
    if (b) { state[b.getAttribute('data-k')] = b.getAttribute('data-v'); draw(); return; }
    var l = e.target.closest('[data-lien]');
    if (l) {
      var u = new URL(l.getAttribute('data-lien'), location.href).toString();
      (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { l.textContent = 'Lien copié'; }, function () { prompt('Lien :', u); });
    }
  });
  draw();
})();
