/* Tables statistiques : lecture d'une cellule au clic.
   Chaque table porte data-loi (normale, student, fisher, khi2, dw), éventuellement data-alpha, et
   data-lecture (identifiant du paragraphe où s'affiche la lecture). Pour Durbin-Watson, la sélection
   porte sur la paire (d_L, d_U) de la colonne k choisie. */
(function () {
  'use strict';
  var EN = (document.documentElement.lang || '').indexOf('en') === 0;
  function m(tex) {
    if (window.katex) {
      try { return window.katex.renderToString(tex, { throwOnError: false }); } catch (e) { /* texte brut */ }
    }
    return '<i>' + tex + '</i>';
  }
  function dec(s) { var i = s.indexOf('.'); return i < 0 ? 0 : s.length - i - 1; }
  function compl(s) { return (1 - parseFloat(s)).toFixed(Math.max(dec(s), 2)); }
  function pct(a) { var v = parseFloat(a) * 100; return (Math.round(v * 100) / 100).toString().replace('.', EN ? '.' : ',') + (EN ? '%' : ' %'); }
  function ddl(n) { return n === '1' ? (EN ? 'degree' : 'degré') : (EN ? 'degrees' : 'degrés'); }
  function estNombre(c) { return c && /^\s*-?\d+(\.\d+)?\s*$/.test(c.textContent); }

  var PHRASES = {
    normale: function (r, c, v) {
      var x = (parseFloat(r) + parseFloat(c)).toFixed(2), q = compl(v);
      return EN
        ? 'Selected cell: at the intersection of row ' + r + ' and column ' + c + ', one reads ' + v + '. If ' + m('U') + ' follows the ' + m('\\mathcal N(0,1)') + ' distribution, then ' + m('\\mathbb P(U\\leq ' + x + ')\\approx ' + v) + ', or equivalently ' + m('\\mathbb P(U>' + x + ')\\approx ' + q) + '. By symmetry, ' + m('\\mathbb P(U\\leq -' + x + ')\\approx ' + q) + '.'
        : 'Cellule sélectionnée : au croisement de la ligne ' + r + ' et de la colonne ' + c + ', on lit ' + v + '. Si ' + m('U') + ' suit la loi ' + m('\\mathcal N(0,1)') + ', alors ' + m('\\mathbb P(U\\leq ' + x + ')\\approx ' + v) + ', soit encore ' + m('\\mathbb P(U>' + x + ')\\approx ' + q) + '. Par symétrie, ' + m('\\mathbb P(U\\leq -' + x + ')\\approx ' + q) + '.';
    },
    student: function (r, c, v) {
      var q = compl(c);
      return EN
        ? 'Selected cell: at the intersection of row ' + m('n=' + r) + ' and column ' + m('\\alpha=' + c) + ', one reads ' + v + '. If ' + m('T') + ' follows a Student distribution with ' + r + ' ' + ddl(r) + ' of freedom, then ' + m('\\mathbb P(T\\geq ' + v + ')\\approx ' + c) + ', or equivalently ' + m('\\mathbb P(T<' + v + ')\\approx ' + q) + '. In a two-sided test at the ' + pct(2 * parseFloat(c)) + ' level, the null hypothesis is rejected if ' + m('|T|\\geq ' + v) + '.'
        : 'Cellule sélectionnée : au croisement de la ligne ' + m('n=' + r) + ' et de la colonne ' + m('\\alpha=' + c) + ', on lit ' + v + '. Si ' + m('T') + ' suit une loi de Student à ' + r + ' ' + ddl(r) + ' de liberté, alors ' + m('\\mathbb P(T\\geq ' + v + ')\\approx ' + c) + ', soit encore ' + m('\\mathbb P(T<' + v + ')\\approx ' + q) + '. Dans un test bilatéral au risque de ' + pct(2 * parseFloat(c)) + ', on rejette l’hypothèse nulle si ' + m('|T|\\geq ' + v) + '.';
    },
    khi2: function (r, c, v) {
      var q = compl(c);
      return EN
        ? 'Selected cell: at the intersection of row ' + m('n=' + r) + ' and column ' + m('\\alpha=' + c) + ', one reads ' + v + '. If ' + m('K') + ' follows a ' + m('\\chi^2') + ' distribution with ' + r + ' ' + ddl(r) + ' of freedom, then ' + m('\\mathbb P(K\\geq ' + v + ')\\approx ' + c) + ', or equivalently ' + m('\\mathbb P(K<' + v + ')\\approx ' + q) + '.'
        : 'Cellule sélectionnée : au croisement de la ligne ' + m('n=' + r) + ' et de la colonne ' + m('\\alpha=' + c) + ', on lit ' + v + '. Si ' + m('K') + ' suit une loi du ' + m('\\chi^2') + ' à ' + r + ' ' + ddl(r) + ' de liberté, alors ' + m('\\mathbb P(K\\geq ' + v + ')\\approx ' + c) + ', soit encore ' + m('\\mathbb P(K<' + v + ')\\approx ' + q) + '.';
    },
    fisher: function (r, c, v, a) {
      var q = compl(a);
      return EN
        ? 'Selected cell: at the intersection of row ' + m('n_D=' + r) + ' and column ' + m('n_N=' + c) + ', one reads ' + v + '. If ' + m('F') + ' follows a Fisher distribution with ' + c + ' ' + ddl(c) + ' of freedom in the numerator and ' + r + ' in the denominator, then ' + m('\\mathbb P(F\\geq ' + v + ')\\approx ' + a) + ', or equivalently ' + m('\\mathbb P(F<' + v + ')\\approx ' + q) + '. In a Fisher test at the ' + pct(a) + ' level, the null hypothesis is rejected if the statistic exceeds ' + v + '.'
        : 'Cellule sélectionnée : au croisement de la ligne ' + m('n_D=' + r) + ' et de la colonne ' + m('n_N=' + c) + ', on lit ' + v + '. Si ' + m('F') + ' suit une loi de Fisher à ' + c + ' ' + ddl(c) + ' de liberté au numérateur et ' + r + ' au dénominateur, alors ' + m('\\mathbb P(F\\geq ' + v + ')\\approx ' + a) + ', soit encore ' + m('\\mathbb P(F<' + v + ')\\approx ' + q) + '. Dans un test de Fisher au risque de ' + pct(a) + ', on rejette l’hypothèse nulle si la statistique dépasse ' + v + '.';
    },
    dw: function (n, k, dl, du, a) {
      var L = parseFloat(dl), U = parseFloat(du), f = function (x) { return x.toFixed(3); };
      var vk = k === '1' ? (EN ? 'explanatory variable' : 'variable explicative') : (EN ? 'explanatory variables' : 'variables explicatives');
      return EN
        ? 'Selected pair: for ' + m('n=' + n) + ' observations and ' + m('k=' + k) + ' ' + vk + ', at the ' + pct(a) + ' level, one reads ' + m('d_L=' + dl) + ' and ' + m('d_U=' + du) + '. Positive first-order autocorrelation is concluded if ' + m('\\text{DW}<' + dl) + ', negative autocorrelation if ' + m('\\text{DW}>' + f(4 - L)) + ', and no autocorrelation if ' + m(du + '<\\text{DW}<' + f(4 - U)) + '. Between ' + dl + ' and ' + du + ', and between ' + f(4 - U) + ' and ' + f(4 - L) + ', the test is inconclusive.'
        : 'Paire sélectionnée : pour ' + m('n=' + n) + ' observations et ' + m('k=' + k) + ' ' + vk + ', au risque de ' + pct(a) + ', on lit ' + m('d_L=' + dl) + ' et ' + m('d_U=' + du) + '. On conclut à une autocorrélation positive d’ordre 1 si ' + m('\\text{DW}<' + dl) + ', à une autocorrélation négative si ' + m('\\text{DW}>' + f(4 - L)) + ', et à l’absence d’autocorrélation si ' + m(du + '<\\text{DW}<' + f(4 - U)) + '. Entre ' + dl + ' et ' + du + ', ainsi qu’entre ' + f(4 - U) + ' et ' + f(4 - L) + ', le test ne permet pas de conclure.';
    }
  };

  document.querySelectorAll('table.stat').forEach(function (t) {
    var loi = t.getAttribute('data-loi'), alpha = t.getAttribute('data-alpha') || '';
    var sortie = document.getElementById(t.getAttribute('data-lecture'));
    var rows = [].slice.call(t.rows);
    var h = 0;
    while (h < rows.length && !(estNombre(rows[h].cells[0]) && rows[h].cells.length > 1 && estNombre(rows[h].cells[1]))) h++;
    if (h === 0 || h >= rows.length) return;
    for (var i = 0; i < h; i++) rows[i].classList.add('entete-stat');
    t.classList.add('cliquable');
    var marques = [];
    function marque(c, cl) { if (c) { c.classList.add(cl); marques.push([c, cl]); } }
    function efface() { marques.forEach(function (x) { x[0].classList.remove(x[1]); }); marques = []; }
    function choisit(ri, ci) {
      efface();
      var r = rows[ri], ent = rows[h - 1], cols;
      if (loi === 'dw') {
        var k = Math.ceil(ci / 2);
        cols = [2 * k - 1, 2 * k];
        if (h >= 2) marque(rows[h - 2].cells[k], 'sel-h');
      } else {
        cols = [ci];
      }
      cols.forEach(function (c) {
        marque(r.cells[c], 'sel');
        marque(ent.cells[c], 'sel-h');
        for (var i = h; i < rows.length; i++) if (i !== ri) marque(rows[i].cells[c], 'sel-c');
      });
      marque(r.cells[0], 'sel-h');
      if (loi === 'dw') { marque(r.cells[cols[0]], 'sel-g'); marque(r.cells[cols[1]], 'sel-d'); }
      for (var j = 1; j < r.cells.length; j++) if (cols.indexOf(j) < 0) marque(r.cells[j], 'sel-c');
      var lab = r.cells[0].textContent.trim();
      var txt;
      if (loi === 'dw') {
        var kk = (rows[h - 2] && rows[h - 2].cells[Math.ceil(ci / 2)]) ? (rows[h - 2].cells[Math.ceil(ci / 2)].textContent.match(/\d+/) || [Math.ceil(ci / 2)])[0] : String(Math.ceil(ci / 2));
        txt = PHRASES.dw(lab, kk, r.cells[cols[0]].textContent.trim(), r.cells[cols[1]].textContent.trim(), alpha);
      } else {
        txt = PHRASES[loi](lab, ent.cells[ci].textContent.trim(), r.cells[ci].textContent.trim(), alpha);
      }
      if (sortie) {
        sortie.innerHTML = txt; sortie.classList.add('remplie');
        document.querySelectorAll('p.lecture-table.active').forEach(function (x) { x.classList.remove('active'); });
        sortie.classList.add('active');
      }
    }
    t.addEventListener('click', function (e) {
      var c = e.target.closest('td, th');
      if (!c || !t.contains(c)) return;
      var ri = rows.indexOf(c.parentNode), ci = c.cellIndex;
      if (ri < h || ci < 1 || !estNombre(c)) return;
      choisit(ri, ci);
    });
  });
})();
