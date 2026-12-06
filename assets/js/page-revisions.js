/* Page « Révisions » : programme de chaque épreuve */
(function () {
  'use strict';
  var D = window.ECO_DONNEES, ECO = window.ECO, esc = ECO.esc, L = ECO.L, EN = ECO.EN;
  function gen(code, seed, q) {
    var a = [];
    if (seed) a.push('seed=' + seed);
    if (q) a.push('q=' + q);
    if (EN) a.push('lang=en');
    return ECO.shared + 'generateurs/' + code + '.html' + (a.length ? '?' + a.join('&') : '');
  }
  var app = document.getElementById('revisions-app');
  function examYear() { var d = new Date(); return d.getMonth() >= 7 ? d.getFullYear() + 1 : d.getFullYear(); }
  var Y = examYear(), pair = Y % 2 === 0;
  var EP = D.epreuves;
  var cur = (location.hash || '').slice(1);
  if (!EP.some(function (e) { return e.id === cur; })) cur = EP[0].id;
  function store(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem('eco-rev') || '{}')[k]; var o = JSON.parse(localStorage.getItem('eco-rev') || '{}'); o[k] = v; localStorage.setItem('eco-rev', JSON.stringify(o)); } catch (e) { return undefined; } }

  function exoInfo(code) {
    if (D.generateurs[code]) {
      var g = D.generateurs[code];
      return { titre: g.titre, scope: g.portee || L('Toutes les questions', 'All questions'), url: gen(code, '', g.q), cours: g.page, gen: true, q: g.q };
    }
    var c = D.corriges.filter(function (x) { return x.num === code; })[0];
    return c ? { titre: c.titre, scope: L('Exercice corrigé', 'Worked exercise'), url: c.url, gen: false } : null;
  }
  function draw() {
    var e = EP.filter(function (x) { return x.id === cur; })[0];
    var exos = e.alternance ? (pair ? e.exos_paires : e.exos_impaires) : e.exos;
    var titre = e.alternance ? (pair ? L('ANOVA à deux facteurs et ACP', 'Two-way ANOVA and PCA') : L('AFC et CAH', 'CA and HAC')) : e.sous_titre;
    var html = '<div class="onglets" role="tablist" aria-label="' + L('Épreuves', 'Exams') + '">' + EP.map(function (x) {
      return '<button type="button" role="tab" data-t="' + x.id + '" aria-selected="' + (x.id === cur) + '">' + esc(x.titre) + '</button>';
    }).join('') + '</div>';
    html += '<div style="display:flex;flex-wrap:wrap;gap:64px;align-items:flex-start"><div style="flex:999 1 560px;min-width:0">';
    if (e.alternance) html += '<div style="font-family:var(--sans);font-size:13px;color:#5f6573;margin-bottom:6px">' + (EN ? Y + ' exam (' + (pair ? 'even' : 'odd') + ' year)' : 'Examen ' + Y + ' (année ' + (pair ? 'paire' : 'impaire') + ')') + '</div>';
    if (titre) html += '<h2 style="font-family:var(--sans);font-weight:600;font-size:28px;line-height:36px;letter-spacing:-.01em;margin:0 0 10px">' + esc(titre) + '</h2>';
    html += '<p class="chapeau" style="margin:0">' + esc(e.format) + '</p>';
    if (e.tirage) {
      html += '<div style="display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;margin-top:20px;font-family:var(--sans)"><button type="button" class="bouton bleu" data-blanc>' + (EN ? 'Draw a mock ' + esc(e.titre) : 'Tirer un ' + esc(e.titre) + ' blanc') + '</button><span id="blanc-res" style="display:flex;flex-wrap:wrap;gap:8px 16px;font-size:14px"></span></div>';
    }
    if (exos && exos.length) {
      html += '<h3 class="surtitre">' + L('Exercices au programme', 'Exercises on the syllabus') + '</h3><div>';
      exos.forEach(function (code) {
        var x = exoInfo(code); if (!x) return;
        html += '<div class="ligne" style="padding:16px 0"><a href="' + x.url + '" style="font-weight:600;font-size:16px;flex:1 1 260px;color:#16181d">' + esc(x.titre) + '</a><span style="font-size:14px;color:#5f6573">' + esc(x.scope) + '</span>' +
          (x.cours ? '<a href="' + x.cours + '" style="font-size:13px">' + L('Dans le cours', 'In the course') + ' →</a>' : '') + '</div>';
      });
      html += '</div>';
      if (e.alternance) {
        var other = pair ? e.exos_impaires : e.exos_paires;
        html += '<p style="font-family:var(--sans);font-size:13px;color:#8a8f9b;margin-top:10px">' + (EN ? 'In ' + (pair ? 'odd' : 'even') + ' years: ' : 'Les années ' + (pair ? 'impaires' : 'paires') + ' : ') + other.map(function (c) { return esc(exoInfo(c).titre); }).join(', ') + '.</p>';
      }
    }
    var done = store(e.id) || {};
    var n = e.sections.filter(function (s) { return done[s.num]; }).length;
    html += '<div style="display:flex;justify-content:space-between;align-items:baseline;margin:48px 0 0"><h3 class="surtitre" style="margin:0">' + L('Cours à maîtriser', 'Course material to master') + '</h3><span style="font-family:var(--sans);font-size:13px;color:#5f6573">' + n + L(' sur ', ' of ') + e.sections.length + '</span></div>' +
      '<div style="height:3px;background:#eceef2;border-radius:2px;margin:12px 0 4px;overflow:hidden"><div style="height:3px;background:#2448c7;width:' + Math.round(100 * n / Math.max(1, e.sections.length)) + '%"></div></div><div>';
    e.sections.forEach(function (s) {
      html += '<label style="display:flex;gap:14px;align-items:center;padding:13px 0;border-bottom:1px solid #eceef2;font-family:var(--sans);font-size:15px;cursor:pointer">' +
        '<input type="checkbox" data-s="' + esc(s.num) + '"' + (done[s.num] ? ' checked' : '') + ' style="accent-color:#2448c7;width:18px;height:18px">' +
        '<span style="flex:1"><span style="color:#8a8f9b;margin-right:8px">' + esc(s.aff || s.num) + '</span>' + esc(s.titre) + '</span><a href="' + s.url + '" style="font-size:13px">' + L('Lire', 'Read') + ' →</a></label>';
    });
    html += '</div></div><aside style="flex:1 1 280px;max-width:360px">';
    if (e.refaire && e.refaire.length) {
      html += '<h3 class="surtitre" style="margin-top:0">' + L('Démonstrations à savoir refaire', 'Proofs you should be able to reproduce') + '</h3><ol style="margin:12px 0 0;padding-left:20px;font-size:16px;line-height:24px">' +
        e.refaire.map(function (r) { return '<li style="margin-bottom:10px"><a href="' + r.url + '" style="color:#16181d;border-bottom:1px solid #d6d9e0">' + esc(r.titre) + '</a><div style="font-family:var(--sans);font-size:12.5px;line-height:18px;color:#8a8f9b;margin-top:2px">' + esc(r.page) + '</div></li>'; }).join('') + '</ol>';
    }
    var fl = e.alternance && e.flash_paires ? (pair ? e.flash_paires : e.flash_impaires) : e.flash;
    if (fl && fl.length) {
      html += '<h3 class="surtitre"' + (e.refaire && e.refaire.length ? '' : ' style="margin-top:0"') + '>' + L('Entraînement conseillé', 'Recommended practice') + '</h3><div style="margin-top:8px">' +
        fl.map(function (k) { var f = D.flash[k]; return f ? '<a href="' + f.page + '?flash=' + k + '#flash-' + k + '" style="display:flex;justify-content:space-between;gap:10px;padding:10px 0;border-bottom:1px solid #eceef2;color:#16181d;font-family:var(--sans);font-size:15px;line-height:22px"><span>' + esc(f.titre) + '</span><span style="color:#2448c7">→</span></a>' : ''; }).join('') + '</div>';
    }
    var nq = 0, np = 0;
    (D.comprehension || []).forEach(function (c) {
      var secs = e.alternance ? (pair ? e.chapitres_paires : e.chapitres_impaires) || [] : (e.sections || []).map(function (s) { return s.num; });
      if (secs.some(function (s) { return c.num === s || c.num.indexOf(s + '.') === 0; })) { nq += c.n; np++; }
    });
    if (nq) html += '<h3 class="surtitre">' + L('Questions de compréhension', 'Comprehension questions') + '</h3><a href="exercices.html?type=' + encodeURIComponent(L('Compréhension', 'Comprehension')) + '&epreuve=' + encodeURIComponent(e.alternance ? (pair ? L('DM paire', 'DM even year') : L('DM impaire', 'DM odd year')) : e.titre) + '" style="display:flex;justify-content:space-between;gap:10px;padding:10px 0;border-bottom:1px solid #eceef2;color:#16181d;font-family:var(--sans);font-size:15px;line-height:22px"><span>' + (EN ? nq + ' questions on ' + np + ' syllabus pages' : nq + ' questions sur ' + np + ' pages du programme') + '</span><span style="color:#2448c7">→</span></a>';
    html += '</aside></div>';
    app.innerHTML = html;
  }
  app.addEventListener('click', function (ev) {
    var t = ev.target.closest('[data-t]');
    if (t) { cur = t.getAttribute('data-t'); history.replaceState(null, '', '#' + cur); draw(); return; }
    if (ev.target.closest('[data-blanc]')) {
      var e = EP.filter(function (x) { return x.id === cur; })[0];
      var pool = e.exos.slice(), pick = [];
      while (pick.length < e.tirage && pool.length) pick.push(pool.splice(Math.floor(Math.random() * pool.length), 1)[0]);
      document.getElementById('blanc-res').innerHTML = pick.map(function (code, i) {
        var x = exoInfo(code), s = ECO.randomSeed();
        return '<a href="' + gen(code, s, x.q) + '" target="_blank" rel="noopener">' + L('Exercice ', 'Exercise ') + (i + 1) + L(' : ', ': ') + esc(x.titre) + ' · seed ' + s + ' ↗</a>';
      }).join('');
    }
  });
  app.addEventListener('change', function (ev) {
    var c = ev.target.closest('input[data-s]');
    if (!c) return;
    var d = store(cur) || {}; d[c.getAttribute('data-s')] = c.checked; store(cur, d); draw();
  });
  window.addEventListener('hashchange', function () { var h = location.hash.slice(1); if (EP.some(function (e) { return e.id === h; })) { cur = h; draw(); } });
  draw();
})();
