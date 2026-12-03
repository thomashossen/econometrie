/* Figures interactives du cours */
(function () {
  'use strict';
  var ECO = window.ECO, S = ECO.stats, fr = S.fr;
  var NS = 'http://www.w3.org/2000/svg';
  function el(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function txt(parent, x, y, s, anchor, extra) {
    var t = el('text', Object.assign({ x: x, y: y, 'font-size': 12, fill: '#8a8f9b', 'font-family': 'Inter, sans-serif', 'text-anchor': anchor || 'middle' }, extra || {}), parent);
    t.textContent = s; return t;
  }
  function cotes(box, html) { var d = document.createElement('div'); d.className = 'fi-cotes'; d.innerHTML = html; box.appendChild(d); return d; }
  function caption(fig, s) { var c = document.createElement('figcaption'); c.innerHTML = s; fig.appendChild(c); }

  var F = {};

  /* ---- Somme des carrés des résidus selon la pente (données salaire / scolarité) ---- */
  F['mco-carres'] = function (fig) {
    var X = [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18];
    var Y = [4.4567, 5.77, 5.9787, 7.3317, 7.3182, 6.5844, 7.8182, 7.8351, 11.0223, 10.6738, 10.8361, 13.615, 13.531];
    var mx = 12, my = Y.reduce(function (a, b) { return a + b; }, 0) / 13, bhat = 0.72410, scrMin = 9.6928;
    var px = function (x) { return 40 + (x - 5) * 30; }, py = function (y) { return 20 + (15 - y) * 30; };
    var grid = document.createElement('div'); grid.className = 'fi-grille'; fig.appendChild(grid);
    var svg = el('svg', { viewBox: '0 0 480 410', class: 'fi-graphe', role: 'img', 'aria-label': 'Nuage de points, droite et carrés des résidus' }, grid);
    [4, 6, 8, 10, 12, 14].forEach(function (v) { el('line', { x1: 40, x2: 460, y1: py(v), y2: py(v), stroke: '#f0f1f4' }, svg); txt(svg, 32, py(v) + 4, v, 'end'); });
    [6, 8, 10, 12, 14, 16, 18].forEach(function (v) { txt(svg, px(v), 400, v); });
    var defs = el('defs', {}, svg), cp = el('clipPath', { id: 'zone-mco' }, defs); el('rect', { x: 40, y: 20, width: 420, height: 360 }, cp);
    var g = el('g', { 'clip-path': 'url(#zone-mco)' }, svg);
    var sq = X.map(function () { return el('rect', { fill: 'rgba(232,163,61,.18)', stroke: 'rgba(217,142,4,.55)' }, g); });
    var line = el('line', { stroke: '#2448c7', 'stroke-width': 2.5 }, g);
    X.forEach(function (x, i) { el('circle', { cx: px(x), cy: py(Y[i]), r: 4.5, fill: '#16181d' }, svg); });
    el('circle', { cx: px(mx), cy: py(my), r: 6.5, fill: '#fff', stroke: '#2448c7', 'stroke-width': 2.5 }, svg);
    var c = cotes(grid, '<div class="fi-petit">Somme des carrés des résidus</div><div class="fi-grand" data-scr></div>' +
      '<svg viewBox="0 0 240 120" style="width:100%;max-width:240px;height:auto;margin-top:8px" aria-hidden="true"><path data-curve fill="none" stroke="#c9ccd4" stroke-width="2"></path><circle data-dot r="5" fill="#2448c7"></circle><line x1="20" y1="110" x2="232" y2="110" stroke="#e7e9ee"></line></svg>' +
      '<label>Pente b = <strong data-b></strong><input type="range" min="20" max="120" step="1" value="45" aria-label="Pente de la droite"></label>' +
      '<button type="button" class="lien-bouton">Placer la droite des MCO →</button>');
    var cx = function (b) { return 20 + (b - 0.2) * 212; }, cy = function (s) { return 108 - s * 1.6; };
    var d = '';
    for (var k = 0; k <= 50; k++) { var bb = 0.2 + k / 50; d += (k ? 'L' : 'M') + cx(bb).toFixed(1) + ' ' + cy(scrMin + 182 * Math.pow(bb - bhat, 2)).toFixed(1); }
    c.querySelector('[data-curve]').setAttribute('d', d);
    var inp = c.querySelector('input'), dot = c.querySelector('[data-dot]');
    function update() {
      var b = Number(inp.value) / 100;
      var fit = function (x) { return my + b * (x - mx); };
      line.setAttribute('x1', px(5)); line.setAttribute('x2', px(19)); line.setAttribute('y1', py(fit(5))); line.setAttribute('y2', py(fit(19)));
      var scr = 0;
      X.forEach(function (x, i) {
        var f = fit(x), e = Y[i] - f, w = Math.abs(e) * 30; scr += e * e;
        sq[i].setAttribute('x', px(x)); sq[i].setAttribute('y', py(Math.max(Y[i], f))); sq[i].setAttribute('width', w); sq[i].setAttribute('height', w);
      });
      var near = Math.abs(b - 0.72) < 0.006;
      var s = c.querySelector('[data-scr]'); s.textContent = fr(scr, 2); s.style.color = near ? '#1f7a4d' : '#16181d';
      c.querySelector('[data-b]').textContent = fr(b, 2);
      dot.setAttribute('cx', cx(b)); dot.setAttribute('cy', cy(scr));
    }
    inp.addEventListener('input', update);
    c.querySelector('button').addEventListener('click', function () { inp.value = 72; update(); });
    update();
    caption(fig, 'Salaire horaire en fonction des années de scolarité (13 individus, données du chapitre 2). La droite pivote autour du point moyen ; chaque carré a pour côté un résidu. Le minimum est atteint pour b̂ ≈ 0,724, avec â ≈ −0,014 et R² ≈ 0,908.');
  };

  /* ---- Corrélation et R² ---- */
  F['r2-nuage'] = function (fig) {
    var R = S.rng(20240917), n = 60, Z1 = [], Z2 = [];
    for (var i = 0; i < n; i++) { Z1.push(R.normal()); Z2.push(R.normal()); }
    // orthogonalise Z2 par rapport à Z1 pour que r affiché soit exact
    var m1 = Z1.reduce(function (a, b) { return a + b; }) / n, m2 = Z2.reduce(function (a, b) { return a + b; }) / n;
    Z1 = Z1.map(function (v) { return v - m1; }); Z2 = Z2.map(function (v) { return v - m2; });
    var s11 = Z1.reduce(function (a, v) { return a + v * v; }, 0), s12 = Z1.reduce(function (a, v, i) { return a + v * Z2[i]; }, 0);
    Z2 = Z2.map(function (v, i) { return v - s12 / s11 * Z1[i]; });
    var s22 = Z2.reduce(function (a, v) { return a + v * v; }, 0);
    Z1 = Z1.map(function (v) { return v / Math.sqrt(s11 / n); }); Z2 = Z2.map(function (v) { return v / Math.sqrt(s22 / n); });
    var grid = document.createElement('div'); grid.className = 'fi-grille'; fig.appendChild(grid);
    var svg = el('svg', { viewBox: '0 0 420 420', class: 'fi-graphe', role: 'img', 'aria-label': 'Nuage de points et droite de régression' }, grid);
    var p = function (v) { return 210 + v * 62; };
    el('line', { x1: 20, x2: 400, y1: 210, y2: 210, stroke: '#eceef2' }, svg); el('line', { y1: 20, y2: 400, x1: 210, x2: 210, stroke: '#eceef2' }, svg);
    var pts = Z1.map(function () { return el('circle', { r: 4, fill: '#16181d', 'fill-opacity': 0.8 }, svg); });
    var line = el('line', { stroke: '#2448c7', 'stroke-width': 2.5 }, svg);
    var c = cotes(grid, '<div class="fi-petit">Coefficient de corrélation r</div><div class="fi-grand" data-r></div><div class="fi-petit" style="margin-top:14px">Coefficient de détermination R² = r²</div><div class="fi-grand" data-r2></div>' +
      '<label>Corrélation visée<input type="range" min="-99" max="99" value="70" aria-label="Corrélation"></label>');
    var inp = c.querySelector('input');
    function update() {
      var r = Number(inp.value) / 100, s = Math.sqrt(1 - r * r);
      Z1.forEach(function (x, i) { var y = r * x + s * Z2[i]; pts[i].setAttribute('cx', p(x)); pts[i].setAttribute('cy', 420 - p(y)); });
      line.setAttribute('x1', p(-3)); line.setAttribute('x2', p(3)); line.setAttribute('y1', 420 - p(-3 * r)); line.setAttribute('y2', 420 - p(3 * r));
      c.querySelector('[data-r]').textContent = fr(r, 2); c.querySelector('[data-r2]').textContent = fr(r * r, 2);
    }
    inp.addEventListener('input', update); update();
    caption(fig, 'Soixante observations simulées, variables centrées réduites. Dans le modèle linéaire simple, la pente des MCO vaut r et le R² est le carré du coefficient de corrélation : un nuage très dispersé peut avoir une pente nette et un R² faible.');
  };

  /* ---- Densité, région de rejet et p-value ---- */
  function testFigure(fig, kind) {
    var grid = document.createElement('div'); grid.className = 'fi-grille'; fig.appendChild(grid);
    var W = 480, Hh = 260, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + (Hh + 30), class: 'fi-graphe', role: 'img', 'aria-label': 'Densité de la loi sous l’hypothèse nulle et région de rejet' }, grid);
    svg.style.maxWidth = '520px';
    var zone = el('path', { fill: 'rgba(179,38,30,.18)', stroke: 'none' }, svg);
    var curve = el('path', { fill: 'none', stroke: '#16181d', 'stroke-width': 2 }, svg);
    el('line', { x1: 20, x2: W - 20, y1: Hh, y2: Hh, stroke: '#c9ccd4' }, svg);
    var obs = el('line', { stroke: '#2448c7', 'stroke-width': 2.5 }, svg);
    var crit = [el('line', { stroke: '#b3261e', 'stroke-dasharray': '4 4' }, svg), el('line', { stroke: '#b3261e', 'stroke-dasharray': '4 4' }, svg)];
    var labs = el('g', {}, svg);
    var html = kind === 't'
      ? '<label>Degrés de liberté : <strong data-v="df"></strong><input type="range" min="1" max="60" value="20" data-k="df"></label>' +
        '<label>Statistique observée t : <strong data-v="t"></strong><input type="range" min="-450" max="450" value="210" data-k="t"></label>' +
        '<label>Test <select data-k="side"><option value="2">bilatéral</option><option value="1">unilatéral à droite</option><option value="-1">unilatéral à gauche</option></select></label>'
      : '<label>Degrés de liberté du numérateur q : <strong data-v="d1"></strong><input type="range" min="1" max="10" value="3" data-k="d1"></label>' +
        '<label>Degrés de liberté du dénominateur : <strong data-v="d2"></strong><input type="range" min="5" max="120" value="40" data-k="d2"></label>' +
        '<label>Statistique observée F : <strong data-v="f"></strong><input type="range" min="0" max="800" value="320" data-k="f"></label>';
    html += '<label>Niveau du test <select data-k="alpha"><option value="0.05">5 %</option><option value="0.01">1 %</option><option value="0.1">10 %</option></select></label>' +
      '<div class="fi-petit" style="margin-top:16px">p-value</div><div class="fi-grand" data-p></div><div data-dec style="font-size:15px;margin-top:4px"></div>';
    var c = cotes(grid, html);
    function v(k) { return c.querySelector('[data-k="' + k + '"]').value; }
    function update() {
      var alpha = Number(v('alpha')), pv, xs = [], dens, q1, q2 = null, stat, lo, hi;
      if (kind === 't') {
        var df = Number(v('df')), side = Number(v('side')); stat = Number(v('t')) / 100;
        lo = -5; hi = 5; dens = function (x) { return S.studentPdf(x, df); };
        if (side === 2) { q1 = S.studentQ(1 - alpha / 2, df); q2 = -q1; pv = 2 * (1 - S.studentCdf(Math.abs(stat), df)); }
        else if (side === 1) { q1 = S.studentQ(1 - alpha, df); pv = 1 - S.studentCdf(stat, df); }
        else { q1 = S.studentQ(alpha, df); pv = S.studentCdf(stat, df); }
        c.querySelector('[data-v="df"]').textContent = df; c.querySelector('[data-v="t"]').textContent = fr(stat, 2);
      } else {
        var d1 = Number(v('d1')), d2 = Number(v('d2')); stat = Number(v('f')) / 100;
        lo = 0; hi = Math.max(6, S.fisherQ(0.995, d1, d2) * 1.05); dens = function (x) { return S.fisherPdf(Math.max(x, 1e-4), d1, d2); };
        q1 = S.fisherQ(1 - alpha, d1, d2); pv = 1 - S.fisherCdf(stat, d1, d2);
        c.querySelector('[data-v="d1"]').textContent = d1; c.querySelector('[data-v="d2"]').textContent = d2; c.querySelector('[data-v="f"]').textContent = fr(stat, 2);
      }
      var N = 240, ymax = 0, pts = [];
      for (var i = 0; i <= N; i++) { var x = lo + (hi - lo) * i / N, y = dens(x); if (!isFinite(y)) y = 0; pts.push([x, y]); ymax = Math.max(ymax, y); }
      ymax = Math.min(ymax, kind === 't' ? 0.45 : 1.2) || 1;
      var X = function (x) { return 20 + (x - lo) / (hi - lo) * (W - 40); }, Y = function (y) { return Hh - Math.min(y, ymax) / ymax * (Hh - 20); };
      curve.setAttribute('d', pts.map(function (q, i) { return (i ? 'L' : 'M') + X(q[0]).toFixed(1) + ' ' + Y(q[1]).toFixed(1); }).join(''));
      var rej = function (x) {
        if (kind === 'f') return x >= q1;
        var side = Number(v('side'));
        if (side === 2) return Math.abs(x) >= q1;
        return side === 1 ? x >= q1 : x <= q1;
      };
      var dz = '', open = false;
      pts.forEach(function (q) {
        if (rej(q[0])) { dz += (open ? 'L' : 'M' + X(q[0]).toFixed(1) + ' ' + Hh + 'L') + X(q[0]).toFixed(1) + ' ' + Y(q[1]).toFixed(1); open = true; }
        else if (open) { dz += 'L' + X(q[0]).toFixed(1) + ' ' + Hh + 'Z'; open = false; }
      });
      if (open) dz += 'L' + X(hi).toFixed(1) + ' ' + Hh + 'Z';
      zone.setAttribute('d', dz);
      [q1, q2].forEach(function (q, k) {
        var l = crit[k];
        if (q === null || q < lo || q > hi) { l.setAttribute('visibility', 'hidden'); return; }
        l.setAttribute('visibility', 'visible'); l.setAttribute('x1', X(q)); l.setAttribute('x2', X(q)); l.setAttribute('y1', 20); l.setAttribute('y2', Hh);
      });
      var sx = Math.max(lo, Math.min(hi, stat));
      obs.setAttribute('x1', X(sx)); obs.setAttribute('x2', X(sx)); obs.setAttribute('y1', 14); obs.setAttribute('y2', Hh);
      while (labs.firstChild) labs.removeChild(labs.firstChild);
      txt(labs, X(sx), Hh + 22, (kind === 't' ? 't = ' : 'F = ') + fr(stat, 2), 'middle', { fill: '#2448c7', 'font-weight': 600 });
      txt(labs, X(q1), 14, 'valeur critique ' + fr(q1, 3), 'middle', { fill: '#b3261e' });
      var pe = c.querySelector('[data-p]'); pe.textContent = pv < 0.0001 ? '< 0,0001' : fr(pv, 4);
      var dec = c.querySelector('[data-dec]');
      dec.textContent = pv < alpha ? 'p-value < α : on rejette (H₀).' : 'p-value ≥ α : on ne rejette pas (H₀).';
      dec.style.color = pv < alpha ? '#b3261e' : '#1f7a4d';
    }
    c.querySelectorAll('input, select').forEach(function (e) { e.addEventListener('input', update); e.addEventListener('change', update); });
    update();
    caption(fig, kind === 't'
      ? 'Densité de la loi de Student sous (H₀). La zone rouge est la région de rejet au niveau choisi ; la p-value est la probabilité, sous (H₀), d’obtenir une statistique au moins aussi extrême que celle observée.'
      : 'Densité de la loi de Fisher sous (H₀). On rejette les contraintes quand F dépasse la valeur critique, c’est-à-dire quand la p-value est inférieure au niveau du test.');
  }
  F['test-student'] = function (fig) { testFigure(fig, 't'); };
  F['test-fisher'] = function (fig) { testFigure(fig, 'f'); };


  /* =====================================================================
     Outils communs aux figures suivantes
     ===================================================================== */
  var NUMFIG = 0;
  var BLEU = '#2448c7', ROUGE = '#b3261e', VERT = '#1f7a4d', ORANGE = '#d98e04', GRIS = '#8a8f9b', NOIR = '#16181d';
  function grille(fig) { var g = document.createElement('div'); g.className = 'fi-grille'; fig.appendChild(g); return g; }
  function repere(parent, o) {
    var w = o.w || 480, h = o.h || 340, ml = o.ml || 44, mr = 14, mt = 14, mb = o.mb || 34;
    var svg = el('svg', { viewBox: '0 0 ' + w + ' ' + h, class: 'fi-graphe', role: 'img', 'aria-label': o.label || '' }, parent);
    var X = function (x) { return ml + (x - o.x[0]) / (o.x[1] - o.x[0]) * (w - ml - mr); };
    var Y = function (y) { return h - mb - (y - o.y[0]) / (o.y[1] - o.y[0]) * (h - mt - mb); };
    (o.yt || []).forEach(function (v) {
      el('line', { x1: ml, x2: w - mr, y1: Y(v), y2: Y(v), stroke: '#f0f1f4' }, svg);
      txt(svg, ml - 6, Y(v) + 4, o.yf ? o.yf(v) : fr(v, 2), 'end');
    });
    (o.xt || []).forEach(function (v) { txt(svg, X(v), h - mb + 18, o.xf ? o.xf(v) : fr(v, 2)); });
    el('line', { x1: ml, x2: w - mr, y1: h - mb, y2: h - mb, stroke: '#c9ccd4' }, svg);
    if (o.xl) txt(svg, w - mr, h - 4, o.xl, 'end');
    if (o.yl) txt(svg, ml, 10, o.yl, 'start');
    var id = 'fi-clip-' + (++NUMFIG);
    var cp = el('clipPath', { id: id }, el('defs', {}, svg));
    el('rect', { x: ml, y: mt, width: w - ml - mr, height: h - mt - mb }, cp);
    var g = el('g', { 'clip-path': 'url(#' + id + ')' }, svg);
    return { svg: svg, g: g, X: X, Y: Y, w: w, h: h, ml: ml, mr: mr, mt: mt, mb: mb };
  }
  function vider(n) { while (n.firstChild) n.removeChild(n.firstChild); }
  function chemin(pts, X, Y) { return pts.map(function (p, i) { return (i ? 'L' : 'M') + X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1); }).join(''); }
  function moyenne(a) { return a.reduce(function (s, v) { return s + v; }, 0) / a.length; }
  function varEmp(a) { var m = moyenne(a); return a.reduce(function (s, v) { return s + (v - m) * (v - m); }, 0) / a.length; }
  function droiteMCO(x, y) {
    var mx = moyenne(x), my = moyenne(y), sxy = 0, sxx = 0;
    x.forEach(function (v, i) { sxy += (v - mx) * (y[i] - my); sxx += (v - mx) * (v - mx); });
    var b = sxy / sxx; return { a: my - b * mx, b: b, mx: mx, my: my, sxx: sxx };
  }
  /* MCO général : X liste de lignes (avec la constante), renvoie b, SCR, SCT */
  function mco(Xr, y) {
    var k = Xr[0].length, A = [], i, j, r;
    for (i = 0; i < k; i++) { A.push([]); for (j = 0; j <= k; j++) A[i].push(0); }
    Xr.forEach(function (row, n) {
      for (i = 0; i < k; i++) { for (j = 0; j < k; j++) A[i][j] += row[i] * row[j]; A[i][k] += row[i] * y[n]; }
    });
    for (i = 0; i < k; i++) {
      var p = i; for (r = i + 1; r < k; r++) if (Math.abs(A[r][i]) > Math.abs(A[p][i])) p = r;
      var t = A[i]; A[i] = A[p]; A[p] = t;
      for (r = 0; r < k; r++) if (r !== i) { var f = A[r][i] / A[i][i]; for (j = i; j <= k; j++) A[r][j] -= f * A[i][j]; }
    }
    var b = A.map(function (row, i2) { return row[k] / row[i2]; });
    var my = moyenne(y), scr = 0, sct = 0;
    Xr.forEach(function (row, n) { var f = 0; for (i = 0; i < k; i++) f += row[i] * b[i]; scr += (y[n] - f) * (y[n] - f); sct += (y[n] - my) * (y[n] - my); });
    return { b: b, scr: scr, sct: sct };
  }
  function phi(z) { return Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI); }
  function Phi(z) {
    var t = 1 / (1 + 0.2316419 * Math.abs(z));
    var d = 0.3989422804014327 * Math.exp(-z * z / 2);
    var p = d * t * (0.319381530 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))));
    return z > 0 ? 1 - p : p;
  }
  function bouton(c, label) { var b = document.createElement('button'); b.type = 'button'; b.className = 'lien-bouton'; b.textContent = label; b.style.marginTop = '16px'; c.appendChild(b); return b; }
  function curseur(c, label, min, max, val, step) {
    var l = document.createElement('label');
    l.innerHTML = label + ' : <strong></strong><input type="range" min="' + min + '" max="' + max + '" value="' + val + '" step="' + (step || 1) + '">';
    c.appendChild(l);
    var inp = l.querySelector('input');
    return { inp: inp, v: function () { return Number(inp.value); }, aff: function (s) { l.querySelector('strong').textContent = s; } };
  }
  function lien(inputs, f) { inputs.forEach(function (i) { i.addEventListener('input', f); i.addEventListener('change', f); }); }
  function graine() { return Math.floor(Math.random() * 1e9) + 1; }

  /* ---- Théorème central limite ---- */
  F['tlc'] = function (fig) {
    var gr = grille(fig);
    var R = repere(gr, { x: [-4, 4], y: [0, 0.75], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [0.2, 0.4, 0.6], label: 'Histogramme des moyennes centrées réduites et densité de la loi normale' });
    var barres = el('g', {}, R.g), courbe = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var pts = []; for (var z = -4; z <= 4.001; z += 0.05) pts.push([z, phi(z)]);
    courbe.setAttribute('d', chemin(pts, R.X, R.Y));
    var c = cotes(gr, '<div class="fi-petit">Taille de chaque échantillon</div><div class="fi-grand" data-n></div>' +
      '<label>Loi de départ <select data-loi><option value="u">uniforme sur [0, 1]</option><option value="e">exponentielle</option><option value="b">Bernoulli de paramètre 0,2</option></select></label>');
    var n = curseur(c, 'n', 1, 60, 1), seed = 7, nouveau = bouton(c, 'Nouveau tirage →');
    var loi = c.querySelector('[data-loi]');
    function update() {
      var R2 = S.rng(seed), N = 3000, h = 0.2, cnt = {}, L = loi.value, nn = n.v();
      var mu = L === 'u' ? 0.5 : L === 'e' ? 1 : 0.2, sd = L === 'u' ? Math.sqrt(1 / 12) : L === 'e' ? 1 : 0.4;
      for (var s = 0; s < N; s++) {
        var m = 0;
        for (var i = 0; i < nn; i++) { var u = R2.u(); m += L === 'u' ? u : L === 'e' ? -Math.log(1 - u) : (u < 0.2 ? 1 : 0); }
        var zz = (m / nn - mu) / (sd / Math.sqrt(nn)), k = Math.floor(zz / h);
        cnt[k] = (cnt[k] || 0) + 1;
      }
      vider(barres);
      Object.keys(cnt).forEach(function (k) {
        var x0 = Number(k) * h, d = cnt[k] / (N * h);
        el('rect', { x: R.X(x0), y: R.Y(Math.min(d, 0.75)), width: R.X(x0 + h) - R.X(x0) - 0.5, height: R.Y(0) - R.Y(Math.min(d, 0.75)), fill: 'rgba(36,72,199,.16)' }, barres);
      });
      c.querySelector('[data-n]').textContent = nn; n.aff(nn);
    }
    lien([n.inp, loi], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'Pour chaque taille n, on tire 3 000 échantillons et l’on trace l’histogramme de leurs moyennes, centrées et réduites. Quelle que soit la loi de départ, l’histogramme se rapproche de la densité de la loi normale centrée réduite (en bleu) quand n augmente.');
  };

  /* ---- Point influent ---- */
  F['point-influent'] = function (fig) {
    var X0 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], Y0 = [3.1, 2.4, 4.0, 4.3, 4.1, 5.6, 5.2, 6.4, 6.1, 7.2];
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 21], y: [0, 16], xt: [0, 5, 10, 15, 20], yt: [0, 4, 8, 12, 16], label: 'Nuage de points avec un point mobile et droites des MCO' });
    var sans = el('line', { stroke: GRIS, 'stroke-width': 2, 'stroke-dasharray': '6 5' }, R.g), avec = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    X0.forEach(function (x, i) { el('circle', { cx: R.X(x), cy: R.Y(Y0[i]), r: 4.5, fill: NOIR }, R.svg); });
    var pt = el('circle', { r: 7, fill: ROUGE }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Pente avec le point rouge</div><div class="fi-grand" data-b1></div><div class="fi-petit">sans lui : <span data-b0></span></div><div class="fi-petit" style="margin-top:12px">Levier du point rouge</div><div class="fi-grand" data-h style="font-size:26px"></div>');
    var cx = curseur(c, 'Abscisse du point rouge', 0, 20, 18, 0.5), cy = curseur(c, 'Ordonnée du point rouge', 0, 16, 2, 0.5);
    var d0 = droiteMCO(X0, Y0);
    sans.setAttribute('x1', R.X(0)); sans.setAttribute('x2', R.X(21)); sans.setAttribute('y1', R.Y(d0.a)); sans.setAttribute('y2', R.Y(d0.a + 21 * d0.b));
    function update() {
      var x = cx.v(), y = cy.v(), d = droiteMCO(X0.concat([x]), Y0.concat([y]));
      avec.setAttribute('x1', R.X(0)); avec.setAttribute('x2', R.X(21)); avec.setAttribute('y1', R.Y(d.a)); avec.setAttribute('y2', R.Y(d.a + 21 * d.b));
      pt.setAttribute('cx', R.X(x)); pt.setAttribute('cy', R.Y(y));
      var h = 1 / 11 + (x - d.mx) * (x - d.mx) / d.sxx;
      c.querySelector('[data-b1]').textContent = fr(d.b, 3); c.querySelector('[data-b0]').textContent = fr(d0.b, 3);
      c.querySelector('[data-h]').textContent = fr(h, 2); cx.aff(fr(x, 1)); cy.aff(fr(y, 1));
    }
    lien([cx.inp, cy.inp], update); update();
    caption(fig, 'Dix points fixes et un point rouge que l’on déplace. Un point éloigné de la moyenne des abscisses a un fort levier : s’il s’écarte de la tendance, il fait pivoter la droite des MCO (en bleu) par rapport à celle estimée sans lui (en pointillés). Un point de faible levier, même aberrant, la déplace peu.');
  };

  /* ---- Théorème de Gauss-Markov ---- */
  F['gauss-markov'] = function (fig) {
    var n = 20, X = []; for (var i = 1; i <= n; i++) X.push(i);
    var mx = moyenne(X), sxx = X.reduce(function (s, v) { return s + (v - mx) * (v - mx); }, 0);
    var gr = grille(fig);
    var R = repere(gr, { x: [0.1, 0.9], y: [0, 14], xt: [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8], label: 'Distributions de deux estimateurs sans biais de la pente' });
    var gA = el('g', {}, R.g), gB = el('g', {}, R.g);
    el('line', { x1: R.X(0.5), x2: R.X(0.5), y1: R.Y(0), y2: R.Y(14), stroke: NOIR, 'stroke-dasharray': '3 4' }, R.svg);
    txt(R.svg, R.X(0.5), 24, 'vraie pente b = 0,5', 'middle', { fill: NOIR });
    var c = cotes(gr, '<div class="fi-petit">Variance observée, MCO</div><div class="fi-grand" data-v1 style="color:#2448c7"></div>' +
      '<div class="fi-petit">Variance observée, pente entre les points extrêmes</div><div class="fi-grand" data-v2 style="color:#d98e04"></div>' +
      '<div class="fi-petit">Moyennes : <span data-m></span></div>');
    var sig = curseur(c, 'Écart-type des perturbations σ', 0.5, 3, 2, 0.1), seed = 11, nouveau = bouton(c, 'Nouveaux échantillons →');
    function histo(g, vals, couleur) {
      vider(g); var h = 0.02, cnt = {};
      vals.forEach(function (v) { var k = Math.floor(v / h); cnt[k] = (cnt[k] || 0) + 1; });
      Object.keys(cnt).forEach(function (k) {
        var x0 = Number(k) * h, d = cnt[k] / (vals.length * h);
        el('rect', { x: R.X(x0), y: R.Y(Math.min(d, 14)), width: R.X(x0 + h) - R.X(x0) - 0.5, height: R.Y(0) - R.Y(Math.min(d, 14)), fill: couleur }, g);
      });
    }
    function update() {
      var R2 = S.rng(seed), s = sig.v(), M = 2000, A = [], B = [];
      for (var m = 0; m < M; m++) {
        var y = X.map(function (x) { return 1 + 0.5 * x + s * R2.normal(); });
        A.push(droiteMCO(X, y).b); B.push((y[n - 1] - y[0]) / (X[n - 1] - X[0]));
      }
      histo(gB, B, 'rgba(217,142,4,.30)'); histo(gA, A, 'rgba(36,72,199,.35)');
      c.querySelector('[data-v1]').textContent = fr(varEmp(A), 4); c.querySelector('[data-v2]').textContent = fr(varEmp(B), 4);
      c.querySelector('[data-m]').textContent = fr(moyenne(A), 3) + ' et ' + fr(moyenne(B), 3); sig.aff(fr(s, 1));
    }
    lien([sig.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, '2 000 échantillons de 20 observations tirés du modèle Y = 1 + 0,5 X + u. Deux estimateurs linéaires sans biais de la pente : celui des MCO (en bleu) et la pente de la droite qui relie les deux points extrêmes (en orange). Tous deux sont centrés sur la vraie valeur, mais celui des MCO est nettement moins dispersé, comme l’affirme le théorème de Gauss-Markov.');
  };

  /* ---- Biais d'omission ---- */
  F['biais-omission'] = function (fig) {
    var n = 200, R0 = S.rng(31), Z1 = [], Z2 = [], E = [];
    for (var i = 0; i < n; i++) { Z1.push(R0.normal()); Z2.push(R0.normal()); E.push(R0.normal()); }
    var gr = grille(fig);
    var R = repere(gr, { x: [-3, 3], y: [-9, 9], xt: [-2, -1, 0, 1, 2], yt: [-8, -4, 0, 4, 8], xl: 'X₁', yl: 'Y', label: 'Nuage de Y en fonction de X₁ et droites estimées' });
    var pts = Z1.map(function () { return el('circle', { r: 3, fill: NOIR, 'fill-opacity': 0.55 }, R.g); });
    var vraie = el('line', { stroke: VERT, 'stroke-width': 2, 'stroke-dasharray': '6 5' }, R.g), simple = el('line', { stroke: ROUGE, 'stroke-width': 2.5 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Pente de X₁ si l’on omet X₂</div><div class="fi-grand" data-s style="color:#b3261e"></div>' +
      '<div class="fi-petit">Pente de X₁ dans le modèle multiple</div><div class="fi-grand" data-m style="color:#1f7a4d;font-size:26px"></div><div class="fi-petit">Vraie valeur : 1</div>');
    var b2 = curseur(c, 'Effet b₂ de la variable omise X₂', -2, 2, 1.5, 0.1), rho = curseur(c, 'Corrélation entre X₁ et X₂', -0.9, 0.9, 0.6, 0.05);
    function update() {
      var r = rho.v(), bb = b2.v();
      var X2 = Z1.map(function (z, i) { return r * z + Math.sqrt(1 - r * r) * Z2[i]; });
      var Y = Z1.map(function (z, i) { return 1 * z + bb * X2[i] + E[i]; });
      Z1.forEach(function (z, i) { pts[i].setAttribute('cx', R.X(z)); pts[i].setAttribute('cy', R.Y(Y[i])); });
      var d = droiteMCO(Z1, Y), m = mco(Z1.map(function (z, i) { return [1, z, X2[i]]; }), Y);
      simple.setAttribute('x1', R.X(-3)); simple.setAttribute('x2', R.X(3)); simple.setAttribute('y1', R.Y(d.a - 3 * d.b)); simple.setAttribute('y2', R.Y(d.a + 3 * d.b));
      vraie.setAttribute('x1', R.X(-3)); vraie.setAttribute('x2', R.X(3)); vraie.setAttribute('y1', R.Y(d.my - 3 - d.mx)); vraie.setAttribute('y2', R.Y(d.my + 3 - d.mx));
      c.querySelector('[data-s]').textContent = fr(d.b, 2); c.querySelector('[data-m]').textContent = fr(m.b[1], 2);
      b2.aff(fr(bb, 1)); rho.aff(fr(r, 2));
    }
    lien([b2.inp, rho.inp], update); update();
    caption(fig, 'Deux cents observations tirées du modèle Y = X₁ + b₂ X₂ + u. En omettant X₂, la pente estimée de X₁ (droite rouge) vaut environ 1 + b₂ × corrélation : elle absorbe l’effet de la variable omise. Le biais disparaît si X₂ n’a pas d’effet (b₂ = 0) ou si elle n’est pas corrélée à X₁. La droite verte en pointillés a la vraie pente.');
  };

  /* ---- Hétéroscédasticité ---- */
  F['heteroscedasticite'] = function (fig) {
    var n = 150, R0 = S.rng(41), X = [], E = [];
    for (var i = 0; i < n; i++) { X.push(1 + 9 * R0.u()); E.push(R0.normal()); }
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 11], y: [-20, 60], xt: [0, 2, 4, 6, 8, 10], yt: [-20, 0, 20, 40, 60], label: 'Nuage de points et enveloppe de la dispersion' });
    var env = el('path', { fill: 'rgba(36,72,199,.08)' }, R.g), pts = X.map(function () { return el('circle', { r: 3, fill: NOIR, 'fill-opacity': 0.6 }, R.g); });
    var ligne = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Test de Breusch-Pagan : statistique nR²</div><div class="fi-grand" data-bp></div><div class="fi-petit">p-value</div><div class="fi-grand" data-p style="font-size:26px"></div><div data-dec style="font-size:15px;margin-top:4px"></div>');
    var gam = curseur(c, 'Intensité de l’hétéroscédasticité', 0, 1, 0.6, 0.05);
    function update() {
      var g = gam.v(), sd = function (x) { return 1.5 * (1 + g * (x - 1)); };
      var Y = X.map(function (x, i) { return 2 + 2.5 * x + sd(x) * E[i]; });
      X.forEach(function (x, i) { pts[i].setAttribute('cx', R.X(x)); pts[i].setAttribute('cy', R.Y(Y[i])); });
      var d = droiteMCO(X, Y);
      ligne.setAttribute('x1', R.X(0)); ligne.setAttribute('x2', R.X(11)); ligne.setAttribute('y1', R.Y(d.a)); ligne.setAttribute('y2', R.Y(d.a + 11 * d.b));
      var haut = [], bas = [];
      for (var x = 1; x <= 10.001; x += 0.25) { haut.push([x, 2 + 2.5 * x + 2 * sd(x)]); bas.unshift([x, 2 + 2.5 * x - 2 * sd(x)]); }
      env.setAttribute('d', chemin(haut.concat(bas), R.X, R.Y) + 'Z');
      var u2 = Y.map(function (y, i) { var r = y - d.a - d.b * X[i]; return r * r; });
      var aux = droiteMCO(X, u2), m2 = moyenne(u2), sce = 0, sct = 0;
      X.forEach(function (x, i) { var f = aux.a + aux.b * x; sce += (f - m2) * (f - m2); sct += (u2[i] - m2) * (u2[i] - m2); });
      var bp = n * sce / sct, p = 2 * (1 - Phi(Math.sqrt(bp)));
      c.querySelector('[data-bp]').textContent = fr(bp, 2);
      c.querySelector('[data-p]').textContent = p < 0.0001 ? '< 0,0001' : fr(p, 4);
      var dec = c.querySelector('[data-dec]'); dec.textContent = p < 0.05 ? 'On rejette l’homoscédasticité au niveau 5 %.' : 'On ne rejette pas l’homoscédasticité au niveau 5 %.';
      dec.style.color = p < 0.05 ? ROUGE : VERT; gam.aff(fr(g, 2));
    }
    lien([gam.inp], update); update();
    caption(fig, 'Cent cinquante observations dont l’écart-type des perturbations croît avec X (la zone bleutée couvre deux écarts-types de part et d’autre de la vraie droite). Le test de Breusch-Pagan régresse le carré des résidus sur X : sous homoscédasticité, nR² suit approximativement une loi du χ² à 1 degré de liberté.');
  };

  /* ---- Autocorrélation AR(1) et Durbin-Watson ---- */
  F['ar1'] = function (fig) {
    var n = 120, seed = 5;
    var gr = grille(fig);
    var R = repere(gr, { x: [0, n], y: [-7, 7], xt: [0, 20, 40, 60, 80, 100, 120], yt: [-6, -3, 0, 3, 6], xl: 'date t', label: 'Série des perturbations autocorrélées' });
    el('line', { x1: R.X(0), x2: R.X(n), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
    var ligne = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 1.8 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Statistique de Durbin-Watson</div><div class="fi-grand" data-dw></div><div class="fi-petit">Autocorrélation empirique d’ordre 1 : <span data-r></span></div><div class="fi-petit">2(1 − ρ̂) = <span data-a></span></div>');
    var rho = curseur(c, 'Coefficient ρ du processus AR(1)', -0.95, 0.95, 0.7, 0.05), nouveau = bouton(c, 'Nouvelle série →');
    function update() {
      var R2 = S.rng(seed), r = rho.v(), u = [], prev = 0;
      for (var t = 0; t < n + 50; t++) { prev = r * prev + R2.normal(); if (t >= 50) u.push(prev); }
      ligne.setAttribute('d', chemin(u.map(function (v, t) { return [t + 0.5, v]; }), R.X, R.Y));
      var num = 0, den = 0, cov = 0, m = moyenne(u);
      u.forEach(function (v, t) { den += v * v; if (t) { num += (v - u[t - 1]) * (v - u[t - 1]); cov += (v - m) * (u[t - 1] - m); } });
      var dw = num / den, rh = cov / u.reduce(function (s, v) { return s + (v - m) * (v - m); }, 0);
      c.querySelector('[data-dw]').textContent = fr(dw, 2); c.querySelector('[data-r]').textContent = fr(rh, 2); c.querySelector('[data-a]').textContent = fr(2 * (1 - rh), 2);
      rho.aff(fr(r, 2));
    }
    lien([rho.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Perturbations générées par uₜ = ρ uₜ₋₁ + εₜ. Avec ρ proche de 1, la série forme de longues vagues : les erreurs successives se ressemblent, et la statistique de Durbin-Watson s’approche de 0. Avec ρ négatif, la série alterne de signe et la statistique s’approche de 4. Sans autocorrélation, elle vaut environ 2.');
  };

  /* ---- Régression ridge : arbitrage biais-variance ---- */
  F['ridge'] = function (fig) {
    var n = 30, R0 = S.rng(59), X1 = [], X2 = [];
    for (var i = 0; i < n; i++) { var z = R0.normal(); X1.push(z); X2.push(0.95 * z + Math.sqrt(1 - 0.95 * 0.95) * R0.normal()); }
    var a11 = 0, a12 = 0, a22 = 0; X1.forEach(function (x, i) { a11 += x * x; a12 += x * X2[i]; a22 += X2[i] * X2[i]; });
    var M = 400, XU = [];
    for (var m = 0; m < M; m++) { var s1 = 0, s2 = 0; for (i = 0; i < n; i++) { var u = R0.normal(); s1 += X1[i] * u; s2 += X2[i] * u; } XU.push([s1, s2]); }
    var gr = grille(fig);
    var R = repere(gr, { x: [-1.5, 3.5], y: [-1.5, 3.5], xt: [-1, 0, 1, 2, 3], yt: [-1, 0, 1, 2, 3], xl: 'estimation de b₁', yl: 'estimation de b₂', label: 'Nuage des estimations de deux coefficients sur 400 échantillons', h: 420 });
    var gp = el('g', {}, R.g);
    el('circle', { cx: R.X(1), cy: R.Y(1), r: 7, fill: 'none', stroke: VERT, 'stroke-width': 3 }, R.svg);
    var moy = el('circle', { r: 6, fill: ROUGE }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Erreur quadratique moyenne</div><div class="fi-grand" data-eq></div><div class="fi-petit">MCO (λ = 0) : <span data-e0></span></div>' +
      '<div class="fi-petit" style="margin-top:10px">Biais (moyenne − vraie valeur) : <span data-b></span></div><div class="fi-petit">Variance totale : <span data-v></span></div>');
    var lam = curseur(c, 'Pénalité λ', 0, 60, 0, 1);
    var pts = XU.map(function () { return el('circle', { r: 2.6, fill: BLEU, 'fill-opacity': 0.45 }, gp); });
    function estim(l) {
      var d11 = a11 + l, d22 = a22 + l, det = d11 * d22 - a12 * a12;
      return XU.map(function (xu) {
        var r1 = a11 + a12 + xu[0], r2 = a12 + a22 + xu[1];
        return [(d22 * r1 - a12 * r2) / det, (d11 * r2 - a12 * r1) / det];
      });
    }
    function eqm(E) { return moyenne(E.map(function (e) { return (e[0] - 1) * (e[0] - 1) + (e[1] - 1) * (e[1] - 1); })); }
    var e0 = eqm(estim(0));
    function update() {
      var l = lam.v(), E = estim(l), m1 = moyenne(E.map(function (e) { return e[0]; })), m2 = moyenne(E.map(function (e) { return e[1]; }));
      E.forEach(function (e, i) { pts[i].setAttribute('cx', R.X(e[0])); pts[i].setAttribute('cy', R.Y(e[1])); });
      moy.setAttribute('cx', R.X(m1)); moy.setAttribute('cy', R.Y(m2));
      var v = varEmp(E.map(function (e) { return e[0]; })) + varEmp(E.map(function (e) { return e[1]; }));
      c.querySelector('[data-eq]').textContent = fr(eqm(E), 3); c.querySelector('[data-e0]').textContent = fr(e0, 3);
      c.querySelector('[data-b]').textContent = '(' + fr(m1 - 1, 2) + ' ; ' + fr(m2 - 1, 2) + ')'; c.querySelector('[data-v]').textContent = fr(v, 3);
      lam.aff(l);
    }
    lien([lam.inp], update); update();
    caption(fig, 'Deux régresseurs corrélés à 0,95, vraies valeurs b₁ = b₂ = 1 (cercle vert). Chaque point bleu est l’estimation obtenue sur un échantillon. Avec les MCO (λ = 0), les estimations sont sans biais mais très dispersées le long d’une diagonale : on sépare mal les deux effets. En augmentant λ, le nuage se resserre et se décale vers l’origine (point rouge : moyenne des estimations) : on accepte un biais pour réduire fortement la variance.');
  };

  /* ---- R² et R² ajusté ---- */
  F['r2-ajuste'] = function (fig) {
    var n = 60, KMAX = 20, seed = 1, res = [];
    var gr = grille(fig);
    var R = repere(gr, { x: [-0.5, KMAX + 0.5], y: [0, 1], xt: [0, 5, 10, 15, 20], yt: [0, 0.25, 0.5, 0.75, 1], xl: 'variables inutiles ajoutées', label: 'R² et R² ajusté selon le nombre de variables inutiles' });
    var c1 = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g), c2 = el('path', { fill: 'none', stroke: ORANGE, 'stroke-width': 2.5 }, R.g);
    var p1 = el('circle', { r: 6, fill: BLEU }, R.svg), p2 = el('circle', { r: 6, fill: ORANGE }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">R²</div><div class="fi-grand" data-r style="color:#2448c7"></div><div class="fi-petit">R² ajusté</div><div class="fi-grand" data-ra style="color:#d98e04"></div>');
    var k = curseur(c, 'Nombre de variables sans aucun lien avec Y', 0, KMAX, 0), nouveau = bouton(c, 'Nouvelles données →');
    function calcul() {
      var R2 = S.rng(seed), x = [], y = [], bruit = [];
      for (var i = 0; i < n; i++) { x.push(R2.normal()); y.push(1 + x[i] + R2.normal()); var b = []; for (var j = 0; j < KMAX; j++) b.push(R2.normal()); bruit.push(b); }
      res = [];
      for (var kk = 0; kk <= KMAX; kk++) {
        var m = mco(x.map(function (v, i) { return [1, v].concat(bruit[i].slice(0, kk)); }), y);
        var r2 = 1 - m.scr / m.sct; res.push([r2, 1 - (1 - r2) * (n - 1) / (n - kk - 2)]);
      }
      c1.setAttribute('d', chemin(res.map(function (r, i) { return [i, r[0]]; }), R.X, R.Y));
      c2.setAttribute('d', chemin(res.map(function (r, i) { return [i, Math.max(r[1], 0)]; }), R.X, R.Y));
    }
    function update() {
      var kk = k.v();
      p1.setAttribute('cx', R.X(kk)); p1.setAttribute('cy', R.Y(res[kk][0])); p2.setAttribute('cx', R.X(kk)); p2.setAttribute('cy', R.Y(Math.max(res[kk][1], 0)));
      c.querySelector('[data-r]').textContent = fr(res[kk][0], 3); c.querySelector('[data-ra]').textContent = fr(res[kk][1], 3); k.aff(kk);
    }
    lien([k.inp], update); nouveau.addEventListener('click', function () { seed = graine(); calcul(); update(); });
    calcul(); update();
    caption(fig, 'Soixante observations d’un modèle Y = 1 + X + u, auxquelles on ajoute des variables tirées au hasard, sans aucun lien avec Y. Le R² (en bleu) augmente à chaque ajout, quoi qu’on ajoute. Le R² ajusté (en orange) tient compte des degrés de liberté perdus : il n’augmente que si la nouvelle variable apporte suffisamment, et tend ici à baisser. Les nouvelles données montrent que le hasard peut parfois le faire monter : c’est un garde-fou, pas une garantie.');
  };

  /* ---- Doubles différences ---- */
  F['diff-in-diff'] = function (fig) {
    var gr = grille(fig);
    var R = repere(gr, { x: [-0.3, 1.3], y: [0, 140], xt: [], yt: [0, 20, 40, 60, 80, 100, 120, 140], label: 'Évolution du groupe traité et du groupe témoin avant et après le traitement' });
    txt(R.svg, R.X(0), R.h - R.mb + 18, 'avant'); txt(R.svg, R.X(1), R.h - R.mb + 18, 'après');
    el('line', { x1: R.X(0.5), x2: R.X(0.5), y1: R.Y(0), y2: R.Y(140), stroke: '#e7e9ee', 'stroke-dasharray': '3 4' }, R.svg);
    var lt = el('line', { stroke: GRIS, 'stroke-width': 2.5 }, R.svg), lT = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.svg), lC = el('line', { stroke: BLEU, 'stroke-width': 2, 'stroke-dasharray': '6 5', 'stroke-opacity': 0.6 }, R.svg);
    var fl = el('line', { stroke: ROUGE, 'stroke-width': 3 }, R.svg);
    var pts = [0, 1, 2, 3].map(function () { return el('circle', { r: 5.5 }, R.svg); });
    var lab = el('g', {}, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Estimateur des doubles différences</div><div class="fi-grand" data-dd style="color:#b3261e"></div>' +
      '<div class="fi-petit" style="margin-top:10px">Comparaison après seulement : <span data-a></span></div><div class="fi-petit">Comparaison avant-après du groupe traité : <span data-b></span></div>');
    var ec = curseur(c, 'Écart initial entre les groupes', -30, 30, 15), tr = curseur(c, 'Tendance commune', -20, 30, 12), ef = curseur(c, 'Effet réel du traitement', -20, 30, 10);
    function update() {
      var C0 = 40, C1 = C0 + tr.v(), T0 = C0 + ec.v(), T1 = T0 + tr.v() + ef.v(), Tc = T0 + tr.v();
      lt.setAttribute('x1', R.X(0)); lt.setAttribute('y1', R.Y(C0)); lt.setAttribute('x2', R.X(1)); lt.setAttribute('y2', R.Y(C1));
      lT.setAttribute('x1', R.X(0)); lT.setAttribute('y1', R.Y(T0)); lT.setAttribute('x2', R.X(1)); lT.setAttribute('y2', R.Y(T1));
      lC.setAttribute('x1', R.X(0)); lC.setAttribute('y1', R.Y(T0)); lC.setAttribute('x2', R.X(1)); lC.setAttribute('y2', R.Y(Tc));
      fl.setAttribute('x1', R.X(1.04)); fl.setAttribute('x2', R.X(1.04)); fl.setAttribute('y1', R.Y(Tc)); fl.setAttribute('y2', R.Y(T1));
      [[0, C0, GRIS], [1, C1, GRIS], [0, T0, BLEU], [1, T1, BLEU]].forEach(function (q, i) { pts[i].setAttribute('cx', R.X(q[0])); pts[i].setAttribute('cy', R.Y(q[1])); pts[i].setAttribute('fill', q[2]); });
      vider(lab);
      txt(lab, R.X(1) + 14, R.Y(C1) + 4, 'témoin', 'start', { fill: GRIS }); txt(lab, R.X(1) + 14, R.Y(T1) + 4, 'traité', 'start', { fill: BLEU });
      c.querySelector('[data-dd]').textContent = fr((T1 - T0) - (C1 - C0), 1);
      c.querySelector('[data-a]').textContent = fr(T1 - C1, 1); c.querySelector('[data-b]').textContent = fr(T1 - T0, 1);
      ec.aff(ec.v()); tr.aff(tr.v()); ef.aff(ef.v());
    }
    lien([ec.inp, tr.inp, ef.inp], update); update();
    caption(fig, 'Le groupe traité (en bleu) et le groupe témoin (en gris), avant et après le traitement. Les pointillés montrent l’évolution qu’aurait connue le groupe traité sans traitement, sous l’hypothèse de tendances parallèles. Comparer les groupes après coup mélange l’effet et l’écart initial ; comparer avant et après mélange l’effet et la tendance commune. La double différence (flèche rouge) isole l’effet.');
  };

  /* ---- Modèle de probabilité linéaire et logit ---- */
  F['logit-mpl'] = function (fig) {
    var n = 120, seed = 23;
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 10], y: [-0.3, 1.3], xt: [0, 2, 4, 6, 8, 10], yt: [0, 0.5, 1], label: 'Variable binaire, droite du modèle de probabilité linéaire et courbe logit' });
    el('rect', { x: R.X(0), y: R.Y(1.3), width: R.X(10) - R.X(0), height: R.Y(1) - R.Y(1.3), fill: 'rgba(179,38,30,.06)' }, R.g);
    el('rect', { x: R.X(0), y: R.Y(0), width: R.X(10) - R.X(0), height: R.Y(-0.3) - R.Y(0), fill: 'rgba(179,38,30,.06)' }, R.g);
    var gp = el('g', {}, R.g), droite = el('line', { stroke: ROUGE, 'stroke-width': 2.5 }, R.g), courbe = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Probabilités prédites hors de [0, 1] par le MPL</div><div class="fi-grand" data-h style="color:#b3261e"></div>' +
      '<div class="fi-petit">Pente du MPL : <span data-b></span></div>');
    var pe = curseur(c, 'Netteté de la relation', 0.3, 3, 1.2, 0.1), nouveau = bouton(c, 'Nouvel échantillon →');
    function update() {
      var R2 = S.rng(seed), k = pe.v(), x = [], y = [];
      for (var i = 0; i < n; i++) { var xi = 10 * R2.u(); x.push(xi); y.push(R2.u() < 1 / (1 + Math.exp(-k * (xi - 5))) ? 1 : 0); }
      vider(gp);
      x.forEach(function (xi, i) { el('circle', { cx: R.X(xi), cy: R.Y(y[i] + (R2.u() - 0.5) * 0.06), r: 3, fill: NOIR, 'fill-opacity': 0.5 }, gp); });
      var d = droiteMCO(x, y);
      droite.setAttribute('x1', R.X(0)); droite.setAttribute('x2', R.X(10)); droite.setAttribute('y1', R.Y(d.a)); droite.setAttribute('y2', R.Y(d.a + 10 * d.b));
      var b0 = 0, b1 = 0;
      for (var it = 0; it < 30; it++) {
        var g0 = 0, g1 = 0, h00 = 0, h01 = 0, h11 = 0;
        x.forEach(function (xi, i) { var p = 1 / (1 + Math.exp(-(b0 + b1 * xi))), w = p * (1 - p); g0 += y[i] - p; g1 += (y[i] - p) * xi; h00 += w; h01 += w * xi; h11 += w * xi * xi; });
        var det = h00 * h11 - h01 * h01; if (Math.abs(det) < 1e-12) break;
        b0 += (h11 * g0 - h01 * g1) / det; b1 += (h00 * g1 - h01 * g0) / det;
      }
      var pts = []; for (var t = 0; t <= 10.001; t += 0.1) pts.push([t, 1 / (1 + Math.exp(-(b0 + b1 * t)))]);
      courbe.setAttribute('d', chemin(pts, R.X, R.Y));
      var hors = x.filter(function (xi) { var f = d.a + d.b * xi; return f < 0 || f > 1; }).length;
      c.querySelector('[data-h]').textContent = Math.round(100 * hors / n) + ' %'; c.querySelector('[data-b]').textContent = fr(d.b, 3); pe.aff(fr(k, 1));
    }
    lien([pe.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Une variable qui vaut 0 ou 1 (par exemple : le client achète ou non), en fonction d’une variable X. La droite du modèle de probabilité linéaire (en rouge) prédit des « probabilités » négatives ou supérieures à 1 dans les zones rosées ; la courbe du modèle logit (en bleu), estimée par maximum de vraisemblance, reste toujours entre 0 et 1.');
  };

  /* ---- Intervalles de confiance ---- */
  F['ic-couverture'] = function (fig) {
    var K = 50, seed = 2;
    var gr = grille(fig);
    var R = repere(gr, { x: [6, 14], y: [0, K + 1], xt: [6, 8, 10, 12, 14], yt: [], label: 'Cinquante intervalles de confiance pour une moyenne', h: 400, ml: 20 });
    el('line', { x1: R.X(10), x2: R.X(10), y1: R.Y(0), y2: R.Y(K + 1), stroke: NOIR, 'stroke-dasharray': '3 4' }, R.svg);
    var gs = el('g', {}, R.g);
    var c = cotes(gr, '<div class="fi-petit">Intervalles contenant la vraie valeur 10</div><div class="fi-grand" data-k></div>' +
      '<label>Niveau de confiance <select data-niv><option value="0.9">90 %</option><option value="0.95" selected>95 %</option><option value="0.99">99 %</option></select></label>');
    var nn = curseur(c, 'Taille de chaque échantillon', 5, 100, 20), nouveau = bouton(c, 'Nouveaux échantillons →'), niv = c.querySelector('[data-niv]');
    function update() {
      var R2 = S.rng(seed), n = nn.v(), lv = Number(niv.value), q = S.studentQ(1 - (1 - lv) / 2, n - 1), ok = 0;
      vider(gs);
      for (var k = 0; k < K; k++) {
        var x = []; for (var i = 0; i < n; i++) x.push(10 + 2 * R2.normal());
        var m = moyenne(x), s = Math.sqrt(varEmp(x) * n / (n - 1)), e = q * s / Math.sqrt(n), bon = m - e <= 10 && 10 <= m + e;
        if (bon) ok++;
        el('line', { x1: R.X(m - e), x2: R.X(m + e), y1: R.Y(k + 1), y2: R.Y(k + 1), stroke: bon ? BLEU : ROUGE, 'stroke-width': bon ? 2 : 3 }, gs);
        el('circle', { cx: R.X(m), cy: R.Y(k + 1), r: 2.5, fill: bon ? BLEU : ROUGE }, gs);
      }
      c.querySelector('[data-k]').textContent = ok + ' sur ' + K; nn.aff(n);
    }
    lien([nn.inp, niv], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Cinquante échantillons tirés d’une loi normale d’espérance 10 et d’écart-type 2 ; pour chacun, l’intervalle de confiance de Student pour l’espérance. Au niveau 95 %, environ 5 % des intervalles (en rouge) manquent la vraie valeur : le niveau de confiance porte sur la méthode, pas sur un intervalle particulier. Les intervalles raccourcissent quand n augmente.');
  };

  /* ---- Loi normale : probabilité d'un intervalle ---- */
  F['loi-normale'] = function (fig) {
    var gr = grille(fig);
    var R = repere(gr, { x: [-6, 6], y: [0, 0.85], xt: [-6, -4, -2, 0, 2, 4, 6], yt: [0.2, 0.4, 0.6, 0.8], label: 'Densité de la loi normale et probabilité d’un intervalle' });
    var zone = el('path', { fill: 'rgba(36,72,199,.18)' }, R.g), courbe = el('path', { fill: 'none', stroke: NOIR, 'stroke-width': 2 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">ℙ(a ≤ X ≤ b)</div><div class="fi-grand" data-p></div><div class="fi-petit">bornes centrées réduites : <span data-z></span></div>');
    var mu = curseur(c, 'Espérance μ', -3, 3, 0, 0.1), sg = curseur(c, 'Écart-type σ', 0.5, 3, 1, 0.1), a = curseur(c, 'Borne a', -6, 6, -1.96, 0.01), b = curseur(c, 'Borne b', -6, 6, 1.96, 0.01);
    function update() {
      var m = mu.v(), s = sg.v(), lo = Math.min(a.v(), b.v()), hi = Math.max(a.v(), b.v()), pts = [], z = [];
      for (var x = -6; x <= 6.001; x += 0.05) pts.push([x, phi((x - m) / s) / s]);
      courbe.setAttribute('d', chemin(pts, R.X, R.Y));
      for (x = lo; x <= hi + 1e-9; x += Math.max((hi - lo) / 120, 0.01)) z.push([x, phi((x - m) / s) / s]);
      zone.setAttribute('d', z.length ? 'M' + R.X(lo) + ' ' + R.Y(0) + chemin(z, R.X, R.Y).replace('M', 'L') + 'L' + R.X(hi) + ' ' + R.Y(0) + 'Z' : '');
      var za = (lo - m) / s, zb = (hi - m) / s;
      c.querySelector('[data-p]').textContent = fr(Phi(zb) - Phi(za), 4); c.querySelector('[data-z]').textContent = fr(za, 2) + ' et ' + fr(zb, 2);
      mu.aff(fr(m, 1)); sg.aff(fr(s, 1)); a.aff(fr(a.v(), 2)); b.aff(fr(b.v(), 2));
    }
    lien([mu.inp, sg.inp, a.inp, b.inp], update); update();
    caption(fig, 'La probabilité qu’une variable gaussienne tombe entre a et b est l’aire sous la densité. Elle ne dépend que des bornes centrées réduites (a − μ)/σ et (b − μ)/σ : c’est pourquoi une seule table, celle de la loi normale centrée réduite, suffit. Entre −1,96 et 1,96, on trouve 95 % de la loi normale centrée réduite.');
  };

  /* ---- ANOVA à un facteur ---- */
  F['anova'] = function (fig) {
    var ng = 3, nj = 15, R0 = S.rng(71), Z = [];
    for (var g = 0; g < ng; g++) { var col = []; for (var j = 0; j < nj; j++) col.push(R0.normal()); var mc = moyenne(col); Z.push(col.map(function (v) { return v - mc; })); }
    var gr = grille(fig);
    var R = repere(gr, { x: [0.4, 3.6], y: [0, 24], xt: [], yt: [0, 6, 12, 18, 24], label: 'Observations de trois groupes, moyennes de groupe et moyenne générale' });
    ['groupe A', 'groupe B', 'groupe C'].forEach(function (s, g2) { txt(R.svg, R.X(g2 + 1), R.h - R.mb + 18, s); });
    var gen = el('line', { stroke: NOIR, 'stroke-dasharray': '6 5' }, R.g), gp = el('g', {}, R.g);
    var c = cotes(gr, '<div class="fi-petit">Statistique F = (SCE/2) / (SCR/42)</div><div class="fi-grand" data-f></div><div class="fi-petit">p-value : <span data-p></span></div>' +
      '<div class="fi-petit">SCE (inter) : <span data-e></span> · SCR (intra) : <span data-r></span></div>');
    var d = curseur(c, 'Écart entre les moyennes des groupes', 0, 4, 1, 0.1), s = curseur(c, 'Dispersion à l’intérieur des groupes', 0.5, 5, 3, 0.1);
    var dec = document.createElement('div'); dec.style.fontSize = '15px'; dec.style.marginTop = '8px'; c.insertBefore(dec, c.children[3]);
    function update() {
      var dd = d.v(), ss = s.v(), Y = Z.map(function (col, g2) { return col.map(function (z) { return 10 + dd * (g2 - 1) + ss * z; }); });
      var tous = [].concat.apply([], Y), mg = moyenne(tous), sce = 0, scr = 0;
      vider(gp);
      Y.forEach(function (col, g2) {
        var m = moyenne(col); sce += nj * (m - mg) * (m - mg);
        col.forEach(function (v, j) { scr += (v - m) * (v - m); el('circle', { cx: R.X(g2 + 1 + (j - 7) * 0.025), cy: R.Y(v), r: 3.2, fill: NOIR, 'fill-opacity': 0.55 }, gp); });
        el('line', { x1: R.X(g2 + 0.65), x2: R.X(g2 + 1.35), y1: R.Y(m), y2: R.Y(m), stroke: BLEU, 'stroke-width': 3 }, gp);
      });
      gen.setAttribute('x1', R.X(0.4)); gen.setAttribute('x2', R.X(3.6)); gen.setAttribute('y1', R.Y(mg)); gen.setAttribute('y2', R.Y(mg));
      var F2 = (sce / 2) / (scr / (ng * nj - ng)), p = 1 - S.fisherCdf(F2, 2, ng * nj - ng);
      c.querySelector('[data-f]').textContent = fr(F2, 2); c.querySelector('[data-p]').textContent = p < 0.0001 ? '< 0,0001' : fr(p, 4);
      c.querySelector('[data-e]').textContent = fr(sce, 1); c.querySelector('[data-r]').textContent = fr(scr, 1);
      dec.textContent = p < 0.05 ? 'Au niveau 5 %, les moyennes diffèrent significativement.' : 'Au niveau 5 %, on ne peut pas conclure à une différence de moyennes.';
      dec.style.color = p < 0.05 ? ROUGE : VERT; d.aff(fr(dd, 1)); s.aff(fr(ss, 1));
    }
    lien([d.inp, s.inp], update); update();
    caption(fig, 'Trois groupes de quinze observations (par exemple, la satisfaction des clients de trois magasins). Les traits bleus sont les moyennes de groupe, les pointillés la moyenne générale. L’ANOVA compare la dispersion entre les groupes (SCE) à la dispersion à l’intérieur des groupes (SCR) : un même écart de moyennes est significatif si les groupes sont homogènes, et ne l’est plus s’ils sont très dispersés.');
  };

  /* ---- ACP : choisir l'axe qui conserve le plus d'inertie ---- */
  F['acp-rotation'] = function (fig) {
    var n = 60, R0 = S.rng(83), P = [];
    for (var i = 0; i < n; i++) { var z1 = R0.normal(), z2 = R0.normal(); P.push([z1, 0.8 * z1 + 0.6 * z2]); }
    var m1 = moyenne(P.map(function (p) { return p[0]; })), m2 = moyenne(P.map(function (p) { return p[1]; }));
    P = P.map(function (p) { return [p[0] - m1, p[1] - m2]; });
    var s1 = Math.sqrt(varEmp(P.map(function (p) { return p[0]; }))), s2 = Math.sqrt(varEmp(P.map(function (p) { return p[1]; })));
    P = P.map(function (p) { return [p[0] / s1, p[1] / s2]; });
    var r = moyenne(P.map(function (p) { return p[0] * p[1]; }));
    var gr = grille(fig);
    var R = repere(gr, { x: [-3.2, 3.2], y: [-3.2, 3.2], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [-3, -2, -1, 0, 1, 2, 3], xl: 'variable 1 (réduite)', yl: 'variable 2 (réduite)', label: 'Nuage de points centré réduit, axe de projection et projections', h: 420 });
    var gproj = el('g', {}, R.g), axe = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    P.forEach(function (p) { el('circle', { cx: R.X(p[0]), cy: R.Y(p[1]), r: 3.5, fill: NOIR, 'fill-opacity': 0.7 }, R.svg); });
    var c = cotes(gr, '<div class="fi-petit">Part de l’inertie conservée par l’axe</div><div class="fi-grand" data-pc></div><div class="fi-petit">Inertie projetée : <span data-in></span> sur un total de 2</div>' +
      '<div class="fi-petit">Valeurs propres de la matrice des corrélations : <span data-vp></span></div>');
    var th = curseur(c, 'Angle de l’axe (en degrés)', -90, 90, -30, 1), go = bouton(c, 'Placer le premier axe principal →');
    function update() {
      var a = th.v() * Math.PI / 180, u = [Math.cos(a), Math.sin(a)], inert = 0;
      axe.setAttribute('x1', R.X(-4 * u[0])); axe.setAttribute('y1', R.Y(-4 * u[1])); axe.setAttribute('x2', R.X(4 * u[0])); axe.setAttribute('y2', R.Y(4 * u[1]));
      vider(gproj);
      P.forEach(function (p) {
        var t = p[0] * u[0] + p[1] * u[1]; inert += t * t / n;
        el('line', { x1: R.X(p[0]), y1: R.Y(p[1]), x2: R.X(t * u[0]), y2: R.Y(t * u[1]), stroke: '#c9ccd4' }, gproj);
        el('circle', { cx: R.X(t * u[0]), cy: R.Y(t * u[1]), r: 2.5, fill: BLEU }, gproj);
      });
      c.querySelector('[data-pc]').textContent = fr(100 * inert / 2, 1) + ' %'; c.querySelector('[data-in]').textContent = fr(inert, 3);
      c.querySelector('[data-vp]').textContent = fr(1 + r, 3) + ' et ' + fr(1 - r, 3); th.aff(th.v() + '°');
    }
    lien([th.inp], update); go.addEventListener('click', function () { th.inp.value = r >= 0 ? 45 : -45; update(); }); update();
    caption(fig, 'Soixante individus décrits par deux variables centrées réduites et corrélées. On cherche la droite sur laquelle les projections (points bleus) sont les plus dispersées, c’est-à-dire qui conserve le plus d’inertie. Pour deux variables réduites, c’est la première bissectrice (ou la seconde si la corrélation est négative), et l’inertie conservée est la plus grande valeur propre, 1 + |r|.');
  };

  /* ---- CAH : dendrogramme et nombre de classes ---- */
  F['cah'] = function (fig) {
    var P = [[1, 1.2], [1.6, 0.8], [1.3, 1.9], [2.0, 1.5], [5.2, 4.8], [5.8, 5.5], [6.3, 4.6], [5.5, 4.1], [8.4, 1.5], [9.0, 2.2], [8.7, 0.9], [3.6, 3.4]];
    var n = P.length, COUL = ['#2448c7', '#b3261e', '#1f7a4d', '#d98e04', '#7b3fb5', '#0e8a8a', '#c2185b', '#5d6b00', '#6d4c41', '#455a64', '#e64a19', '#283593'];
    var cl = P.map(function (p, i) { return { m: [i], n: 1, g: p.slice(), h: 0, x: i }; }), act = cl.slice(), fus = [];
    while (act.length > 1) {
      var best = null;
      for (var i = 0; i < act.length; i++) for (var j = i + 1; j < act.length; j++) {
        var A = act[i], B = act[j], dx = A.g[0] - B.g[0], dy = A.g[1] - B.g[1], w = A.n * B.n / (A.n + B.n) * (dx * dx + dy * dy);
        if (!best || w < best.w) best = { i: i, j: j, w: w };
      }
      var A2 = act[best.i], B2 = act[best.j], N = A2.n + B2.n;
      var C = { m: A2.m.concat(B2.m), n: N, g: [(A2.g[0] * A2.n + B2.g[0] * B2.n) / N, (A2.g[1] * A2.n + B2.g[1] * B2.n) / N], h: best.w, a: A2, b: B2 };
      fus.push(C); act.splice(best.j, 1); act.splice(best.i, 1, C);
    }
    var ordre = []; (function parcours(c) { if (c.a) { parcours(c.a); parcours(c.b); } else ordre.push(c.m[0]); })(act[0]);
    var hmax = fus[fus.length - 1].h, IT = 0;
    var gx = moyenne(P.map(function (p) { return p[0]; })), gy = moyenne(P.map(function (p) { return p[1]; }));
    P.forEach(function (p) { IT += (p[0] - gx) * (p[0] - gx) + (p[1] - gy) * (p[1] - gy); });
    var gr = grille(fig);
    var Rn = repere(gr, { x: [0, 10], y: [0, 6.5], xt: [0, 2, 4, 6, 8, 10], yt: [0, 2, 4, 6], label: 'Nuage des individus colorés selon leur classe', w: 360, h: 300 });
    var Rd = repere(gr, { x: [-0.5, n - 0.5], y: [0, hmax * 1.08], xt: [], yt: [], label: 'Dendrogramme de la classification par la méthode de Ward', w: 360, h: 300, ml: 14 });
    var rond = P.map(function (p) { return el('circle', { cx: Rn.X(p[0]), cy: Rn.Y(p[1]), r: 7 }, Rn.svg); });
    P.forEach(function (p, i) { txt(Rn.svg, Rn.X(p[0]), Rn.Y(p[1]) - 11, String(i + 1), 'middle', { fill: NOIR }); });
    var pos = {}; ordre.forEach(function (k, r) { pos[k] = r; txt(Rd.svg, Rd.X(r), Rd.h - Rd.mb + 18, String(k + 1)); });
    function px(c) { return c.a ? (px(c.a) + px(c.b)) / 2 : pos[c.m[0]]; }
    function hy(c) { return c.a ? c.h : 0; }
    fus.forEach(function (c) {
      var xa = px(c.a), xb = px(c.b);
      el('path', { d: 'M' + Rd.X(xa) + ' ' + Rd.Y(hy(c.a)) + 'V' + Rd.Y(c.h) + 'H' + Rd.X(xb) + 'V' + Rd.Y(hy(c.b)), fill: 'none', stroke: NOIR, 'stroke-width': 1.5 }, Rd.svg);
    });
    var coupe = el('line', { stroke: ROUGE, 'stroke-dasharray': '6 4', 'stroke-width': 2 }, Rd.svg);
    var c = cotes(gr, '<div class="fi-petit">Part de l’inertie entre les classes (R²)</div><div class="fi-grand" data-r2></div><div class="fi-petit">Inertie intra-classes : <span data-intra></span></div>');
    var k = curseur(c, 'Nombre de classes', 1, n, 3);
    function update() {
      var kk = k.v(), classes = [act[0]];
      while (classes.length < kk) {
        classes.sort(function (a, b) { return hy(b) - hy(a); });
        var top = classes.shift(); classes.push(top.a, top.b);
      }
      var intra = 0;
      classes.forEach(function (cc, ci) {
        cc.m.forEach(function (i2) { rond[i2].setAttribute('fill', COUL[ci % COUL.length]); var dx = P[i2][0] - cc.g[0], dy = P[i2][1] - cc.g[1]; intra += dx * dx + dy * dy; });
      });
      var hs = classes.map(hy), hcut = kk === 1 ? hmax * 1.04 : (Math.max.apply(null, hs) + Math.min.apply(null, fus.filter(function (f) { return f.h > Math.max.apply(null, hs); }).map(function (f) { return f.h; }).concat([hmax * 1.08]))) / 2;
      coupe.setAttribute('x1', Rd.X(-0.5)); coupe.setAttribute('x2', Rd.X(n - 0.5)); coupe.setAttribute('y1', Rd.Y(hcut)); coupe.setAttribute('y2', Rd.Y(hcut));
      c.querySelector('[data-r2]').textContent = fr(100 * (1 - intra / IT), 1) + ' %'; c.querySelector('[data-intra]').textContent = fr(intra / n, 3); k.aff(kk);
    }
    lien([k.inp], update); update();
    caption(fig, 'Douze individus classés par la méthode de Ward. À chaque étape, on fusionne les deux classes dont la réunion fait le moins augmenter l’inertie intra-classes ; la hauteur d’une fusion dans le dendrogramme est cette augmentation. Couper le dendrogramme (ligne rouge) fixe le nombre de classes ; on coupe là où les fusions deviennent beaucoup plus coûteuses.');
  };

  /* ---- Bandes de Bollinger ---- */
  function bornes(vals) {
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals), pas = hi - lo > 120 ? 40 : 20;
    lo = Math.floor(lo / pas) * pas; hi = Math.ceil(hi / pas) * pas;
    var t = []; for (var v = lo; v <= hi + 1e-9; v += pas) t.push(v);
    return { y: [lo, hi], yt: t };
  }
  F['bollinger'] = function (fig) {
    var T = 160, seed = 13, R = null, P = [];
    var gr = grille(fig);
    var c = cotes(gr, '<div class="fi-petit">Clôtures hors des bandes</div><div class="fi-grand" data-h></div>');
    var w = curseur(c, 'Fenêtre de la moyenne mobile (jours)', 5, 50, 20), k = curseur(c, 'Nombre d’écarts-types', 1, 3, 2, 0.1), nouveau = bouton(c, 'Nouvelle trajectoire →');
    var bande, mm, prix, gs;
    function serie() {
      var R2 = S.rng(seed), p = 100; P = []; for (var t = 0; t < T; t++) { p *= Math.exp(0.0004 + 0.018 * R2.normal()); P.push(p); }
      if (R) gr.removeChild(R.svg);
      var bb = bornes(P);
      R = repere(gr, { x: [0, T], y: bb.y, xt: [0, 40, 80, 120, 160], yt: bb.yt, xl: 'jours', label: 'Cours simulé, moyenne mobile et bandes de Bollinger', w: 520, yf: function (v) { return String(v); } });
      gr.insertBefore(R.svg, c);
      bande = el('path', { fill: 'rgba(36,72,199,.10)' }, R.g); mm = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 1.8 }, R.g); prix = el('path', { fill: 'none', stroke: NOIR, 'stroke-width': 1.6 }, R.g);
      gs = el('g', {}, R.g);
    }
    function update() {
      var ww = w.v(), kk = k.v(), haut = [], bas = [], mil = [], hors = 0, tot = 0;
      prix.setAttribute('d', chemin(P.map(function (p, t) { return [t, p]; }), R.X, R.Y));
      vider(gs);
      for (var t = ww - 1; t < T; t++) {
        var f = P.slice(t - ww + 1, t + 1), m = moyenne(f), s2 = Math.sqrt(varEmp(f));
        mil.push([t, m]); haut.push([t, m + kk * s2]); bas.unshift([t, m - kk * s2]); tot++;
        if (P[t] > m + kk * s2 || P[t] < m - kk * s2) { hors++; el('circle', { cx: R.X(t), cy: R.Y(P[t]), r: 3.5, fill: P[t] > m ? ROUGE : VERT }, gs); }
      }
      bande.setAttribute('d', chemin(haut.concat(bas), R.X, R.Y) + 'Z'); mm.setAttribute('d', chemin(mil, R.X, R.Y));
      c.querySelector('[data-h]').textContent = fr(100 * hors / tot, 1) + ' %'; w.aff(ww); k.aff(fr(kk, 1));
    }
    lien([w.inp, k.inp], update); nouveau.addEventListener('click', function () { seed = graine(); serie(); update(); });
    serie(); update();
    caption(fig, 'Un cours simulé (en noir), sa moyenne mobile (en bleu) et les bandes situées à k écarts-types mobiles de part et d’autre. Les clôtures au-dessus de la bande supérieure (en rouge) ou sous la bande inférieure (en vert) sont les signaux que guettent les stratégies fondées sur cet indicateur. Les bandes s’élargissent quand la volatilité augmente.');
  };

  /* ---- Drawdown ---- */
  F['drawdown'] = function (fig) {
    var T = 250, seed = 29, R = null;
    var gr = grille(fig);
    var c = cotes(gr, '<div class="fi-petit">Drawdown maximal</div><div class="fi-grand" data-dd style="color:#b3261e"></div><div class="fi-petit">Performance totale : <span data-perf></span></div>');
    var vol = curseur(c, 'Volatilité quotidienne (%)', 0.5, 3, 1.5, 0.1), nouveau = bouton(c, 'Nouvelle trajectoire →');
    function update() {
      var R2 = S.rng(seed), s2 = vol.v() / 100, v = 100, V = [], M = [], mx = 100, dd = 0, iPic = 0, iCreux = 0, pic = 0;
      for (var t = 0; t < T; t++) {
        v *= Math.exp(0.0005 + s2 * R2.normal()); V.push(v);
        if (v > mx) { mx = v; pic = t; } M.push(mx);
        if ((mx - v) / mx > dd) { dd = (mx - v) / mx; iPic = pic; iCreux = t; }
      }
      if (R) gr.removeChild(R.svg);
      var bb = bornes(V.concat(M, [100]));
      R = repere(gr, { x: [0, T], y: bb.y, xt: [0, 50, 100, 150, 200, 250], yt: bb.yt, xl: 'jours', label: 'Valeur d’une stratégie, plus haut historique et drawdown maximal', w: 520, yf: function (q) { return String(q); } });
      gr.insertBefore(R.svg, c);
      var zone = el('path', { fill: 'rgba(179,38,30,.14)' }, R.g), sommet = el('path', { fill: 'none', stroke: GRIS, 'stroke-width': 1.5, 'stroke-dasharray': '5 4' }, R.g), val = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 1.8 }, R.g);
      val.setAttribute('d', chemin(V.map(function (y, t2) { return [t2, y]; }), R.X, R.Y)); sommet.setAttribute('d', chemin(M.map(function (y, t2) { return [t2, y]; }), R.X, R.Y));
      var haut = [], bas = [];
      for (t = iPic; t <= iCreux; t++) { haut.push([t, M[t]]); bas.unshift([t, V[t]]); }
      zone.setAttribute('d', haut.length ? chemin(haut.concat(bas), R.X, R.Y) + 'Z' : '');
      c.querySelector('[data-dd]').textContent = fr(100 * dd, 1) + ' %'; c.querySelector('[data-perf]').textContent = fr(100 * (V[T - 1] / 100 - 1), 1) + ' %';
      vol.aff(fr(vol.v(), 1));
    }
    lien([vol.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Valeur d’une stratégie partant de 100 (en bleu) et son plus haut historique (en pointillés). La zone rouge marque le drawdown maximal : la plus forte baisse entre un sommet et le creux qui le suit, c’est-à-dire la perte qu’aurait subie un investisseur entré au pire moment. Deux stratégies de même performance finale peuvent avoir des drawdowns très différents.');
  };

  /* ---- Courbe logistique ---- */
  F['logistique'] = function (fig) {
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 30], y: [0, 105], xt: [0, 5, 10, 15, 20, 25, 30], yt: [0, 25, 50, 75, 100], xl: 'années', yl: 'taux d’équipement (%)', label: 'Courbe logistique et point d’inflexion' });
    var sat = el('line', { stroke: GRIS, 'stroke-dasharray': '5 4' }, R.g), courbe = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var vert = el('line', { stroke: ROUGE, 'stroke-dasharray': '4 4' }, R.g), pt = el('circle', { r: 6, fill: ROUGE }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Point d’inflexion t* = −b/c</div><div class="fi-grand" data-t></div><div class="fi-petit">Croissance maximale ac/4 : <span data-v></span> point(s) par an</div>');
    var a = curseur(c, 'Saturation a (%)', 30, 100, 90), b = curseur(c, 'Position b', -12, 0, -6, 0.1), cc = curseur(c, 'Vitesse c', 0.1, 1.5, 0.5, 0.05);
    function update() {
      var A = a.v(), B = b.v(), Cc = cc.v(), pts = [];
      for (var t = 0; t <= 30.001; t += 0.25) pts.push([t, A / (1 + Math.exp(-(B + Cc * t)))]);
      courbe.setAttribute('d', chemin(pts, R.X, R.Y));
      sat.setAttribute('x1', R.X(0)); sat.setAttribute('x2', R.X(30)); sat.setAttribute('y1', R.Y(A)); sat.setAttribute('y2', R.Y(A));
      var ts = -B / Cc;
      vert.setAttribute('x1', R.X(ts)); vert.setAttribute('x2', R.X(ts)); vert.setAttribute('y1', R.Y(0)); vert.setAttribute('y2', R.Y(A / 2));
      pt.setAttribute('cx', R.X(Math.min(ts, 30))); pt.setAttribute('cy', R.Y(A / 2)); pt.setAttribute('visibility', ts <= 30 ? 'visible' : 'hidden');
      c.querySelector('[data-t]').textContent = fr(ts, 1) + ' ans'; c.querySelector('[data-v]').textContent = fr(A * Cc / 4, 1);
      a.aff(A); b.aff(fr(B, 1)); cc.aff(fr(Cc, 2));
    }
    lien([a.inp, b.inp, cc.inp], update); update();
    caption(fig, 'Taux d’équipement y(t) = a / (1 + e^−(b + ct)). La courbe part de 0, s’accélère, puis ralentit à l’approche du niveau de saturation a (pointillés gris). Le point d’inflexion (en rouge) est atteint quand la moitié de la saturation est atteinte : c’est là que la diffusion est la plus rapide.');
  };

  /* ---- Test de Chow ---- */
  F['chow'] = function (fig) {
    var n1 = 30, n2 = 30, R0 = S.rng(97), X = [], E = [];
    for (var i = 0; i < n1 + n2; i++) { X.push(1 + 9 * R0.u()); E.push(R0.normal()); }
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 11], y: [-5, 35], xt: [0, 2, 4, 6, 8, 10], yt: [0, 10, 20, 30], label: 'Deux sous-échantillons, droites séparées et droite commune' });
    var pts = X.map(function (x, i2) { return el('circle', { r: 3.5, fill: i2 < n1 ? GRIS : BLEU, 'fill-opacity': 0.75 }, R.g); });
    var l1 = el('line', { stroke: GRIS, 'stroke-width': 2.5 }, R.g), l2 = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g), lc = el('line', { stroke: ROUGE, 'stroke-width': 2, 'stroke-dasharray': '6 5' }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Statistique de Chow F(2, 56)</div><div class="fi-grand" data-f></div><div class="fi-petit">p-value : <span data-p></span></div>' +
      '<div class="fi-petit">SCR commune : <span data-c></span> · SCR₁ + SCR₂ : <span data-nc></span></div><div data-dec style="font-size:15px;margin-top:6px"></div>');
    var dp = curseur(c, 'Changement de pente après la rupture', -1.5, 1.5, 0.6, 0.05), dc = curseur(c, 'Changement de constante', -6, 6, 0, 0.5);
    function seg(l, d) { l.setAttribute('x1', R.X(0)); l.setAttribute('x2', R.X(11)); l.setAttribute('y1', R.Y(d.a)); l.setAttribute('y2', R.Y(d.a + 11 * d.b)); }
    function scr(x, y, d) { return x.reduce(function (s, v, k) { var e = y[k] - d.a - d.b * v; return s + e * e; }, 0); }
    function update() {
      var Y = X.map(function (x, i2) { return i2 < n1 ? 5 + 2 * x + 2 * E[i2] : 5 + dc.v() + (2 + dp.v()) * x + 2 * E[i2]; });
      X.forEach(function (x, i2) { pts[i2].setAttribute('cx', R.X(x)); pts[i2].setAttribute('cy', R.Y(Y[i2])); });
      var x1 = X.slice(0, n1), y1 = Y.slice(0, n1), x2 = X.slice(n1), y2 = Y.slice(n1);
      var d1 = droiteMCO(x1, y1), d2 = droiteMCO(x2, y2), dcm = droiteMCO(X, Y);
      seg(l1, d1); seg(l2, d2); seg(lc, dcm);
      var snc = scr(x1, y1, d1) + scr(x2, y2, d2), sc = scr(X, Y, dcm), K = 2, n = n1 + n2;
      var Fs = ((sc - snc) / K) / (snc / (n - 2 * K)), p = 1 - S.fisherCdf(Fs, K, n - 2 * K);
      c.querySelector('[data-f]').textContent = fr(Fs, 2); c.querySelector('[data-p]').textContent = p < 0.0001 ? '< 0,0001' : fr(p, 4);
      c.querySelector('[data-c]').textContent = fr(sc, 1); c.querySelector('[data-nc]').textContent = fr(snc, 1);
      var dec = c.querySelector('[data-dec]'); dec.textContent = p < 0.05 ? 'On rejette la stabilité des coefficients au niveau 5 %.' : 'On ne rejette pas la stabilité au niveau 5 %.';
      dec.style.color = p < 0.05 ? ROUGE : VERT; dp.aff(fr(dp.v(), 2)); dc.aff(fr(dc.v(), 1));
    }
    lien([dp.inp, dc.inp], update); update();
    caption(fig, 'Trente observations avant la rupture (en gris) et trente après (en bleu), avec leurs droites des MCO estimées séparément et la droite commune (pointillés rouges). Le test de Chow compare la somme des carrés des résidus de la droite commune à celle des deux droites séparées : plus la rupture est marquée, plus imposer une droite commune dégrade l’ajustement.');
  };

  /* ---- Intervalle de prévision ---- */
  F['prevision'] = function (fig) {
    var seed = 19;
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 20], y: [-5, 40], xt: [0, 5, 10, 15, 20], yt: [0, 10, 20, 30, 40], label: 'Droite des MCO, intervalle de confiance et intervalle de prévision' });
    var bP = el('path', { fill: 'rgba(36,72,199,.10)' }, R.g), bC = el('path', { fill: 'rgba(36,72,199,.26)' }, R.g), ligne = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g), gp = el('g', {}, R.g);
    var marque = el('line', { stroke: ROUGE, 'stroke-dasharray': '4 4' }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Intervalle de prévision à 95 % en x₀</div><div class="fi-grand" data-ip style="font-size:26px"></div><div class="fi-petit">Intervalle de confiance de la moyenne : <span data-ic></span></div>');
    var nn = curseur(c, 'Nombre d’observations', 5, 100, 15), x0 = curseur(c, 'Point de prévision x₀', 0, 20, 17, 0.5), nouveau = bouton(c, 'Nouvel échantillon →');
    function update() {
      var R2 = S.rng(seed), n = nn.v(), x = [], y = [];
      for (var i = 0; i < n; i++) { var xi = 3 + 9 * R2.u(); x.push(xi); y.push(4 + 1.5 * xi + 3 * R2.normal()); }
      var d = droiteMCO(x, y), s2 = x.reduce(function (s, v, k) { var e = y[k] - d.a - d.b * v; return s + e * e; }, 0) / (n - 2), q = S.studentQ(0.975, n - 2);
      var hP = function (t) { return q * Math.sqrt(s2 * (1 + 1 / n + (t - d.mx) * (t - d.mx) / d.sxx)); }, hC = function (t) { return q * Math.sqrt(s2 * (1 / n + (t - d.mx) * (t - d.mx) / d.sxx)); };
      var hautP = [], basP = [], hautC = [], basC = [];
      for (var t = 0; t <= 20.001; t += 0.25) { var f = d.a + d.b * t; hautP.push([t, f + hP(t)]); basP.unshift([t, f - hP(t)]); hautC.push([t, f + hC(t)]); basC.unshift([t, f - hC(t)]); }
      bP.setAttribute('d', chemin(hautP.concat(basP), R.X, R.Y) + 'Z'); bC.setAttribute('d', chemin(hautC.concat(basC), R.X, R.Y) + 'Z');
      ligne.setAttribute('x1', R.X(0)); ligne.setAttribute('x2', R.X(20)); ligne.setAttribute('y1', R.Y(d.a)); ligne.setAttribute('y2', R.Y(d.a + 20 * d.b));
      vider(gp); x.forEach(function (v, k) { el('circle', { cx: R.X(v), cy: R.Y(y[k]), r: 3.5, fill: NOIR }, gp); });
      var X0 = x0.v(), f0 = d.a + d.b * X0;
      marque.setAttribute('x1', R.X(X0)); marque.setAttribute('x2', R.X(X0)); marque.setAttribute('y1', R.Y(f0 - hP(X0))); marque.setAttribute('y2', R.Y(f0 + hP(X0)));
      c.querySelector('[data-ip]').textContent = '[' + fr(f0 - hP(X0), 1) + ' ; ' + fr(f0 + hP(X0), 1) + ']';
      c.querySelector('[data-ic]').textContent = '[' + fr(f0 - hC(X0), 1) + ' ; ' + fr(f0 + hC(X0), 1) + ']';
      nn.aff(n); x0.aff(fr(X0, 1));
    }
    lien([nn.inp, x0.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Les observations sont tirées entre x = 3 et x = 12. La bande foncée est l’intervalle de confiance de la valeur moyenne, la bande claire l’intervalle de prévision d’une nouvelle observation. Les deux s’élargissent quand on s’éloigne des données ; quand n augmente, le premier se resserre vers la droite, le second garde une largeur minimale due à l’aléa de la nouvelle observation.');
  };

  document.querySelectorAll('.figure-int[data-figure]').forEach(function (div) {
    var fig = document.createElement('figure');
    fig.style.margin = '0'; fig.style.textAlign = 'left';
    div.appendChild(fig);
    var f = F[div.getAttribute('data-figure')];
    if (f) f(fig);
  });
})();
