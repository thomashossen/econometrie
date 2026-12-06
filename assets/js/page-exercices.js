/* Page « Exercices » : catalogue filtrable de tous les exercices */
(function () {
  'use strict';
  var D = window.ECO_DONNEES, ECO = window.ECO, esc = ECO.esc, L = ECO.L, EN = ECO.EN;
  var TOUS = L('Tous', 'All'), TOUTES = L('Toutes', 'All exams');
  var T = { gen: L('Problème', 'Problem'), flash: L('Entraînement', 'Practice'), comp: L('Compréhension', 'Comprehension'), corr: L('Exercice', 'Exercise') };
  var LIBTYPE = {}; Object.keys(T).forEach(function (k) { LIBTYPE[T[k]] = k; });
  var app = document.getElementById('exercices-app');
  var P = new URLSearchParams(location.search);
  /* niveau de difficulté des exercices corrigés (niveaux.py) : 1, 2, 3 ou S (synthèse) */
  var NIV = { '1': L('Facile', 'Easy'), '2': L('Intermédiaire', 'Intermediate'), '3': L('Approfondi', 'Advanced'), 'S': L('Synthèse', 'Synthesis') };
  var PTS = { '1': '●○○', '2': '●●○', '3': '●●●', 'S': '●●●' };
  var TOUSN = L('Tous les niveaux', 'All levels');
  var LIBNIV = {}; Object.keys(NIV).forEach(function (k) { LIBNIV[NIV[k]] = k; });
  var state = { q: P.get('q') || '', seed: '', cours: P.get('cours') || TOUS, epreuve: P.get('epreuve') || TOUTES, type: P.get('type') || TOUS, niveau: NIV[P.get('niveau')] || TOUSN };
  var COURS = D.cours;
  var DM = 'Data mining';
  /* data mining : l'examen porte, les années paires, sur l'ANOVA et l'ACP, les années impaires, sur l'AFC et la CAH */
  var DMP = L('DM paire', 'DM even year'), DMI = L('DM impaire', 'DM odd year');
  var EDM = D.epreuves.filter(function (e) { return e.id === 'dm'; })[0] || {};

  function examYear() { var d = new Date(); return d.getMonth() >= 7 ? d.getFullYear() + 1 : d.getFullYear(); }
  var pair = examYear() % 2 === 0;
  /* ancienne adresse « epreuve=Data mining 2027 » : pastille de l'année correspondante */
  var m = /^Data mining (\d{4})$/.exec(state.epreuve);
  if (m) state.epreuve = Number(m[1]) % 2 === 0 ? DMP : DMI;
  function epreuvesOf(g) {
    return g.epreuves.map(function (e) {
      if (e.indexOf(DM) === 0) return /impaires|odd/.test(e) ? DMI : DMP;
      return e;
    });
  }
  function chapLabel(c) { return /^\d$/.test(c) ? L('Chapitre ', 'Chapter ') + c : L('Annexe ', 'Appendix ') + c; }
  function gen(k, seed, q) {
    var a = [];
    if (seed) a.push('seed=' + seed);
    if (q) a.push('q=' + q);
    if (EN) a.push('lang=en');
    return ECO.shared + 'generateurs/' + k + '.html' + (a.length ? '?' + a.join('&') : '');
  }

  var items = [];
  Object.keys(D.generateurs).forEach(function (k) {
    var g = D.generateurs[k];
    items.push({ type: 'gen', titre: g.titre, notions: g.notions, cours: g.cours, ep: epreuvesOf(g), meta: (g.lab || chapLabel(g.chap)) + (g.portee ? ' · ' + g.portee : ''),
      href: function (seed) { return gen(k, seed, g.q); },
      cours_url: g.page, action: L('Générer', 'Generate') });
  });
  Object.keys(D.flash).forEach(function (k) {
    var f = D.flash[k];
    var cours = f.cours || (/^B/.test(f.chap) ? 'data-mining' : 'econometrie');
    var ep = [];
    D.epreuves.forEach(function (e) { if ((e.flash || []).indexOf(k) >= 0 && e.id !== 'dm') ep.push(e.titre); });
    if ((EDM.flash_paires || []).indexOf(k) >= 0) ep.push(DMP);
    if ((EDM.flash_impaires || []).indexOf(k) >= 0) ep.push(DMI);
    items.push({ type: 'flash', titre: f.titre, notions: L('Exercice court corrigé automatiquement, variantes illimitées.', 'Short exercise, marked automatically, unlimited variants.'), cours: cours, ep: ep, meta: f.lab || chapLabel(f.chap),
      href: function (seed) { return f.page + '?flash=' + k + (seed ? '&seed=' + seed : '') + '#flash-' + k; }, action: L('S’entraîner', 'Practise') });
  });
  function epOfNum(num) {
    var out = [];
    D.epreuves.forEach(function (e) {
      if (e.alternance) return;
      if ((e.sections || []).some(function (s) { return num === s.num || num.indexOf(s.num + '.') === 0; })) out.push(e.titre);
    });
    function dans(chs) { return (chs || []).some(function (c) { return num === c || num.indexOf(c + '.') === 0; }); }
    if (dans(EDM.chapitres_paires)) out.push(DMP);
    if (dans(EDM.chapitres_impaires)) out.push(DMI);
    return out;
  }
  (D.comprehension || []).forEach(function (c) {
    items.push({ type: 'comp', titre: c.titre, notions: c.n + L(' questions à choix multiples, corrigées et expliquées.', ' multiple-choice questions, with answers and explanations.'), cours: c.cours, ep: epOfNum(c.num), meta: L('Chapitre ', 'Chapter ') + (c.aff || c.num),
      href: function () { return c.url; }, action: L('Répondre', 'Answer') });
  });
  /* exercices corrigés des pages de cours (en bas de chaque page), y compris ceux de l'ancienne annexe A */
  (D.exercices || []).forEach(function (c) {
    items.push({ type: 'corr', titre: c.t, notions: c.th, cours: c.cours, ep: epOfNum(c.num), meta: L('Chapitre ', 'Chapter ') + c.n, id: c.id, niv: c.niv,
      href: function () { return c.u; }, action: L('Lire l’énoncé', 'Read the exercise') });
  });
  D.epreuves.forEach(function (e) {
    var codes = e.exos || (pair ? e.exos_paires : e.exos_impaires) || [];
    codes.forEach(function (code) {
      if (/^A\./.test(code)) {
        var pref = 'exercice-' + code.toLowerCase().replace(/\./g, '-');
        items.forEach(function (it) {
          if (it.type === 'corr' && it.id && (it.id === pref || it.id.indexOf(pref + '-') === 0) && it.ep.indexOf(e.titre) < 0) it.ep.push(e.titre);
        });
      }
    });
  });

  var ORDER = {};
  D.epreuves.forEach(function (e, i) { if (e.id !== 'dm' && e.id !== 'appliquee') ORDER[e.titre] = i; });
  function rank(it) { var r = 9; it.ep.forEach(function (e) { r = Math.min(r, ORDER[e] !== undefined ? ORDER[e] : 3); }); return r * 10 + ({ gen: 0, flash: 1, comp: 2, corr: 3 }[it.type]); }
  items.sort(function (a, b) { return rank(a) - rank(b); });

  function norm(s) { return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function chips(key, opts) {
    return '<div role="group" aria-label="' + key + '" style="display:flex;flex-wrap:wrap;gap:6px;align-items:center">' + opts.map(function (o) {
      return '<button type="button" class="puce" data-k="' + key + '" data-v="' + esc(o) + '" aria-pressed="' + (state[key] === o) + '">' + esc(o === TOUS && key === 'cours' ? L('Tous les cours', 'All courses') : o === TOUS ? L('Tous les types', 'All types') : o === TOUTES ? L('Toutes les épreuves', 'All exams') : o) + '</button>';
    }).join('') + '</div>';
  }
  /* feuilles d'exercices à imprimer : un onglet par cours, suivi du filtre par cours du catalogue */
  function ongletFeuilles(c) {
    var t = document.querySelector('.fe-onglets [data-c="' + c + '"]'); if (!t) return;
    document.querySelectorAll('.fe-onglets [role="tab"]').forEach(function (b) { b.setAttribute('aria-selected', String(b === t)); b.tabIndex = b === t ? 0 : -1; });
    document.querySelectorAll('.fe-grille').forEach(function (g) { g.hidden = g.getAttribute('data-c') !== c; });
  }
  var fo = document.querySelector('.fe-onglets');
  if (fo) {
    fo.addEventListener('click', function (e) { var b = e.target.closest('[role="tab"]'); if (b) ongletFeuilles(b.getAttribute('data-c')); });
    fo.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      var l = Array.prototype.slice.call(fo.querySelectorAll('[role="tab"]')), i = l.indexOf(document.activeElement);
      if (i < 0) return;
      var n = l[(i + (e.key === 'ArrowRight' ? 1 : l.length - 1)) % l.length]; ongletFeuilles(n.getAttribute('data-c')); n.focus(); e.preventDefault();
    });
    fo.querySelectorAll('[role="tab"]').forEach(function (b) { b.tabIndex = b.getAttribute('aria-selected') === 'true' ? 0 : -1; });
  }
  function draw() {
    /* niveaux de difficulté : seulement pour les exercices corrigés (types « Tous » ou « Exercice ») */
    var gn = app.querySelector('[role="group"][aria-label="niveau"]'), avecNiveaux = state.type === TOUS || state.type === T.corr;
    if (gn) gn.style.display = avecNiveaux ? 'flex' : 'none';
    if (!avecNiveaux) state.niveau = TOUSN;
    var q = norm(state.q.trim());
    if (state.cours !== TOUS) Object.keys(COURS).forEach(function (k) { if (COURS[k] === state.cours) ongletFeuilles(k); });
    var list = items.filter(function (it) {
      if (state.cours !== TOUS && COURS[it.cours] !== state.cours) return false;
      if (state.epreuve !== TOUTES && it.ep.indexOf(state.epreuve) < 0) return false;
      if (state.type !== TOUS && it.type !== LIBTYPE[state.type]) return false;
      if (state.niveau !== TOUSN && it.niv !== LIBNIV[state.niveau]) return false;
      if (q && norm(it.titre + ' ' + it.notions + ' ' + it.meta).indexOf(q) < 0) return false;
      return true;
    });
    var col = { gen: '#2448c7', flash: '#1f7a4d', comp: '#6b3fa0', corr: '#8a5a00' };
    document.getElementById('ex-liste').innerHTML = list.length ? list.map(function (it) {
      var h = it.href(state.seed);
      return '<article class="ligne"><div style="flex:1 1 380px;min-width:0"><div style="display:flex;flex-wrap:wrap;gap:10px;align-items:baseline;margin-bottom:4px">' +
        '<span class="ltype" style="color:' + col[it.type] + '">' + T[it.type] + '</span>' + (it.niv && NIV[it.niv] ? '<span class="niveau niveau-' + it.niv + '"><span class="niveau-pts" aria-hidden="true">' + PTS[it.niv] + '</span>' + NIV[it.niv] + '</span>' : '') + '<span class="lm">' + esc(it.meta) + '</span></div>' +
        '<div class="lt">' + esc(it.titre) + '</div><div class="ld">' + esc(it.notions) + '</div></div>' +
        '<div style="display:flex;flex-wrap:wrap;gap:6px">' + it.ep.map(function (e) { return '<span class="etiq">' + esc(e) + '</span>'; }).join('') + '</div>' +
        '<div style="flex:0 1 230px;display:flex;flex-direction:column;align-items:flex-end;gap:4px;font-size:14px">' +
        '<a href="' + h + '" style="font-weight:500">' + it.action + ' →</a>' +
        (it.type !== 'corr' && it.type !== 'comp' ? '<button type="button" class="lien-bouton" style="min-height:0;font-size:13px;color:#5f6573" data-lien="' + esc(h) + '">' + L('Copier le lien', 'Copy the link') + '</button>' : '') +
        (it.cours_url ? '<a href="' + it.cours_url + '" style="font-size:13px;color:#5f6573">' + L('Voir dans le cours', 'See in the course') + '</a>' : '') +
        '</div></article>';
    }).join('') : '<p class="ld" style="padding:24px 0">' + L('Aucun exercice ne correspond.', 'No exercise matches.') + '</p>';
    var fe = document.getElementById('ex-filtre-epreuve');
    fe.innerHTML = state.epreuve !== TOUTES ? '<button type="button" class="puce" data-retirer="epreuve" aria-pressed="true">' + L('Épreuve : ', 'Exam: ') + esc(state.epreuve) + ' ✕</button>' : '';
    fe.hidden = state.epreuve === TOUTES;
    document.getElementById('ex-compte').textContent = list.length + (list.length > 1 ? L(' exercices', ' exercises') : L(' exercice', ' exercise'));
    app.querySelectorAll('.puce[data-k]').forEach(function (b) { b.setAttribute('aria-pressed', String(state[b.getAttribute('data-k')] === b.getAttribute('data-v'))); });
  }
  function blanc(id) {
    var e = D.epreuves.filter(function (x) { return x.id === id; })[0];
    return e;
  }
  app.innerHTML =
    '<div style="display:flex;flex-wrap:wrap;gap:12px;margin:32px 0 20px;font-family:var(--sans)">' +
    '<label style="flex:1 1 420px;display:flex;align-items:center;gap:10px;border:1px solid #d6d9e0;border-radius:12px;padding:0 16px;min-height:52px">' +
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#5f6573" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4-4"></path></svg>' +
    '<input type="search" id="ex-q" placeholder="' + L('Durbin-Watson, élasticité, Lagrange, ACP…', 'Durbin-Watson, elasticity, Lagrange, PCA…') + '" aria-label="' + L('Rechercher un exercice', 'Search for an exercise') + '" style="flex:1;min-width:0;border:0;outline:none;font:inherit;font-size:16px"></label>' +
    '<label style="display:flex;align-items:center;gap:10px;border:1px solid #d6d9e0;border-radius:12px;padding:0 16px;min-height:52px;font-size:14px;color:#5f6573">Seed' +
    '<input type="text" id="ex-seed" inputmode="numeric" placeholder="' + L('aléatoire', 'random') + '" aria-label="' + L('Seed imposée', 'Fixed seed') + '" style="width:100px;border:0;outline:none;font:inherit;font-size:15px;color:#16181d"></label></div>' +
    '<div style="display:flex;flex-direction:column;gap:12px;margin-bottom:32px">' + chips('cours', [TOUS].concat(Object.keys(COURS).map(function (k) { return COURS[k]; }))) + '<div id="ex-filtre-epreuve"></div>' + chips('type', [TOUS, T.gen, T.flash, T.comp, T.corr]) + chips('niveau', [TOUSN, NIV['1'], NIV['2'], NIV['3'], NIV['S']]) + '</div>' +
    '<div id="ex-compte" style="font-family:var(--sans);font-size:13px;color:#5f6573;margin-bottom:4px"></div><div id="ex-liste"></div>';
  var qi = document.getElementById('ex-q'); qi.value = state.q;
  qi.addEventListener('input', function () { state.q = qi.value; draw(); });
  var si = document.getElementById('ex-seed');
  si.addEventListener('input', function () { state.seed = si.value.replace(/\D/g, ''); si.value = state.seed; draw(); });
  app.addEventListener('click', function (e) {
    var r = e.target.closest('[data-retirer]');
    if (r) { state.epreuve = TOUTES; draw(); return; }
    var b = e.target.closest('.puce');
    if (b) { state[b.getAttribute('data-k')] = b.getAttribute('data-v'); draw(); return; }
    var l = e.target.closest('[data-lien]');
    if (l) {
      var u = new URL(l.getAttribute('data-lien'), location.href).toString();
      (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { l.textContent = L('Lien copié', 'Link copied'); }, function () { prompt(L('Lien :', 'Link:'), u); });
    }
  });
  draw();
})();
