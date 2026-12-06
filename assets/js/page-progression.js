/* Page « Ma progression » : pages lues et questions réussies, gardées dans le navigateur (localStorage) */
(function () {
  'use strict';
  var D = window.ECO_DONNEES, ECO = window.ECO, esc = ECO.esc, L = ECO.L;
  var app = document.getElementById('progression-app');
  if (!app || !D || !ECO.prog) return;
  function pct(a, b) { return b ? Math.round(100 * a / b) : 0; }
  function barre(a, b) {
    return '<span class="pg-barre" role="img" aria-label="' + pct(a, b) + ' %"><span style="width:' + pct(a, b) + '%"></span></span>';
  }
  function titre(t) { return esc(String(t).replace(/\$([^$]*)\$/g, '$1').replace(/\\emph\{([^}]*)\}/g, '$1')); }
  function draw() {
    var P = ECO.prog.lire();
    var lues = P.pages, qcm = P.qcm;
    var reussies = {};
    Object.keys(qcm).forEach(function (k) { if (qcm[k] === 1) { var u = k.split('#')[0]; reussies[u] = (reussies[u] || 0) + 1; } });
    var parCours = {};
    (D.pages || []).forEach(function (p) {
      var c = parCours[p.c] = parCours[p.c] || { pages: 0, lues: 0, q: 0, ok: 0, chap: {}, ordre: [] };
      if (!c.chap[p.ch]) { c.chap[p.ch] = { titre: '', pages: 0, lues: 0, q: 0, ok: 0, url: p.u }; c.ordre.push(p.ch); }
      var ch = c.chap[p.ch];
      if (p.v === 'chapter') { ch.titre = p.t; ch.url = p.u; }
      c.pages++; ch.pages++;
      if (lues[p.u]) { c.lues++; ch.lues++; }
    });
    (D.comprehension || []).forEach(function (q) {
      var c = parCours[q.cours]; if (!c) return;
      var u = q.url.split('#')[0], ok = Math.min(reussies[u] || 0, q.n);
      c.q += q.n; c.ok += ok;
      var ch = c.chap[q.chap] || c.chap[String(q.aff || '').split('.')[0]];
      if (ch) { ch.q += q.n; ch.ok += ok; }
    });
    var interro = {};
    (D.interros || []).forEach(function (x) { interro[x.cours + '|' + x.ch] = x.u; });
    /* questions à revoir : dernière réponse fausse, rangées par cours et par chapitre */
    var aRevoir = {}, nRevoir = 0, info = {};
    (D.pages || []).forEach(function (p) { info[p.u] = p; });
    Object.keys(qcm).forEach(function (k) {
      if (qcm[k] !== 0) return;
      var p = info[k.split('#')[0]]; if (!p) return;
      var g = aRevoir[p.c + '|' + p.ch] = aRevoir[p.c + '|' + p.ch] || { c: p.c, ch: p.ch, n: 0, pages: {} };
      g.n++; nRevoir++; g.pages[p.u] = (g.pages[p.u] || 0) + 1;
    });
    var html = '<p class="pg-intro">' + L('Votre progression est enregistrée dans ce navigateur seulement : une page est comptée comme lue lorsque vous en atteignez la fin, ou lorsque vous la marquez comme lue ; une question est comptée comme réussie dès que vous y avez répondu juste. Rien n’est envoyé à un serveur.',
      'Your progress is stored in this browser only: a page counts as read when you reach its end, or when you mark it as read; a question counts as answered correctly as soon as you have answered it right. Nothing is sent to a server.') + '</p>';
    Object.keys(D.cours).forEach(function (k) {
      var c = parCours[k]; if (!c) return;
      html += '<section class="pg-cours"><h2>' + esc(D.cours[k]) + '</h2>' +
        '<div class="pg-total"><div><span class="pg-lib">' + L('Pages lues', 'Pages read') + '</span> <strong>' + c.lues + '</strong> / ' + c.pages + ' ' + barre(c.lues, c.pages) + '</div>' +
        '<div><span class="pg-lib">' + L('Questions réussies', 'Questions answered correctly') + '</span> <strong>' + c.ok + '</strong> / ' + c.q + ' ' + barre(c.ok, c.q) + '</div></div>' +
        '<details class="pg-detail"><summary>' + L('Détail par chapitre', 'Breakdown by chapter') + '</summary><table class="pg-table"><thead><tr><th>' + L('Chapitre', 'Chapter') + '</th><th>' + L('Pages lues', 'Pages read') + '</th><th>' + L('Questions réussies', 'Correct answers') + '</th><th><span class="pg-cache">' + L('Interrogation', 'Quiz') + '</span></th></tr></thead><tbody>' +
        c.ordre.map(function (n) {
          var ch = c.chap[n];
          return '<tr><td><a href="' + ch.url + '">' + esc(n) + (ch.titre ? ' · ' + titre(ch.titre) : '') + '</a></td><td>' + ch.lues + ' / ' + ch.pages + ' ' + barre(ch.lues, ch.pages) + '</td><td>' + (ch.q ? ch.ok + ' / ' + ch.q + ' ' + barre(ch.ok, ch.q) : '–') + '</td><td>' + (interro[k + '|' + n] ? '<a href="' + interro[k + '|' + n] + '">' + L('S’interroger', 'Take the quiz') + '</a>' : '') + '</td></tr>';
        }).join('') + '</tbody></table></details></section>';
    });
    html += '<section class="pg-cours" id="a-revoir"><h2>' + L('Questions à revoir', 'Questions to review') + '</h2>' + (nRevoir
      ? '<p class="pg-lib">' + L('Les questions dont la dernière réponse était fausse. Une bonne réponse les retire de la liste.', 'The questions whose last answer was wrong. A correct answer removes them from the list.') + '</p><ul class="pg-revoir">' +
        Object.keys(aRevoir).map(function (g) {
          var x = aRevoir[g], u = interro[g];
          return '<li><span class="pg-rv-t"><strong>' + esc(D.cours[x.c] || '') + ' · ' + L('chapitre ', 'chapter ') + esc(x.ch) + '</strong> · ' + x.n + ' ' + L(x.n > 1 ? 'questions' : 'question', x.n > 1 ? 'questions' : 'question') +
            ' <span class="pg-lib">(' + Object.keys(x.pages).map(function (pu) { return '<a href="' + pu + '#comprehension">' + esc(info[pu].n) + '</a>'; }).join(', ') + ')</span></span>' +
            (u ? '<a class="bouton-lu" href="' + u + '?revoir=1">' + L('Les refaire', 'Redo them') + '</a>' : '') + '</li>';
        }).join('') + '</ul>'
      : '<p class="pg-lib">' + L('Aucune question à revoir.', 'No question to review.') + '</p>') + '</section>';
    var recentes = Object.keys(lues).sort(function (a, b) { return lues[b] - lues[a]; }).slice(0, 8);
    var info = {}; (D.pages || []).forEach(function (p) { info[p.u] = p; });
    html += '<section class="pg-cours"><h2>' + L('Dernières pages lues', 'Last pages read') + '</h2>' + (recentes.length ? '<ul class="pg-recentes">' + recentes.map(function (u) {
      var p = info[u]; if (!p) return '';
      return '<li><a href="' + u + '">' + esc(p.n) + ' · ' + titre(p.t) + '</a> <span class="pg-lib">' + esc(D.cours[p.c] || '') + ' · ' + new Date(lues[u]).toLocaleDateString(ECO.EN ? 'en-GB' : 'fr-FR') + '</span></li>';
    }).join('') + '</ul>' : '<p class="pg-lib">' + L('Aucune page lue pour l’instant.', 'No page read yet.') + '</p>') + '</section>';
    html += '<p><button type="button" class="ap-bouton ap-danger pg-effacer" style="margin-left:0">' + L('Réinitialiser ma progression', 'Reset my progress') + '</button></p>';
    app.innerHTML = html;
    var b = app.querySelector('.pg-effacer'), arme = false;
    b.addEventListener('click', function () {
      if (!arme) { arme = true; b.textContent = L('Confirmer l’effacement', 'Confirm clearing'); return; }
      ECO.prog.effacer(); draw();
    });
  }
  draw();
})();
