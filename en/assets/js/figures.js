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
    var svg = el('svg', { viewBox: '0 0 480 410', class: 'fi-graphe', role: 'img', 'aria-label': 'Scatter plot, line and squared residuals' }, grid);
    [4, 6, 8, 10, 12, 14].forEach(function (v) { el('line', { x1: 40, x2: 460, y1: py(v), y2: py(v), stroke: '#f0f1f4' }, svg); txt(svg, 32, py(v) + 4, v, 'end'); });
    [6, 8, 10, 12, 14, 16, 18].forEach(function (v) { txt(svg, px(v), 400, v); });
    var defs = el('defs', {}, svg), cp = el('clipPath', { id: 'zone-mco' }, defs); el('rect', { x: 40, y: 20, width: 420, height: 360 }, cp);
    var g = el('g', { 'clip-path': 'url(#zone-mco)' }, svg);
    var sq = X.map(function () { return el('rect', { fill: 'rgba(232,163,61,.18)', stroke: 'rgba(217,142,4,.55)' }, g); });
    var line = el('line', { stroke: '#2448c7', 'stroke-width': 2.5 }, g);
    X.forEach(function (x, i) { el('circle', { cx: px(x), cy: py(Y[i]), r: 4.5, fill: '#16181d' }, svg); });
    el('circle', { cx: px(mx), cy: py(my), r: 6.5, fill: '#fff', stroke: '#2448c7', 'stroke-width': 2.5 }, svg);
    var c = cotes(grid, '<div class="fi-petit">Residual sum of squares</div><div class="fi-grand" data-scr></div>' +
      '<svg viewBox="0 0 240 120" style="width:100%;max-width:240px;height:auto;margin-top:8px" aria-hidden="true"><path data-curve fill="none" stroke="#c9ccd4" stroke-width="2"></path><circle data-dot r="5" fill="#2448c7"></circle><line x1="20" y1="110" x2="232" y2="110" stroke="#e7e9ee"></line></svg>' +
      '<label>Slope b = <strong data-b></strong><input type="range" min="20" max="120" step="1" value="45" aria-label="Slope of the line"></label>' +
      '<button type="button" class="lien-bouton">Place the OLS line →</button>');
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
    caption(fig, 'Hourly wage as a function of years of schooling (13 individuals, data from chapter 2). The line pivots around the mean point; each square has a residual as its side. The minimum is reached for b̂ ≈ 0.724, with â ≈ −0.014 and R² ≈ 0.908.');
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
    var svg = el('svg', { viewBox: '0 0 420 420', class: 'fi-graphe', role: 'img', 'aria-label': 'Scatter plot and regression line' }, grid);
    var p = function (v) { return 210 + v * 62; };
    el('line', { x1: 20, x2: 400, y1: 210, y2: 210, stroke: '#eceef2' }, svg); el('line', { y1: 20, y2: 400, x1: 210, x2: 210, stroke: '#eceef2' }, svg);
    var pts = Z1.map(function () { return el('circle', { r: 4, fill: '#16181d', 'fill-opacity': 0.8 }, svg); });
    var line = el('line', { stroke: '#2448c7', 'stroke-width': 2.5 }, svg);
    var c = cotes(grid, '<div class="fi-petit">Correlation coefficient r</div><div class="fi-grand" data-r></div><div class="fi-petit" style="margin-top:14px">Coefficient of determination R² = r²</div><div class="fi-grand" data-r2></div>' +
      '<label>Target correlation<input type="range" min="-99" max="99" value="70" aria-label="Correlation"></label>');
    var inp = c.querySelector('input');
    function update() {
      var r = Number(inp.value) / 100, s = Math.sqrt(1 - r * r);
      Z1.forEach(function (x, i) { var y = r * x + s * Z2[i]; pts[i].setAttribute('cx', p(x)); pts[i].setAttribute('cy', 420 - p(y)); });
      line.setAttribute('x1', p(-3)); line.setAttribute('x2', p(3)); line.setAttribute('y1', 420 - p(-3 * r)); line.setAttribute('y2', 420 - p(3 * r));
      c.querySelector('[data-r]').textContent = fr(r, 2); c.querySelector('[data-r2]').textContent = fr(r * r, 2);
    }
    inp.addEventListener('input', update); update();
    caption(fig, 'Sixty simulated observations, standardized variables. In the simple linear model, the OLS slope equals r and the R² is the square of the correlation coefficient: a very scattered cloud can have a clear slope and a low R².');
  };

  /* ---- Densité, région de rejet et p-value ---- */
  function testFigure(fig, kind) {
    var grid = document.createElement('div'); grid.className = 'fi-grille'; fig.appendChild(grid);
    var W = 480, Hh = 260, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + (Hh + 30), class: 'fi-graphe', role: 'img', 'aria-label': 'Density of the distribution under the null hypothesis and rejection region' }, grid);
    svg.style.maxWidth = '520px';
    var zone = el('path', { fill: 'rgba(179,38,30,.18)', stroke: 'none' }, svg);
    var curve = el('path', { fill: 'none', stroke: '#16181d', 'stroke-width': 2 }, svg);
    el('line', { x1: 20, x2: W - 20, y1: Hh, y2: Hh, stroke: '#c9ccd4' }, svg);
    var obs = el('line', { stroke: '#2448c7', 'stroke-width': 2.5 }, svg);
    var crit = [el('line', { stroke: '#b3261e', 'stroke-dasharray': '4 4' }, svg), el('line', { stroke: '#b3261e', 'stroke-dasharray': '4 4' }, svg)];
    var labs = el('g', {}, svg);
    var html = kind === 't'
      ? '<label>Degrees of freedom: <strong data-v="df"></strong><input type="range" min="1" max="60" value="20" data-k="df"></label>' +
        '<label>Observed statistic t: <strong data-v="t"></strong><input type="range" min="-450" max="450" value="210" data-k="t"></label>' +
        '<label>Test <select data-k="side"><option value="2">two-sided</option><option value="1">right-tailed</option><option value="-1">left-tailed</option></select></label>'
      : '<label>Numerator degrees of freedom q: <strong data-v="d1"></strong><input type="range" min="1" max="10" value="3" data-k="d1"></label>' +
        '<label>Denominator degrees of freedom: <strong data-v="d2"></strong><input type="range" min="5" max="120" value="40" data-k="d2"></label>' +
        '<label>Observed statistic F: <strong data-v="f"></strong><input type="range" min="0" max="800" value="320" data-k="f"></label>';
    html += '<label>Test level <select data-k="alpha"><option value="0.05">5%</option><option value="0.01">1%</option><option value="0.1">10%</option></select></label>' +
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
      txt(labs, X(q1), 14, 'critical value ' + fr(q1, 3), 'middle', { fill: '#b3261e' });
      var pe = c.querySelector('[data-p]'); pe.textContent = pv < 0.0001 ? '< 0,0001' : fr(pv, 4);
      var dec = c.querySelector('[data-dec]');
      dec.textContent = pv < alpha ? 'p-value < α: reject (H₀).' : 'p-value ≥ α: do not reject (H₀).';
      dec.style.color = pv < alpha ? '#b3261e' : '#1f7a4d';
    }
    c.querySelectorAll('input, select').forEach(function (e) { e.addEventListener('input', update); e.addEventListener('change', update); });
    update();
    caption(fig, kind === 't'
      ? 'Density of the Student distribution under (H₀). The red area is the rejection region at the chosen level; the p-value is the probability, under (H₀), of obtaining a statistic at least as extreme as the one observed.'
      : 'Density of the Fisher distribution under (H₀). The constraints are rejected when F exceeds the critical value, that is, when the p-value is below the level of the test.');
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
    l.innerHTML = label + (document.documentElement.lang === 'en' ? ': ' : '\u00a0: ') + '<strong></strong><input type="range" min="' + min + '" max="' + max + '" value="' + val + '" step="' + (step || 1) + '">';
    c.appendChild(l);
    var inp = l.querySelector('input');
    return { inp: inp, v: function () { return Number(inp.value); }, aff: function (s) { l.querySelector('strong').textContent = s; } };
  }
  function lien(inputs, f) { inputs.forEach(function (i) { i.addEventListener('input', f); i.addEventListener('change', f); }); }
  function graine() { return Math.floor(Math.random() * 1e9) + 1; }

  /* ---- Théorème central limite ---- */
  F['tlc'] = function (fig) {
    var gr = grille(fig);
    var R = repere(gr, { x: [-4, 4], y: [0, 0.75], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [0.2, 0.4, 0.6], label: 'Histogram of standardized means and normal density' });
    var barres = el('g', {}, R.g), courbe = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var pts = []; for (var z = -4; z <= 4.001; z += 0.05) pts.push([z, phi(z)]);
    courbe.setAttribute('d', chemin(pts, R.X, R.Y));
    var c = cotes(gr, '<div class="fi-petit">Size of each sample</div><div class="fi-grand" data-n></div>' +
      '<label>Initial distribution <select data-loi><option value="u">uniform on [0, 1]</option><option value="e">exponential</option><option value="b">Bernoulli with parameter 0.2</option></select></label>');
    var n = curseur(c, 'n', 1, 60, 1), seed = 7, nouveau = bouton(c, 'New draw →');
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
    caption(fig, 'For each size n, 3,000 samples are drawn and the histogram of their standardized means is plotted. Whatever the initial distribution, the histogram gets closer to the standard normal density (in blue) as n increases.');
  };

  /* ---- Point influent ---- */
  F['point-influent'] = function (fig) {
    var X0 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], Y0 = [3.1, 2.4, 4.0, 4.3, 4.1, 5.6, 5.2, 6.4, 6.1, 7.2];
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 21], y: [0, 16], xt: [0, 5, 10, 15, 20], yt: [0, 4, 8, 12, 16], label: 'Scatter plot with a movable point and OLS lines' });
    var sans = el('line', { stroke: GRIS, 'stroke-width': 2, 'stroke-dasharray': '6 5' }, R.g), avec = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    X0.forEach(function (x, i) { el('circle', { cx: R.X(x), cy: R.Y(Y0[i]), r: 4.5, fill: NOIR }, R.svg); });
    var pt = el('circle', { r: 7, fill: ROUGE }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Slope with the red point</div><div class="fi-grand" data-b1></div><div class="fi-petit">without it: <span data-b0></span></div><div class="fi-petit" style="margin-top:12px">Leverage of the red point</div><div class="fi-grand" data-h style="font-size:26px"></div>');
    var cx = curseur(c, 'x-coordinate of the red point', 0, 20, 18, 0.5), cy = curseur(c, 'y-coordinate of the red point', 0, 16, 2, 0.5);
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
    caption(fig, 'Ten fixed points and a red point that can be moved. A point far from the mean of the x-values has high leverage: if it departs from the trend, it makes the OLS line (in blue) pivot relative to the one estimated without it (dashed). A low-leverage point, even an outlier, moves it little.');
  };

  /* ---- Théorème de Gauss-Markov ---- */
  F['gauss-markov'] = function (fig) {
    var n = 20, X = []; for (var i = 1; i <= n; i++) X.push(i);
    var mx = moyenne(X), sxx = X.reduce(function (s, v) { return s + (v - mx) * (v - mx); }, 0);
    var gr = grille(fig);
    var R = repere(gr, { x: [0.1, 0.9], y: [0, 14], xt: [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8], label: 'Distributions of two unbiased estimators of the slope' });
    var gA = el('g', {}, R.g), gB = el('g', {}, R.g);
    el('line', { x1: R.X(0.5), x2: R.X(0.5), y1: R.Y(0), y2: R.Y(14), stroke: NOIR, 'stroke-dasharray': '3 4' }, R.svg);
    txt(R.svg, R.X(0.5), 24, 'true slope b = 0.5', 'middle', { fill: NOIR });
    var c = cotes(gr, '<div class="fi-petit">Observed variance, OLS</div><div class="fi-grand" data-v1 style="color:#2448c7"></div>' +
      '<div class="fi-petit">Observed variance, slope between the extreme points</div><div class="fi-grand" data-v2 style="color:#d98e04"></div>' +
      '<div class="fi-petit">Means: <span data-m></span></div>');
    var sig = curseur(c, 'Standard deviation of the disturbances σ', 0.5, 3, 2, 0.1), seed = 11, nouveau = bouton(c, 'New samples →');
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
      c.querySelector('[data-m]').textContent = fr(moyenne(A), 3) + ' and ' + fr(moyenne(B), 3); sig.aff(fr(s, 1));
    }
    lien([sig.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, '2,000 samples of 20 observations drawn from the model Y = 1 + 0.5 X + u. Two linear unbiased estimators of the slope: the OLS one (in blue) and the slope of the line joining the two extreme points (in orange). Both are centred on the true value, but the OLS one is much less dispersed, as the Gauss-Markov theorem states.');
  };

  /* ---- Biais d'omission ---- */
  F['biais-omission'] = function (fig) {
    var n = 200, R0 = S.rng(31), Z1 = [], Z2 = [], E = [];
    for (var i = 0; i < n; i++) { Z1.push(R0.normal()); Z2.push(R0.normal()); E.push(R0.normal()); }
    var gr = grille(fig);
    var R = repere(gr, { x: [-3, 3], y: [-9, 9], xt: [-2, -1, 0, 1, 2], yt: [-8, -4, 0, 4, 8], xl: 'X₁', yl: 'Y', label: 'Scatter plot of Y against X₁ and estimated lines' });
    var pts = Z1.map(function () { return el('circle', { r: 3, fill: NOIR, 'fill-opacity': 0.55 }, R.g); });
    var vraie = el('line', { stroke: VERT, 'stroke-width': 2, 'stroke-dasharray': '6 5' }, R.g), simple = el('line', { stroke: ROUGE, 'stroke-width': 2.5 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Slope of X₁ if X₂ is omitted</div><div class="fi-grand" data-s style="color:#b3261e"></div>' +
      '<div class="fi-petit">Slope of X₁ in the multiple model</div><div class="fi-grand" data-m style="color:#1f7a4d;font-size:26px"></div><div class="fi-petit">True value: 1</div>');
    var b2 = curseur(c, 'Effect b₂ of the omitted variable X₂', -2, 2, 1.5, 0.1), rho = curseur(c, 'Correlation between X₁ and X₂', -0.9, 0.9, 0.6, 0.05);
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
    caption(fig, 'Two hundred observations drawn from the model Y = X₁ + b₂ X₂ + u. When X₂ is omitted, the estimated slope of X₁ (red line) is about 1 + b₂ × correlation: it absorbs the effect of the omitted variable. The bias disappears if X₂ has no effect (b₂ = 0) or if it is uncorrelated with X₁. The dashed green line has the true slope.');
  };

  /* ---- Hétéroscédasticité ---- */
  F['heteroscedasticite'] = function (fig) {
    var n = 150, R0 = S.rng(41), X = [], E = [];
    for (var i = 0; i < n; i++) { X.push(1 + 9 * R0.u()); E.push(R0.normal()); }
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 11], y: [-20, 60], xt: [0, 2, 4, 6, 8, 10], yt: [-20, 0, 20, 40, 60], label: 'Scatter plot and dispersion envelope' });
    var env = el('path', { fill: 'rgba(36,72,199,.08)' }, R.g), pts = X.map(function () { return el('circle', { r: 3, fill: NOIR, 'fill-opacity': 0.6 }, R.g); });
    var ligne = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Breusch-Pagan test: nR² statistic</div><div class="fi-grand" data-bp></div><div class="fi-petit">p-value</div><div class="fi-grand" data-p style="font-size:26px"></div><div data-dec style="font-size:15px;margin-top:4px"></div>');
    var gam = curseur(c, 'Strength of heteroskedasticity', 0, 1, 0.6, 0.05);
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
      var dec = c.querySelector('[data-dec]'); dec.textContent = p < 0.05 ? 'Homoskedasticity is rejected at the 5% level.' : 'Homoskedasticity is not rejected at the 5% level.';
      dec.style.color = p < 0.05 ? ROUGE : VERT; gam.aff(fr(g, 2));
    }
    lien([gam.inp], update); update();
    caption(fig, 'A hundred and fifty observations whose disturbance standard deviation increases with X (the bluish area covers two standard deviations on either side of the true line). The Breusch-Pagan test regresses the squared residuals on X: under homoskedasticity, nR² approximately follows a χ² distribution with 1 degree of freedom.');
  };

  /* ---- Autocorrélation AR(1) et Durbin-Watson ---- */
  F['ar1'] = function (fig) {
    var n = 120, seed = 5;
    var gr = grille(fig);
    var R = repere(gr, { x: [0, n], y: [-7, 7], xt: [0, 20, 40, 60, 80, 100, 120], yt: [-6, -3, 0, 3, 6], xl: 'date t', label: 'Series of autocorrelated disturbances' });
    el('line', { x1: R.X(0), x2: R.X(n), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
    var ligne = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 1.8 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Durbin-Watson statistic</div><div class="fi-grand" data-dw></div><div class="fi-petit">First-order sample autocorrelation: <span data-r></span></div><div class="fi-petit">2(1 − ρ̂) = <span data-a></span></div>');
    var rho = curseur(c, 'Coefficient ρ of the AR(1) process', -0.95, 0.95, 0.7, 0.05), nouveau = bouton(c, 'New series →');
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
    caption(fig, 'Disturbances generated by uₜ = ρ uₜ₋₁ + vₜ. With ρ close to 1, the series forms long waves: successive errors resemble one another, and the Durbin-Watson statistic approaches 0. With a negative ρ, the series alternates in sign and the statistic approaches 4. Without autocorrelation, it is about 2.');
  };

  /* ---- Régression ridge : arbitrage biais-variance ---- */
  F['ridge'] = function (fig) {
    var n = 30, R0 = S.rng(59), X1 = [], X2 = [];
    for (var i = 0; i < n; i++) { var z = R0.normal(); X1.push(z); X2.push(0.95 * z + Math.sqrt(1 - 0.95 * 0.95) * R0.normal()); }
    var a11 = 0, a12 = 0, a22 = 0; X1.forEach(function (x, i) { a11 += x * x; a12 += x * X2[i]; a22 += X2[i] * X2[i]; });
    var M = 400, XU = [];
    for (var m = 0; m < M; m++) { var s1 = 0, s2 = 0; for (i = 0; i < n; i++) { var u = R0.normal(); s1 += X1[i] * u; s2 += X2[i] * u; } XU.push([s1, s2]); }
    var gr = grille(fig);
    var R = repere(gr, { x: [-1.5, 3.5], y: [-1.5, 3.5], xt: [-1, 0, 1, 2, 3], yt: [-1, 0, 1, 2, 3], xl: 'estimate of b₁', yl: 'estimate of b₂', label: 'Cloud of the estimates of two coefficients over 400 samples', h: 420 });
    var gp = el('g', {}, R.g);
    el('circle', { cx: R.X(1), cy: R.Y(1), r: 7, fill: 'none', stroke: VERT, 'stroke-width': 3 }, R.svg);
    var moy = el('circle', { r: 6, fill: ROUGE }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Mean squared error</div><div class="fi-grand" data-eq></div><div class="fi-petit">OLS (λ = 0): <span data-e0></span></div>' +
      '<div class="fi-petit" style="margin-top:10px">Bias (mean − true value): <span data-b></span></div><div class="fi-petit">Total variance: <span data-v></span></div>');
    var lam = curseur(c, 'Penalty λ', 0, 60, 0, 1);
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
    caption(fig, 'Two regressors with correlation 0.95, true values b₁ = b₂ = 1 (green circle). Each blue point is the estimate obtained on one sample. With OLS (λ = 0), the estimates are unbiased but very dispersed along a diagonal: the two effects are poorly separated. As λ increases, the cloud tightens and shifts towards the origin (red point: mean of the estimates): some bias is accepted in exchange for a much smaller variance.');
  };

  /* ---- R² et R² ajusté ---- */
  F['r2-ajuste'] = function (fig) {
    var n = 60, KMAX = 20, seed = 1, res = [];
    var gr = grille(fig);
    var R = repere(gr, { x: [-0.5, KMAX + 0.5], y: [0, 1], xt: [0, 5, 10, 15, 20], yt: [0, 0.25, 0.5, 0.75, 1], xl: 'useless variables added', label: 'R² and adjusted R² against the number of useless variables' });
    var c1 = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g), c2 = el('path', { fill: 'none', stroke: ORANGE, 'stroke-width': 2.5 }, R.g);
    var p1 = el('circle', { r: 6, fill: BLEU }, R.svg), p2 = el('circle', { r: 6, fill: ORANGE }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">R²</div><div class="fi-grand" data-r style="color:#2448c7"></div><div class="fi-petit">Adjusted R²</div><div class="fi-grand" data-ra style="color:#d98e04"></div>');
    var k = curseur(c, 'Number of variables unrelated to Y', 0, KMAX, 0), nouveau = bouton(c, 'New data →');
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
    caption(fig, 'Sixty observations from a model Y = 1 + X + u, to which randomly drawn variables unrelated to Y are added. The R² (in blue) increases with each addition, whatever is added. The adjusted R² (in orange) accounts for the degrees of freedom lost: it increases only if the new variable contributes enough, and here it tends to fall. New data show that chance can sometimes make it rise: it is a safeguard, not a guarantee.');
  };

  /* ---- Doubles différences ---- */
  F['diff-in-diff'] = function (fig) {
    var gr = grille(fig);
    var R = repere(gr, { x: [-0.3, 1.3], y: [0, 140], xt: [], yt: [0, 20, 40, 60, 80, 100, 120, 140], label: 'Change in the treated group and the control group before and after the treatment' });
    txt(R.svg, R.X(0), R.h - R.mb + 18, 'before'); txt(R.svg, R.X(1), R.h - R.mb + 18, 'after');
    el('line', { x1: R.X(0.5), x2: R.X(0.5), y1: R.Y(0), y2: R.Y(140), stroke: '#e7e9ee', 'stroke-dasharray': '3 4' }, R.svg);
    var lt = el('line', { stroke: GRIS, 'stroke-width': 2.5 }, R.svg), lT = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.svg), lC = el('line', { stroke: BLEU, 'stroke-width': 2, 'stroke-dasharray': '6 5', 'stroke-opacity': 0.6 }, R.svg);
    var fl = el('line', { stroke: ROUGE, 'stroke-width': 3 }, R.svg);
    var pts = [0, 1, 2, 3].map(function () { return el('circle', { r: 5.5 }, R.svg); });
    var lab = el('g', {}, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Difference-in-differences estimator</div><div class="fi-grand" data-dd style="color:#b3261e"></div>' +
      '<div class="fi-petit" style="margin-top:10px">After-only comparison: <span data-a></span></div><div class="fi-petit">Before-after comparison of the treated group: <span data-b></span></div>');
    var ec = curseur(c, 'Initial gap between the groups', -30, 30, 15), tr = curseur(c, 'Common trend', -20, 30, 12), ef = curseur(c, 'True effect of the treatment', -20, 30, 10);
    function update() {
      var C0 = 40, C1 = C0 + tr.v(), T0 = C0 + ec.v(), T1 = T0 + tr.v() + ef.v(), Tc = T0 + tr.v();
      lt.setAttribute('x1', R.X(0)); lt.setAttribute('y1', R.Y(C0)); lt.setAttribute('x2', R.X(1)); lt.setAttribute('y2', R.Y(C1));
      lT.setAttribute('x1', R.X(0)); lT.setAttribute('y1', R.Y(T0)); lT.setAttribute('x2', R.X(1)); lT.setAttribute('y2', R.Y(T1));
      lC.setAttribute('x1', R.X(0)); lC.setAttribute('y1', R.Y(T0)); lC.setAttribute('x2', R.X(1)); lC.setAttribute('y2', R.Y(Tc));
      fl.setAttribute('x1', R.X(1.04)); fl.setAttribute('x2', R.X(1.04)); fl.setAttribute('y1', R.Y(Tc)); fl.setAttribute('y2', R.Y(T1));
      [[0, C0, GRIS], [1, C1, GRIS], [0, T0, BLEU], [1, T1, BLEU]].forEach(function (q, i) { pts[i].setAttribute('cx', R.X(q[0])); pts[i].setAttribute('cy', R.Y(q[1])); pts[i].setAttribute('fill', q[2]); });
      vider(lab);
      txt(lab, R.X(1) + 14, R.Y(C1) + 4, 'control', 'start', { fill: GRIS }); txt(lab, R.X(1) + 14, R.Y(T1) + 4, 'treated', 'start', { fill: BLEU });
      c.querySelector('[data-dd]').textContent = fr((T1 - T0) - (C1 - C0), 1);
      c.querySelector('[data-a]').textContent = fr(T1 - C1, 1); c.querySelector('[data-b]').textContent = fr(T1 - T0, 1);
      ec.aff(ec.v()); tr.aff(tr.v()); ef.aff(ef.v());
    }
    lien([ec.inp, tr.inp, ef.inp], update); update();
    caption(fig, 'The treated group (in blue) and the control group (in grey), before and after the treatment. The dashed line shows the path the treated group would have followed without treatment, under the parallel trends assumption. Comparing the groups afterwards mixes the effect with the initial gap; comparing before and after mixes the effect with the common trend. The difference in differences (red arrow) isolates the effect.');
  };

  /* ---- Modèle de probabilité linéaire et logit ---- */
  F['logit-mpl'] = function (fig) {
    var n = 120, seed = 23;
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 10], y: [-0.3, 1.3], xt: [0, 2, 4, 6, 8, 10], yt: [0, 0.5, 1], label: 'Binary variable, linear probability model line and logit curve' });
    el('rect', { x: R.X(0), y: R.Y(1.3), width: R.X(10) - R.X(0), height: R.Y(1) - R.Y(1.3), fill: 'rgba(179,38,30,.06)' }, R.g);
    el('rect', { x: R.X(0), y: R.Y(0), width: R.X(10) - R.X(0), height: R.Y(-0.3) - R.Y(0), fill: 'rgba(179,38,30,.06)' }, R.g);
    var gp = el('g', {}, R.g), droite = el('line', { stroke: ROUGE, 'stroke-width': 2.5 }, R.g), courbe = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Probabilities predicted outside [0, 1] by the LPM</div><div class="fi-grand" data-h style="color:#b3261e"></div>' +
      '<div class="fi-petit">Slope of the LPM: <span data-b></span></div>');
    var pe = curseur(c, 'Sharpness of the relationship', 0.3, 3, 1.2, 0.1), nouveau = bouton(c, 'New sample →');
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
      c.querySelector('[data-h]').textContent = Math.round(100 * hors / n) + '%'; c.querySelector('[data-b]').textContent = fr(d.b, 3); pe.aff(fr(k, 1));
    }
    lien([pe.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'A variable equal to 0 or 1 (for example: the customer buys or not), as a function of a variable X. The linear probability model line (in red) predicts negative “probabilities” or ones above 1 in the pink areas; the logit curve (in blue), estimated by maximum likelihood, always stays between 0 and 1.');
  };

  /* ---- Intervalles de confiance ---- */
  F['ic-couverture'] = function (fig) {
    var K = 50, seed = 2;
    var gr = grille(fig);
    var R = repere(gr, { x: [6, 14], y: [0, K + 1], xt: [6, 8, 10, 12, 14], yt: [], label: 'Fifty confidence intervals for a mean', h: 400, ml: 20 });
    el('line', { x1: R.X(10), x2: R.X(10), y1: R.Y(0), y2: R.Y(K + 1), stroke: NOIR, 'stroke-dasharray': '3 4' }, R.svg);
    var gs = el('g', {}, R.g);
    var c = cotes(gr, '<div class="fi-petit">Intervals containing the true value 10</div><div class="fi-grand" data-k></div>' +
      '<label>Confidence level <select data-niv><option value="0.9">90%</option><option value="0.95" selected>95%</option><option value="0.99">99%</option></select></label>');
    var nn = curseur(c, 'Size of each sample', 5, 100, 20), nouveau = bouton(c, 'New samples →'), niv = c.querySelector('[data-niv]');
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
      c.querySelector('[data-k]').textContent = ok + ' out of ' + K; nn.aff(n);
    }
    lien([nn.inp, niv], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Fifty samples drawn from a normal distribution with expectation 10 and standard deviation 2; for each, the Student confidence interval for the expectation. At the 95% level, about 5% of the intervals (in red) miss the true value: the confidence level is a property of the method, not of a particular interval. The intervals shorten as n increases.');
  };

  /* ---- Loi normale : probabilité d'un intervalle ---- */
  F['loi-normale'] = function (fig) {
    var gr = grille(fig);
    var R = repere(gr, { x: [-6, 6], y: [0, 0.85], xt: [-6, -4, -2, 0, 2, 4, 6], yt: [0.2, 0.4, 0.6, 0.8], label: 'Normal density and probability of an interval' });
    var zone = el('path', { fill: 'rgba(36,72,199,.18)' }, R.g), courbe = el('path', { fill: 'none', stroke: NOIR, 'stroke-width': 2 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">ℙ(a ≤ X ≤ b)</div><div class="fi-grand" data-p></div><div class="fi-petit">standardized bounds: <span data-z></span></div>');
    var mu = curseur(c, 'Expectation μ', -3, 3, 0, 0.1), sg = curseur(c, 'Standard deviation σ', 0.5, 3, 1, 0.1), a = curseur(c, 'Bound a', -6, 6, -1.96, 0.01), b = curseur(c, 'Bound b', -6, 6, 1.96, 0.01);
    function update() {
      var m = mu.v(), s = sg.v(), lo = Math.min(a.v(), b.v()), hi = Math.max(a.v(), b.v()), pts = [], z = [];
      for (var x = -6; x <= 6.001; x += 0.05) pts.push([x, phi((x - m) / s) / s]);
      courbe.setAttribute('d', chemin(pts, R.X, R.Y));
      for (x = lo; x <= hi + 1e-9; x += Math.max((hi - lo) / 120, 0.01)) z.push([x, phi((x - m) / s) / s]);
      zone.setAttribute('d', z.length ? 'M' + R.X(lo) + ' ' + R.Y(0) + chemin(z, R.X, R.Y).replace('M', 'L') + 'L' + R.X(hi) + ' ' + R.Y(0) + 'Z' : '');
      var za = (lo - m) / s, zb = (hi - m) / s;
      c.querySelector('[data-p]').textContent = fr(Phi(zb) - Phi(za), 4); c.querySelector('[data-z]').textContent = fr(za, 2) + ' and ' + fr(zb, 2);
      mu.aff(fr(m, 1)); sg.aff(fr(s, 1)); a.aff(fr(a.v(), 2)); b.aff(fr(b.v(), 2));
    }
    lien([mu.inp, sg.inp, a.inp, b.inp], update); update();
    caption(fig, 'The probability that a Gaussian variable falls between a and b is the area under the density. It depends only on the standardized bounds (a − μ)/σ and (b − μ)/σ: this is why a single table, that of the standard normal distribution, is enough. Between −1.96 and 1.96 lies 95% of the standard normal distribution.');
  };

  /* ---- ANOVA à un facteur ---- */
  F['anova'] = function (fig) {
    var ng = 3, nj = 15, R0 = S.rng(71), Z = [];
    for (var g = 0; g < ng; g++) { var col = []; for (var j = 0; j < nj; j++) col.push(R0.normal()); var mc = moyenne(col); Z.push(col.map(function (v) { return v - mc; })); }
    var gr = grille(fig);
    var R = repere(gr, { x: [0.4, 3.6], y: [0, 24], xt: [], yt: [0, 6, 12, 18, 24], label: 'Observations from three groups, group means and overall mean' });
    ['group A', 'group B', 'group C'].forEach(function (s, g2) { txt(R.svg, R.X(g2 + 1), R.h - R.mb + 18, s); });
    var gen = el('line', { stroke: NOIR, 'stroke-dasharray': '6 5' }, R.g), gp = el('g', {}, R.g);
    var c = cotes(gr, '<div class="fi-petit">Statistic F = (ESS/2) / (RSS/42)</div><div class="fi-grand" data-f></div><div class="fi-petit">p-value: <span data-p></span></div>' +
      '<div class="fi-petit">ESS (between): <span data-e></span> · RSS (within): <span data-r></span></div>');
    var d = curseur(c, 'Gap between the group means', 0, 4, 1, 0.1), s = curseur(c, 'Dispersion within the groups', 0.5, 5, 3, 0.1);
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
      dec.textContent = p < 0.05 ? 'At the 5% level, the means differ significantly.' : 'At the 5% level, no difference in means can be concluded.';
      dec.style.color = p < 0.05 ? ROUGE : VERT; d.aff(fr(dd, 1)); s.aff(fr(ss, 1));
    }
    lien([d.inp, s.inp], update); update();
    caption(fig, 'Three groups of fifteen observations (for example, customer satisfaction in three shops). The blue lines are the group means, the dashed line the overall mean. ANOVA compares the dispersion between the groups (ESS) with the dispersion within the groups (RSS): the same gap between means is significant if the groups are homogeneous, and no longer so if they are very dispersed.');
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
    var R = repere(gr, { x: [-3.2, 3.2], y: [-3.2, 3.2], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [-3, -2, -1, 0, 1, 2, 3], xl: 'variable 1 (standardized)', yl: 'variable 2 (standardized)', label: 'Standardized scatter plot, projection axis and projections', h: 420 });
    var gproj = el('g', {}, R.g), axe = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    P.forEach(function (p) { el('circle', { cx: R.X(p[0]), cy: R.Y(p[1]), r: 3.5, fill: NOIR, 'fill-opacity': 0.7 }, R.svg); });
    var c = cotes(gr, '<div class="fi-petit">Share of inertia kept by the axis</div><div class="fi-grand" data-pc></div><div class="fi-petit">Projected inertia: <span data-in></span> out of a total of 2</div>' +
      '<div class="fi-petit">Eigenvalues of the correlation matrix: <span data-vp></span></div>');
    var th = curseur(c, 'Angle of the axis (in degrees)', -90, 90, -30, 1), go = bouton(c, 'Place the first principal axis →');
    function update() {
      var a = th.v() * Math.PI / 180, u = [Math.cos(a), Math.sin(a)], inert = 0;
      axe.setAttribute('x1', R.X(-4 * u[0])); axe.setAttribute('y1', R.Y(-4 * u[1])); axe.setAttribute('x2', R.X(4 * u[0])); axe.setAttribute('y2', R.Y(4 * u[1]));
      vider(gproj);
      P.forEach(function (p) {
        var t = p[0] * u[0] + p[1] * u[1]; inert += t * t / n;
        el('line', { x1: R.X(p[0]), y1: R.Y(p[1]), x2: R.X(t * u[0]), y2: R.Y(t * u[1]), stroke: '#c9ccd4' }, gproj);
        el('circle', { cx: R.X(t * u[0]), cy: R.Y(t * u[1]), r: 2.5, fill: BLEU }, gproj);
      });
      c.querySelector('[data-pc]').textContent = fr(100 * inert / 2, 1) + '%'; c.querySelector('[data-in]').textContent = fr(inert, 3);
      c.querySelector('[data-vp]').textContent = fr(1 + r, 3) + ' and ' + fr(1 - r, 3); th.aff(th.v() + '°');
    }
    lien([th.inp], update); go.addEventListener('click', function () { th.inp.value = r >= 0 ? 45 : -45; update(); }); update();
    caption(fig, 'Sixty individuals described by two standardized, correlated variables. We look for the line on which the projections (blue points) are most dispersed, that is, the one that keeps the most inertia. For two standardized variables, it is the first diagonal (or the second if the correlation is negative), and the inertia kept is the largest eigenvalue, 1 + |r|.');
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
    var Rn = repere(gr, { x: [0, 10], y: [0, 6.5], xt: [0, 2, 4, 6, 8, 10], yt: [0, 2, 4, 6], label: 'Cloud of individuals coloured by class', w: 360, h: 300 });
    var Rd = repere(gr, { x: [-0.5, n - 0.5], y: [0, hmax * 1.08], xt: [], yt: [], label: 'Dendrogram of the classification by Ward’s method', w: 360, h: 300, ml: 14 });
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
    var c = cotes(gr, '<div class="fi-petit">Share of between-class inertia (R²)</div><div class="fi-grand" data-r2></div><div class="fi-petit">Within-class inertia: <span data-intra></span></div>');
    var k = curseur(c, 'Number of classes', 1, n, 3);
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
      c.querySelector('[data-r2]').textContent = fr(100 * (1 - intra / IT), 1) + '%'; c.querySelector('[data-intra]').textContent = fr(intra / n, 3); k.aff(kk);
    }
    lien([k.inp], update); update();
    caption(fig, 'Twelve individuals classified by Ward’s method. At each step, the two classes whose union increases the within-class inertia the least are merged; the height of a merger in the dendrogram is this increase. Cutting the dendrogram (red line) sets the number of classes; the cut is made where mergers become much more costly.');
  };

  /* ---- Bandes de Bollinger ---- */
  function bornesCours(vals) {
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals), pas = hi - lo > 120 ? 40 : 20;
    lo = Math.floor(lo / pas) * pas; hi = Math.ceil(hi / pas) * pas;
    var t = []; for (var v = lo; v <= hi + 1e-9; v += pas) t.push(v);
    return { y: [lo, hi], yt: t };
  }
  F['bollinger'] = function (fig) {
    var T = 160, seed = 13, R = null, P = [];
    var gr = grille(fig);
    var c = cotes(gr, '<div class="fi-petit">Closes outside the bands</div><div class="fi-grand" data-h></div>');
    var w = curseur(c, 'Moving average window (days)', 5, 50, 20), k = curseur(c, 'Number of standard deviations', 1, 3, 2, 0.1), nouveau = bouton(c, 'New path →');
    var bande, mm, prix, gs;
    function serie() {
      var R2 = S.rng(seed), p = 100; P = []; for (var t = 0; t < T; t++) { p *= Math.exp(0.0004 + 0.018 * R2.normal()); P.push(p); }
      if (R) gr.removeChild(R.svg);
      var bb = bornesCours(P);
      R = repere(gr, { x: [0, T], y: bb.y, xt: [0, 40, 80, 120, 160], yt: bb.yt, xl: 'days', label: 'Simulated price, moving average and Bollinger bands', w: 520, yf: function (v) { return String(v); } });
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
      c.querySelector('[data-h]').textContent = fr(100 * hors / tot, 1) + '%'; w.aff(ww); k.aff(fr(kk, 1));
    }
    lien([w.inp, k.inp], update); nouveau.addEventListener('click', function () { seed = graine(); serie(); update(); });
    serie(); update();
    caption(fig, 'A simulated price (in black), its moving average (in blue) and the bands located k moving standard deviations on either side. Closes above the upper band (in red) or below the lower band (in green) are the signals that strategies based on this indicator look for. The bands widen when volatility increases.');
  };

  /* ---- Drawdown ---- */
  F['drawdown'] = function (fig) {
    var T = 250, seed = 29, R = null;
    var gr = grille(fig);
    var c = cotes(gr, '<div class="fi-petit">Maximum drawdown</div><div class="fi-grand" data-dd style="color:#b3261e"></div><div class="fi-petit">Total performance: <span data-perf></span></div>');
    var vol = curseur(c, 'Daily volatility (%)', 0.5, 3, 1.5, 0.1), nouveau = bouton(c, 'New path →');
    function update() {
      var R2 = S.rng(seed), s2 = vol.v() / 100, v = 100, V = [], M = [], mx = 100, dd = 0, iPic = 0, iCreux = 0, pic = 0;
      for (var t = 0; t < T; t++) {
        v *= Math.exp(0.0005 + s2 * R2.normal()); V.push(v);
        if (v > mx) { mx = v; pic = t; } M.push(mx);
        if ((mx - v) / mx > dd) { dd = (mx - v) / mx; iPic = pic; iCreux = t; }
      }
      if (R) gr.removeChild(R.svg);
      var bb = bornesCours(V.concat(M, [100]));
      R = repere(gr, { x: [0, T], y: bb.y, xt: [0, 50, 100, 150, 200, 250], yt: bb.yt, xl: 'days', label: 'Value of a strategy, running maximum and maximum drawdown', w: 520, yf: function (q) { return String(q); } });
      gr.insertBefore(R.svg, c);
      var zone = el('path', { fill: 'rgba(179,38,30,.14)' }, R.g), sommet = el('path', { fill: 'none', stroke: GRIS, 'stroke-width': 1.5, 'stroke-dasharray': '5 4' }, R.g), val = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 1.8 }, R.g);
      val.setAttribute('d', chemin(V.map(function (y, t2) { return [t2, y]; }), R.X, R.Y)); sommet.setAttribute('d', chemin(M.map(function (y, t2) { return [t2, y]; }), R.X, R.Y));
      var haut = [], bas = [];
      for (t = iPic; t <= iCreux; t++) { haut.push([t, M[t]]); bas.unshift([t, V[t]]); }
      zone.setAttribute('d', haut.length ? chemin(haut.concat(bas), R.X, R.Y) + 'Z' : '');
      c.querySelector('[data-dd]').textContent = fr(100 * dd, 1) + '%'; c.querySelector('[data-perf]').textContent = fr(100 * (V[T - 1] / 100 - 1), 1) + '%';
      vol.aff(fr(vol.v(), 1));
    }
    lien([vol.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Value of a strategy starting from 100 (in blue) and its running maximum (dashed). The red area marks the maximum drawdown: the largest fall between a peak and the trough that follows it, that is, the loss that an investor who entered at the worst moment would have suffered. Two strategies with the same final performance can have very different drawdowns.');
  };

  /* ---- Courbe logistique ---- */
  F['logistique'] = function (fig) {
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 30], y: [0, 105], xt: [0, 5, 10, 15, 20, 25, 30], yt: [0, 25, 50, 75, 100], xl: 'years', yl: 'ownership rate (%)', label: 'Logistic curve and inflection point' });
    var sat = el('line', { stroke: GRIS, 'stroke-dasharray': '5 4' }, R.g), courbe = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var vert = el('line', { stroke: ROUGE, 'stroke-dasharray': '4 4' }, R.g), pt = el('circle', { r: 6, fill: ROUGE }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Inflection point t* = −b/c</div><div class="fi-grand" data-t></div><div class="fi-petit">Maximum growth ac/4: <span data-v></span> point(s) per year</div>');
    var a = curseur(c, 'Saturation a (%)', 30, 100, 90), b = curseur(c, 'Position b', -12, 0, -6, 0.1), cc = curseur(c, 'Speed c', 0.1, 1.5, 0.5, 0.05);
    function update() {
      var A = a.v(), B = b.v(), Cc = cc.v(), pts = [];
      for (var t = 0; t <= 30.001; t += 0.25) pts.push([t, A / (1 + Math.exp(-(B + Cc * t)))]);
      courbe.setAttribute('d', chemin(pts, R.X, R.Y));
      sat.setAttribute('x1', R.X(0)); sat.setAttribute('x2', R.X(30)); sat.setAttribute('y1', R.Y(A)); sat.setAttribute('y2', R.Y(A));
      var ts = -B / Cc;
      vert.setAttribute('x1', R.X(ts)); vert.setAttribute('x2', R.X(ts)); vert.setAttribute('y1', R.Y(0)); vert.setAttribute('y2', R.Y(A / 2));
      pt.setAttribute('cx', R.X(Math.min(ts, 30))); pt.setAttribute('cy', R.Y(A / 2)); pt.setAttribute('visibility', ts <= 30 ? 'visible' : 'hidden');
      c.querySelector('[data-t]').textContent = fr(ts, 1) + ' years'; c.querySelector('[data-v]').textContent = fr(A * Cc / 4, 1);
      a.aff(A); b.aff(fr(B, 1)); cc.aff(fr(Cc, 2));
    }
    lien([a.inp, b.inp, cc.inp], update); update();
    caption(fig, 'Ownership rate y(t) = a / (1 + e^−(b + ct)). The curve starts from 0, accelerates, then slows down as it approaches the saturation level a (grey dashes). The inflection point (in red) is reached when half of the saturation level is reached: this is where diffusion is fastest.');
  };

  /* ---- Test de Chow ---- */
  F['chow'] = function (fig) {
    var n1 = 30, n2 = 30, R0 = S.rng(97), X = [], E = [];
    for (var i = 0; i < n1 + n2; i++) { X.push(1 + 9 * R0.u()); E.push(R0.normal()); }
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 11], y: [-5, 35], xt: [0, 2, 4, 6, 8, 10], yt: [0, 10, 20, 30], label: 'Two subsamples, separate lines and common line' });
    var pts = X.map(function (x, i2) { return el('circle', { r: 3.5, fill: i2 < n1 ? GRIS : BLEU, 'fill-opacity': 0.75 }, R.g); });
    var l1 = el('line', { stroke: GRIS, 'stroke-width': 2.5 }, R.g), l2 = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g), lc = el('line', { stroke: ROUGE, 'stroke-width': 2, 'stroke-dasharray': '6 5' }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Chow statistic F(2, 56)</div><div class="fi-grand" data-f></div><div class="fi-petit">p-value: <span data-p></span></div>' +
      '<div class="fi-petit">Common RSS: <span data-c></span> · RSS₁ + RSS₂: <span data-nc></span></div><div data-dec style="font-size:15px;margin-top:6px"></div>');
    var dp = curseur(c, 'Change in slope after the break', -1.5, 1.5, 0.6, 0.05), dc = curseur(c, 'Change in constant', -6, 6, 0, 0.5);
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
      var dec = c.querySelector('[data-dec]'); dec.textContent = p < 0.05 ? 'Stability of the coefficients is rejected at the 5% level.' : 'Stability is not rejected at the 5% level.';
      dec.style.color = p < 0.05 ? ROUGE : VERT; dp.aff(fr(dp.v(), 2)); dc.aff(fr(dc.v(), 1));
    }
    lien([dp.inp, dc.inp], update); update();
    caption(fig, 'Thirty observations before the break (in grey) and thirty after (in blue), with their OLS lines estimated separately and the common line (red dashes). The Chow test compares the residual sum of squares of the common line with that of the two separate lines: the sharper the break, the more imposing a common line worsens the fit.');
  };

  /* ---- Intervalle de prévision ---- */
  F['prevision'] = function (fig) {
    var seed = 19;
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 20], y: [-5, 40], xt: [0, 5, 10, 15, 20], yt: [0, 10, 20, 30, 40], label: 'OLS line, confidence interval and prediction interval' });
    var bP = el('path', { fill: 'rgba(36,72,199,.10)' }, R.g), bC = el('path', { fill: 'rgba(36,72,199,.26)' }, R.g), ligne = el('line', { stroke: BLEU, 'stroke-width': 2.5 }, R.g), gp = el('g', {}, R.g);
    var marque = el('line', { stroke: ROUGE, 'stroke-dasharray': '4 4' }, R.g);
    var c = cotes(gr, '<div class="fi-petit">95% prediction interval at x₀</div><div class="fi-grand" data-ip style="font-size:26px"></div><div class="fi-petit">Confidence interval for the mean: <span data-ic></span></div>');
    var nn = curseur(c, 'Number of observations', 5, 100, 15), x0 = curseur(c, 'Forecast point x₀', 0, 20, 17, 0.5), nouveau = bouton(c, 'New sample →');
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
    caption(fig, 'The observations are drawn between x = 3 and x = 12. The dark band is the confidence interval for the mean value, the light band the prediction interval for a new observation. Both widen further away from the data; as n increases, the first one tightens towards the line, while the second keeps a minimum width due to the randomness of the new observation.');
  };


  /* =====================================================================
     Figures ajoutées : hétéroscédasticité en 3D, moindres carrés pondérés,
     autocorrélation (nuage et corrélogramme), zones de Durbin-Watson,
     multicolinéarité, géométrie des moindres carrés en 3D
     ===================================================================== */

  /* projection orthographique : rotation autour de l'axe vertical (theta), puis inclinaison (phi) */
  function projection3d(theta, phi, echelle, cx, cy) {
    var ct = Math.cos(theta), st = Math.sin(theta), cp = Math.cos(phi), sp = Math.sin(phi);
    return function (p) {
      var x1 = ct * p[0] + st * p[2], z1 = -st * p[0] + ct * p[2];
      var y2 = cp * p[1] - sp * z1, z2 = sp * p[1] + cp * z1;
      return [cx + echelle * x1, cy - echelle * y2, z2];
    };
  }
  /* rotation à la souris ou au doigt */
  function glisser(svg, etat, f) {
    var x0 = null, y0 = null, t0, p0;
    svg.style.touchAction = 'pan-y'; svg.style.cursor = 'grab';
    svg.addEventListener('pointerdown', function (e) { x0 = e.clientX; y0 = e.clientY; t0 = etat.theta; p0 = etat.phi; svg.setPointerCapture(e.pointerId); svg.style.cursor = 'grabbing'; });
    svg.addEventListener('pointermove', function (e) {
      if (x0 === null) return;
      etat.theta = t0 + (e.clientX - x0) / 120;
      etat.phi = Math.max(-0.2, Math.min(1.2, p0 + (e.clientY - y0) / 160));
      f();
    });
    function fin() { x0 = null; svg.style.cursor = 'grab'; }
    svg.addEventListener('pointerup', fin); svg.addEventListener('pointercancel', fin);
  }
  function pts2d(liste) { return liste.map(function (q, i) { return (i ? 'L' : 'M') + q[0].toFixed(1) + ' ' + q[1].toFixed(1); }).join(''); }

  /* ---- Hétéroscédasticité en 3D : lois conditionnelles de Y sachant X ---- */
  F['hetero-3d'] = function (fig) {
    var gr = grille(fig);
    var svg = el('svg', { viewBox: '0 0 480 310', class: 'fi-graphe', role: 'img', 'aria-label': 'Conditional densities of Y given X in three dimensions' }, gr);
    var c = cotes(gr, '<div class="fi-petit">Standard deviation of the disturbances</div><div class="fi-grand" data-sd style="font-size:26px"></div><div class="fi-petit" data-cas style="margin-top:6px"></div>');
    var gam = curseur(c, 'Strength of heteroskedasticity', 0, 1, 0.6, 0.05);
    var etat = { theta: -0.78, phi: 0.52 };
    var R0 = S.rng(17), X = [], E = [];
    for (var i = 0; i < 90; i++) { X.push(1 + 9 * R0.u()); E.push(R0.normal()); }
    var g = el('g', {}, svg);
    var xs = [1.5, 4, 6.5, 9];
    function sd(x, gm) { return 1.5 * (1 + gm * (x - 1)); }
    function dessine() {
      while (g.firstChild) g.removeChild(g.firstChild);
      var gm = gam.v();
      var P = projection3d(etat.theta, etat.phi, 142, 262, 158);
      /* Y horizontal, densité verticale, X en profondeur */
      var W = function (x, y, f) { return P([(y - 20) / 32, f, -(x - 5.5) / 4.5]); };
      var coins = [[1, -10], [10, -10], [10, 50], [1, 50]].map(function (q) { return W(q[0], q[1], 0); });
      el('path', { d: pts2d(coins) + 'Z', fill: '#f6f7f9', stroke: '#e7e9ee' }, g);
      var o = W(1, -10, 0), ax = W(10.6, -10, 0), ay = W(1, 53, 0), az = W(1, -10, 0.85);
      el('line', { x1: o[0], y1: o[1], x2: ax[0], y2: ax[1], stroke: GRIS }, g); txt(g, ax[0], ax[1] - 6, 'X', 'middle', { fill: NOIR });
      el('line', { x1: o[0], y1: o[1], x2: ay[0], y2: ay[1], stroke: GRIS }, g); txt(g, ay[0] + 6, ay[1] + 4, 'Y', 'start', { fill: NOIR });
      el('line', { x1: o[0], y1: o[1], x2: az[0], y2: az[1], stroke: GRIS, 'stroke-dasharray': '3 3' }, g); txt(g, az[0], az[1] - 6, 'density', 'middle');
      X.forEach(function (x, i2) {
        var y = 2 + 2.5 * x + sd(x, gm) * E[i2]; if (y < -10 || y > 50) return;
        var q = W(x, y, 0); el('circle', { cx: q[0], cy: q[1], r: 2, fill: NOIR, 'fill-opacity': 0.45 }, g);
      });
      var d0 = W(1, 4.5, 0), d1 = W(10, 27, 0);
      el('line', { x1: d0[0], y1: d0[1], x2: d1[0], y2: d1[1], stroke: BLEU, 'stroke-width': 2.5 }, g);
      /* cloches : de la plus lointaine à la plus proche */
      var courbes = xs.map(function (x) {
        var m = 2 + 2.5 * x, s = sd(x, gm), pts = [], base = [];
        for (var k = -60; k <= 60; k++) {
          var y = m + s * 3 * k / 60; if (y < -10 || y > 50) continue;
          var f = Math.exp(-0.5 * Math.pow((y - m) / s, 2)) / (s * Math.sqrt(2 * Math.PI)) * 3;
          pts.push(W(x, y, f)); base.push(W(x, y, 0));
        }
        var pied = W(x, m, 0), sommet = W(x, m, 3 / (s * Math.sqrt(2 * Math.PI)));
        return { pts: pts, base: base, z: pied[2], pied: pied, sommet: sommet };
      }).sort(function (a, b) { return a.z - b.z; });
      courbes.forEach(function (cb) {
        if (!cb.pts.length) return;
        el('path', { d: pts2d(cb.pts.concat(cb.base.slice().reverse())) + 'Z', fill: 'rgba(36,72,199,.14)', stroke: 'none' }, g);
        el('line', { x1: cb.pied[0], y1: cb.pied[1], x2: cb.sommet[0], y2: cb.sommet[1], stroke: BLEU, 'stroke-width': 1, 'stroke-dasharray': '2 3' }, g);
        el('path', { d: pts2d(cb.pts), fill: 'none', stroke: BLEU, 'stroke-width': 1.8 }, g);
      });
      c.querySelector('[data-sd]').textContent = fr(sd(1, gm), 1) + ' → ' + fr(sd(10, gm), 1);
      c.querySelector('[data-cas]').textContent = gm < 0.025 ? 'Homoskedasticity: all the bells are identical.' : 'Heteroskedasticity: the bells flatten out as X increases.';
      gam.aff(fr(gm, 2));
    }
    glisser(svg, etat, dessine);
    lien([gam.inp], dessine); dessine();
    caption(fig, 'Each bell represents the distribution of Y given X = x, centred on the regression line. Under homoskedasticity, all the bells have the same width; here, their spread increases with X, so that the observations move further and further away from the line. Drag the graph to rotate it.');
  };

  /* ---- Moindres carrés pondérés ---- */
  F['mcp'] = function (fig) {
    var n = 60, seed = 23;
    var gr = grille(fig);
    var R = repere(gr, { x: [0, 11], y: [-10, 50], xt: [0, 2, 4, 6, 8, 10], yt: [-10, 0, 10, 20, 30, 40, 50], label: 'OLS and weighted least squares lines' });
    var pts = [], i;
    for (i = 0; i < n; i++) pts.push(el('circle', { fill: NOIR, 'fill-opacity': 0.55 }, R.g));
    var lv = el('line', { stroke: BLEU, 'stroke-width': 1.5, 'stroke-dasharray': '5 4' }, R.g);
    var lo = el('line', { stroke: GRIS, 'stroke-width': 2.5 }, R.g), lp = el('line', { stroke: ROUGE, 'stroke-width': 2.5 }, R.g);
    var c = cotes(gr, '<div class="fi-petit"><span style="color:#8a8f9b">■</span> OLS slope</div><div class="fi-grand" data-bo style="font-size:26px"></div><div class="fi-petit"><span style="color:#b3261e">■</span> weighted least squares slope</div><div class="fi-grand" data-bp style="font-size:26px"></div><div class="fi-petit" data-sim style="margin-top:8px"></div>');
    var gam = curseur(c, 'Strength of heteroskedasticity', 0, 1, 0.8, 0.05), nouveau = bouton(c, 'New sample →'), simul = bouton(c, 'Compare over 500 samples →');
    function tirage(R2, gm) {
      var X = [], Y = [], w = [];
      for (var j = 0; j < n; j++) { var x = 1 + 9 * R2.u(), s = 1.2 * (1 + gm * 1.5 * (x - 1)); X.push(x); Y.push(2 + 2.5 * x + s * R2.normal()); w.push(1 / (s * s)); }
      return { X: X, Y: Y, w: w };
    }
    function pondere(X, Y, w) {
      var sw = 0, sx = 0, sy = 0; X.forEach(function (x, j) { sw += w[j]; sx += w[j] * x; sy += w[j] * Y[j]; });
      var mx = sx / sw, my = sy / sw, sxy = 0, sxx = 0;
      X.forEach(function (x, j) { sxy += w[j] * (x - mx) * (Y[j] - my); sxx += w[j] * (x - mx) * (x - mx); });
      var b = sxy / sxx; return { a: my - b * mx, b: b };
    }
    function trace(l, d) { l.setAttribute('x1', R.X(0)); l.setAttribute('x2', R.X(11)); l.setAttribute('y1', R.Y(d.a)); l.setAttribute('y2', R.Y(d.a + 11 * d.b)); }
    function update() {
      var gm = gam.v(), t = tirage(S.rng(seed), gm), wmax = Math.max.apply(null, t.w);
      t.X.forEach(function (x, j) { pts[j].setAttribute('cx', R.X(x)); pts[j].setAttribute('cy', R.Y(t.Y[j])); pts[j].setAttribute('r', 1.5 + 4.5 * Math.sqrt(t.w[j] / wmax)); });
      var o = droiteMCO(t.X, t.Y), p = pondere(t.X, t.Y, t.w);
      trace(lv, { a: 2, b: 2.5 }); trace(lo, o); trace(lp, p);
      c.querySelector('[data-bo]').textContent = fr(o.b, 3); c.querySelector('[data-bp]').textContent = fr(p.b, 3);
      c.querySelector('[data-sim]').textContent = '';
      gam.aff(fr(gm, 2));
    }
    simul.addEventListener('click', function () {
      var gm = gam.v(), R2 = S.rng(graine()), bo = [], bp = [];
      for (var s = 0; s < 500; s++) { var t = tirage(R2, gm); bo.push(droiteMCO(t.X, t.Y).b); bp.push(pondere(t.X, t.Y, t.w).b); }
      c.querySelector('[data-sim]').textContent = 'Standard deviation of the slope over 500 samples: ' + fr(Math.sqrt(varEmp(bo)), 3) + ' (OLS) versus ' + fr(Math.sqrt(varEmp(bp)), 3) + ' (weighted).';
    });
    lien([gam.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'The standard deviation of the disturbances increases with X. Weighted least squares give each observation a weight inversely proportional to the variance of its disturbance (size of the points): noisy observations count for less. Both estimators are unbiased (the true line is dashed), but the second is more precise, as the comparison over 500 samples shows.');
  };

  /* ---- Autocorrélation : nuage (u(t-1), u(t)) et corrélogramme ---- */
  F['autocorrelation'] = function (fig) {
    var n = 200, seed = 9, L = 10;
    var gr = grille(fig);
    var A = repere(gr, { w: 300, h: 300, x: [-5, 5], y: [-5, 5], xt: [-4, -2, 0, 2, 4], yt: [-4, -2, 0, 2, 4], xl: 'u(t − 1)', yl: 'u(t)', label: 'Scatter plot of successive disturbances' });
    var B = repere(gr, { w: 300, h: 300, x: [0.3, L + 0.7], y: [-1, 1], xt: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], yt: [-1, -0.5, 0, 0.5, 1], xl: 'lag ℓ', label: 'Correlogram' });
    [A.svg, B.svg].forEach(function (v) { v.style.flex = '1 1 220px'; v.style.maxWidth = '320px'; });
    var nuage = []; for (var i = 1; i < n; i++) nuage.push(el('circle', { r: 2.2, fill: BLEU, 'fill-opacity': 0.45 }, A.g));
    var barres = []; for (i = 1; i <= L; i++) barres.push(el('rect', { width: 14, fill: BLEU }, B.g));
    var bh = el('rect', { fill: 'rgba(36,72,199,.08)' }, B.g);
    el('line', { x1: B.X(0.3), x2: B.X(L + 0.7), y1: B.Y(0), y2: B.Y(0), stroke: '#c9ccd4' }, B.g);
    var c = cotes(gr, '<div class="fi-petit">Empirical first-order autocorrelation</div><div class="fi-grand" data-r style="font-size:26px"></div><div class="fi-petit">Durbin-Watson statistic: <strong data-dw></strong></div>');
    c.classList.add('fi-deux');
    var rho = curseur(c, 'Coefficient ρ of the AR(1) process', -0.9, 0.9, 0.7, 0.05), nouveau = bouton(c, 'New series →');
    function update() {
      var R2 = S.rng(seed), r = rho.v(), u = [], prev = 0, t;
      for (t = 0; t < n + 50; t++) { prev = r * prev + R2.normal(); if (t >= 50) u.push(prev); }
      var m = moyenne(u), v0 = u.reduce(function (s, x) { return s + (x - m) * (x - m); }, 0);
      for (t = 1; t < n; t++) { nuage[t - 1].setAttribute('cx', A.X(Math.max(-5, Math.min(5, u[t - 1])))); nuage[t - 1].setAttribute('cy', A.Y(Math.max(-5, Math.min(5, u[t])))); }
      var acf = [];
      for (var l = 1; l <= L; l++) { var s2 = 0; for (t = l; t < n; t++) s2 += (u[t] - m) * (u[t - l] - m); acf.push(s2 / v0); }
      acf.forEach(function (a, j) { var y0 = B.Y(Math.max(0, a)), y1 = B.Y(Math.min(0, a)); barres[j].setAttribute('x', B.X(j + 1) - 7); barres[j].setAttribute('y', y0); barres[j].setAttribute('height', Math.max(1, y1 - y0)); barres[j].setAttribute('fill', Math.abs(a) > 1.96 / Math.sqrt(n) ? BLEU : '#a9b6e6'); });
      var lim = 1.96 / Math.sqrt(n); bh.setAttribute('x', B.X(0.3)); bh.setAttribute('width', B.X(L + 0.7) - B.X(0.3)); bh.setAttribute('y', B.Y(lim)); bh.setAttribute('height', B.Y(-lim) - B.Y(lim));
      var num = 0; for (t = 1; t < n; t++) num += (u[t] - u[t - 1]) * (u[t] - u[t - 1]);
      c.querySelector('[data-r]').textContent = fr(acf[0], 2); c.querySelector('[data-dw]').textContent = fr(num / u.reduce(function (s, x) { return s + x * x; }, 0), 2);
      rho.aff(fr(r, 2));
    }
    lien([rho.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'On the left, each point has the disturbance at one date as its abscissa and the disturbance at the next date as its ordinate: a cloud stretched upwards reflects positive autocorrelation, downwards negative autocorrelation. On the right, the correlogram gives the empirical autocorrelation at each lag; the shaded band corresponds to ±1.96/√n, the approximate threshold beyond which an autocorrelation is significant at the 5% level. For an AR(1), the autocorrelations decay like ρ, ρ², ρ³…');
  };

  /* ---- Zones de décision du test de Durbin-Watson ---- */
  var DWT = {"1":[[15.0,0.811,1.069,0.7,1.252,0.591,1.465,0.487,1.705,0.39,1.967],[16.0,0.844,1.087,0.738,1.253,0.633,1.447,0.532,1.664,0.437,1.901],[17.0,0.873,1.102,0.773,1.255,0.672,1.432,0.574,1.631,0.481,1.847],[18.0,0.902,1.118,0.805,1.259,0.708,1.422,0.614,1.604,0.522,1.803],[19.0,0.928,1.133,0.835,1.264,0.742,1.416,0.65,1.583,0.561,1.767],[20.0,0.952,1.147,0.862,1.27,0.774,1.41,0.684,1.567,0.598,1.736],[21.0,0.975,1.161,0.889,1.276,0.803,1.408,0.718,1.554,0.634,1.712],[22.0,0.997,1.174,0.915,1.284,0.832,1.407,0.748,1.543,0.666,1.691],[23.0,1.017,1.186,0.938,1.29,0.858,1.407,0.777,1.535,0.699,1.674],[24.0,1.037,1.199,0.959,1.298,0.881,1.407,0.805,1.527,0.728,1.659],[25.0,1.055,1.21,0.981,1.305,0.906,1.408,0.832,1.521,0.756,1.645],[26.0,1.072,1.222,1.0,1.311,0.928,1.41,0.855,1.517,0.782,1.635],[27.0,1.088,1.232,1.019,1.318,0.948,1.413,0.878,1.514,0.808,1.625],[28.0,1.104,1.244,1.036,1.325,0.969,1.414,0.901,1.512,0.832,1.618],[29.0,1.119,1.254,1.053,1.332,0.988,1.418,0.921,1.511,0.855,1.611],[30.0,1.134,1.264,1.07,1.339,1.006,1.421,0.941,1.51,0.877,1.606],[31.0,1.147,1.274,1.085,1.345,1.022,1.425,0.96,1.509,0.897,1.601],[32.0,1.16,1.283,1.1,1.351,1.039,1.428,0.978,1.509,0.917,1.597],[33.0,1.171,1.291,1.114,1.358,1.055,1.432,0.995,1.51,0.935,1.594],[34.0,1.184,1.298,1.128,1.364,1.07,1.436,1.012,1.511,0.954,1.591],[35.0,1.195,1.307,1.141,1.37,1.085,1.439,1.028,1.512,0.971,1.589],[36.0,1.205,1.315,1.153,1.376,1.098,1.442,1.043,1.513,0.987,1.587],[37.0,1.217,1.322,1.164,1.383,1.112,1.446,1.058,1.514,1.004,1.585],[38.0,1.227,1.33,1.176,1.388,1.124,1.449,1.072,1.515,1.019,1.584],[39.0,1.237,1.337,1.187,1.392,1.137,1.452,1.085,1.517,1.033,1.583],[40.0,1.246,1.344,1.197,1.398,1.149,1.456,1.098,1.518,1.047,1.583],[45.0,1.288,1.376,1.245,1.424,1.201,1.474,1.156,1.528,1.111,1.583],[50.0,1.324,1.403,1.285,1.445,1.245,1.491,1.206,1.537,1.164,1.587],[55.0,1.356,1.428,1.32,1.466,1.284,1.505,1.246,1.548,1.209,1.592],[60.0,1.382,1.449,1.351,1.484,1.317,1.52,1.283,1.559,1.248,1.598],[70.0,1.429,1.485,1.4,1.514,1.372,1.546,1.343,1.577,1.313,1.611],[80.0,1.465,1.514,1.44,1.541,1.416,1.568,1.39,1.595,1.364,1.624],[90.0,1.496,1.541,1.474,1.563,1.452,1.587,1.429,1.611,1.406,1.636],[100.0,1.522,1.562,1.502,1.582,1.482,1.604,1.461,1.625,1.441,1.647]],"5":[[15.0,1.077,1.361,0.945,1.543,0.814,1.75,0.685,1.977,0.562,2.22],[16.0,1.106,1.371,0.982,1.539,0.857,1.728,0.734,1.935,0.615,2.157],[17.0,1.133,1.381,1.015,1.536,0.897,1.71,0.779,1.9,0.664,2.104],[18.0,1.158,1.392,1.046,1.535,0.933,1.696,0.82,1.872,0.71,2.06],[19.0,1.18,1.401,1.075,1.535,0.967,1.685,0.859,1.848,0.752,2.022],[20.0,1.201,1.411,1.1,1.537,0.998,1.676,0.894,1.828,0.792,1.991],[21.0,1.221,1.42,1.125,1.538,1.026,1.669,0.927,1.812,0.828,1.964],[22.0,1.24,1.429,1.147,1.541,1.053,1.664,0.958,1.797,0.863,1.94],[23.0,1.257,1.437,1.168,1.543,1.078,1.66,0.986,1.786,0.895,1.919],[24.0,1.273,1.446,1.188,1.546,1.101,1.657,1.013,1.775,0.925,1.902],[25.0,1.288,1.454,1.206,1.55,1.123,1.654,1.038,1.767,0.953,1.886],[26.0,1.302,1.461,1.224,1.553,1.143,1.652,1.062,1.759,0.979,1.873],[27.0,1.316,1.468,1.24,1.556,1.162,1.651,1.083,1.753,1.004,1.861],[28.0,1.328,1.476,1.255,1.56,1.181,1.65,1.104,1.747,1.028,1.85],[29.0,1.341,1.483,1.27,1.563,1.198,1.65,1.124,1.743,1.05,1.841],[30.0,1.352,1.489,1.284,1.567,1.214,1.65,1.143,1.739,1.07,1.833],[31.0,1.363,1.496,1.297,1.57,1.229,1.65,1.16,1.735,1.09,1.825],[32.0,1.373,1.502,1.309,1.573,1.244,1.65,1.177,1.732,1.109,1.819],[33.0,1.383,1.508,1.321,1.577,1.258,1.651,1.193,1.73,1.127,1.813],[34.0,1.393,1.514,1.332,1.58,1.271,1.652,1.208,1.728,1.144,1.807],[35.0,1.402,1.519,1.343,1.584,1.283,1.653,1.222,1.726,1.16,1.803],[36.0,1.411,1.524,1.354,1.587,1.295,1.654,1.236,1.725,1.175,1.799],[37.0,1.419,1.53,1.364,1.59,1.307,1.655,1.249,1.723,1.19,1.795],[38.0,1.427,1.535,1.373,1.594,1.317,1.656,1.261,1.723,1.204,1.792],[39.0,1.435,1.54,1.382,1.597,1.328,1.658,1.273,1.722,1.218,1.789],[40.0,1.442,1.544,1.391,1.6,1.338,1.659,1.285,1.721,1.231,1.786],[45.0,1.475,1.566,1.43,1.615,1.383,1.666,1.336,1.72,1.287,1.776],[50.0,1.503,1.585,1.462,1.628,1.421,1.674,1.378,1.721,1.334,1.771],[55.0,1.527,1.601,1.49,1.64,1.452,1.681,1.414,1.724,1.374,1.768],[60.0,1.549,1.616,1.514,1.652,1.48,1.689,1.444,1.727,1.408,1.767],[70.0,1.583,1.641,1.554,1.671,1.524,1.703,1.494,1.735,1.464,1.768],[80.0,1.611,1.662,1.586,1.688,1.56,1.715,1.534,1.743,1.507,1.772],[90.0,1.635,1.679,1.612,1.703,1.589,1.726,1.566,1.751,1.542,1.776],[100.0,1.654,1.694,1.634,1.715,1.613,1.736,1.592,1.758,1.571,1.78]],"10":[[15.0,1.234,1.528,1.092,1.71,0.949,1.913,0.807,2.132,0.669,2.364],[16.0,1.26,1.534,1.127,1.702,0.992,1.887,0.857,2.089,0.725,2.301],[17.0,1.284,1.541,1.159,1.696,1.031,1.867,0.903,2.052,0.776,2.248],[18.0,1.306,1.547,1.188,1.691,1.066,1.85,0.944,2.022,0.824,2.203],[19.0,1.326,1.554,1.214,1.688,1.099,1.836,0.983,1.996,0.867,2.165],[20.0,1.345,1.56,1.238,1.686,1.129,1.825,1.018,1.974,0.907,2.132],[21.0,1.362,1.566,1.26,1.685,1.156,1.815,1.05,1.955,0.944,2.103],[22.0,1.378,1.572,1.281,1.685,1.181,1.807,1.08,1.939,0.978,2.078],[23.0,1.393,1.578,1.3,1.685,1.205,1.8,1.108,1.924,1.01,2.056],[24.0,1.407,1.584,1.318,1.685,1.227,1.795,1.134,1.912,1.04,2.036],[25.0,1.42,1.59,1.335,1.686,1.247,1.79,1.158,1.901,1.067,2.019],[26.0,1.432,1.595,1.35,1.687,1.266,1.786,1.18,1.892,1.093,2.004],[27.0,1.444,1.6,1.365,1.688,1.284,1.783,1.201,1.883,1.117,1.99],[28.0,1.455,1.605,1.379,1.689,1.301,1.78,1.221,1.876,1.14,1.978],[29.0,1.465,1.61,1.392,1.691,1.316,1.778,1.239,1.87,1.161,1.967],[30.0,1.475,1.615,1.404,1.693,1.331,1.776,1.257,1.864,1.181,1.957],[31.0,1.484,1.619,1.416,1.694,1.345,1.774,1.273,1.859,1.2,1.948],[32.0,1.493,1.624,1.427,1.696,1.359,1.773,1.289,1.854,1.218,1.94],[33.0,1.501,1.628,1.437,1.698,1.371,1.772,1.304,1.85,1.235,1.932],[34.0,1.509,1.632,1.447,1.7,1.383,1.771,1.318,1.846,1.251,1.926],[35.0,1.517,1.636,1.457,1.701,1.395,1.77,1.331,1.843,1.266,1.92],[36.0,1.524,1.64,1.466,1.703,1.405,1.77,1.344,1.84,1.281,1.914],[37.0,1.531,1.644,1.474,1.705,1.416,1.77,1.356,1.838,1.295,1.909],[38.0,1.538,1.648,1.483,1.707,1.426,1.77,1.367,1.835,1.308,1.904],[39.0,1.544,1.651,1.49,1.709,1.435,1.769,1.378,1.833,1.321,1.9],[40.0,1.551,1.655,1.498,1.711,1.444,1.77,1.389,1.831,1.333,1.896],[45.0,1.578,1.67,1.532,1.719,1.484,1.771,1.435,1.825,1.386,1.881],[50.0,1.602,1.684,1.56,1.728,1.517,1.774,1.473,1.821,1.429,1.87],[55.0,1.622,1.696,1.584,1.736,1.545,1.777,1.505,1.819,1.465,1.863],[60.0,1.639,1.707,1.604,1.743,1.569,1.78,1.533,1.819,1.496,1.859],[70.0,1.668,1.726,1.638,1.756,1.608,1.788,1.577,1.82,1.546,1.853],[80.0,1.691,1.741,1.665,1.768,1.638,1.795,1.612,1.823,1.585,1.851],[90.0,1.709,1.755,1.686,1.778,1.663,1.802,1.64,1.826,1.616,1.851],[100.0,1.725,1.766,1.705,1.787,1.684,1.808,1.663,1.83,1.641,1.852]]};
  var DWN = [15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 45, 50, 55, 60, 70, 80, 90, 100];
  F['dw-zones'] = function (fig) {
    var gr = grille(fig);
    var svg = el('svg', { viewBox: '0 44 480 152', class: 'fi-graphe', role: 'img', 'aria-label': 'Decision regions of the Durbin-Watson test' }, gr);
    svg.style.flex = '1 1 100%'; svg.style.maxWidth = '100%';
    var X = function (d) { return 30 + d / 4 * 420; };
    var zones = [0, 1, 2, 3, 4].map(function () { return el('rect', { y: 70, height: 46 }, svg); });
    var noms = [0, 1, 2, 3, 4].map(function () { return txt(svg, 0, 62, '', 'middle', { 'font-size': 11 }); });
    [0, 1, 2, 3, 4].forEach(function (v) { txt(svg, X(v), 136, String(v)); el('line', { x1: X(v), x2: X(v), y1: 116, y2: 122, stroke: GRIS }, svg); });
    var bornes = [0, 1, 2, 3].map(function () { return txt(svg, 0, 154, '', 'middle', { 'font-size': 11, fill: NOIR }); });
    var curseurDW = el('line', { y1: 60, y2: 126, stroke: NOIR, 'stroke-width': 2.5 }, svg);
    var etiq = txt(svg, 0, 186, '', 'middle', { 'font-size': 13, fill: NOIR, 'font-weight': 600 });
    var c = cotes(gr, '<div class="fi-petit">Conclusion</div><div data-concl style="font-size:17px;font-weight:600;line-height:24px;margin-top:4px"></div>');
    c.classList.add('fi-deux');
    var nn = curseur(c, 'Number of observations n', 0, DWN.length - 1, 5, 1), kk = curseur(c, 'Number of explanatory variables k', 1, 5, 2, 1);
    var aa = curseur(c, 'Significance level α', 0, 2, 1, 1), dw = curseur(c, 'Observed DW statistic', 0, 4, 1.2, 0.01);
    var ALPHAS = ['1', '5', '10'];
    function update() {
      var n = DWN[nn.v()], k = kk.v(), a = ALPHAS[aa.v()], row = DWT[a][nn.v()], dl = row[2 * k - 1], du = row[2 * k], d = dw.v();
      var lim = [0, dl, du, 4 - du, 4 - dl, 4];
      var coul = ['rgba(179,38,30,.20)', 'rgba(138,143,155,.18)', 'rgba(31,122,77,.20)', 'rgba(138,143,155,.18)', 'rgba(179,38,30,.20)'];
      var lib = ['ρ > 0', '?', 'ρ = 0', '?', 'ρ < 0'];
      zones.forEach(function (z, j) { z.setAttribute('x', X(lim[j])); z.setAttribute('width', X(lim[j + 1]) - X(lim[j])); z.setAttribute('fill', coul[j]); noms[j].setAttribute('x', (X(lim[j]) + X(lim[j + 1])) / 2); noms[j].textContent = lib[j]; });
      [dl, du, 4 - du, 4 - dl].forEach(function (v, j) { bornes[j].setAttribute('x', X(v)); bornes[j].setAttribute('y', 154 + (j % 2) * 13); var t3 = v.toFixed(3); bornes[j].textContent = document.documentElement.lang === 'en' ? t3 : t3.replace('.', ','); });
      curseurDW.setAttribute('x1', X(d)); curseurDW.setAttribute('x2', X(d));
      etiq.setAttribute('x', X(d)); etiq.textContent = 'DW = ' + fr(d, 2);
      var concl, col;
      if (d < dl) { concl = 'Positive first-order autocorrelation: ρ = 0 is rejected.'; col = ROUGE; }
      else if (d <= du) { concl = 'Inconclusive region: the test does not allow a conclusion.'; col = GRIS; }
      else if (d < 4 - du) { concl = 'The absence of first-order autocorrelation is not rejected.'; col = VERT; }
      else if (d <= 4 - dl) { concl = 'Inconclusive region: the test does not allow a conclusion.'; col = GRIS; }
      else { concl = 'Negative first-order autocorrelation: ρ = 0 is rejected.'; col = ROUGE; }
      var cc = c.querySelector('[data-concl]'); cc.textContent = concl; cc.style.color = col;
      nn.aff(n); kk.aff(k); aa.aff(a + '%'); dw.aff(fr(d, 2));
    }
    lien([nn.inp, kk.inp, aa.inp, dw.inp], update); update();
    caption(fig, 'The bounds dL and dU are read from the Durbin-Watson tables, according to the number of observations n, the number of explanatory variables k (excluding the constant) and the significance level α. Vary the observed statistic to see which region it falls into; the larger n, the narrower the inconclusive regions.');
  };

  /* ---- Quasi-multicolinéarité : dispersion des estimateurs ---- */
  F['multicolinearite'] = function (fig) {
    var n = 50, S2 = 400, seed = 31;
    var gr = grille(fig);
    var R = repere(gr, { w: 340, h: 340, x: [-1, 5], y: [-1, 5], xt: [-1, 0, 1, 2, 3, 4, 5], yt: [-1, 0, 1, 2, 3, 4, 5], xl: 'b̂₁', yl: 'b̂₂', label: 'Estimates of (b₁, b₂) over repeated samples' });
    var nuage = []; for (var i = 0; i < S2; i++) nuage.push(el('circle', { r: 2, fill: BLEU, 'fill-opacity': 0.35 }, R.g));
    el('circle', { cx: R.X(2), cy: R.Y(2), r: 5, fill: '#fff', stroke: ROUGE, 'stroke-width': 2.5 }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Empirical standard deviation of b̂₁</div><div class="fi-grand" data-sd style="font-size:26px"></div><div class="fi-petit">Variance inflation factor 1/(1 − r²)</div><div class="fi-grand" data-vif style="font-size:26px"></div>');
    var rr = curseur(c, 'Correlation r between X₁ and X₂', 0, 0.99, 0.5, 0.01), nouveau = bouton(c, 'New samples →');
    function update() {
      var r = rr.v(), R2 = S.rng(seed), b1 = [];
      for (var s = 0; s < S2; s++) {
        var Xr = [], Y = [];
        for (var j = 0; j < n; j++) { var z1 = R2.normal(), z2 = r * z1 + Math.sqrt(1 - r * r) * R2.normal(); Xr.push([1, z1, z2]); Y.push(1 + 2 * z1 + 2 * z2 + 2 * R2.normal()); }
        var est = mco(Xr, Y).b; b1.push(est[1]);
        nuage[s].setAttribute('cx', R.X(Math.max(-1, Math.min(5, est[1])))); nuage[s].setAttribute('cy', R.Y(Math.max(-1, Math.min(5, est[2]))));
      }
      c.querySelector('[data-sd]').textContent = fr(Math.sqrt(varEmp(b1)), 2);
      c.querySelector('[data-vif]').textContent = fr(1 / (1 - r * r), 1);
      rr.aff(fr(r, 2));
    }
    lien([rr.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Each point is the estimate (b̂₁, b̂₂) obtained on a sample of 50 observations; the red circle marks the true values (2, 2). As the correlation between the regressors increases, the estimates remain centred on the true values but spread out along a line of slope −1: b₁ + b₂ is well estimated, each of the two poorly. The variance of b̂₁ is multiplied by 1/(1 − r²).');
  };

  /* ---- Géométrie des moindres carrés : projection de Y sur le plan engendré par 1 et X ---- */
  F['projection'] = function (fig) {
    var gr = grille(fig);
    var svg = el('svg', { viewBox: '0 0 480 340', class: 'fi-graphe', role: 'img', 'aria-label': 'Orthogonal projection of Y onto the plane spanned by 1 and X' }, gr);
    var c = cotes(gr, '<div class="fi-petit">Inner products of the residual vector</div><div style="font-size:16px;margin-top:4px">⟨û, 1⟩ = <strong data-p1></strong></div><div style="font-size:16px">⟨û, X⟩ = <strong data-p2></strong></div><div class="fi-petit" style="margin-top:10px">Estimated coefficients</div><div style="font-size:16px">â = <strong data-a></strong>, b̂ = <strong data-b></strong></div><div class="fi-petit" style="margin-top:10px">R² = ‖Ŷ − Ȳ1‖² / ‖Y − Ȳ1‖²</div><div style="font-size:16px"><strong data-r2></strong></div>');
    var y2 = curseur(c, 'Second observation Y₂', -3, 6, 0, 0.1);
    var etat = { theta: -0.3, phi: 0.85 };
    var X = [1, 2, 3], g = el('g', {}, svg);
    var r3 = Math.sqrt(3), r2 = Math.sqrt(2), r6 = Math.sqrt(6);
    /* base orthonormée : e1 = 1/√3, e2 = (X − 2·1)/√2 (dans le plan), e3 = normale au plan */
    function coords(v) { return [(v[0] + v[1] + v[2]) / r3, (v[2] - v[0]) / r2, (v[0] - 2 * v[1] + v[2]) / r6]; }
    function sc(v, s) { return v.map(function (x) { return x * s; }); }
    function add(u, v) { return u.map(function (x, i) { return x + v[i]; }); }
    function dot(u, v) { return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]; }
    function dessine() {
      while (g.firstChild) g.removeChild(g.firstChild);
      var Y = [1, y2.v(), 4], un = [1, 1, 1];
      var r = mco([[1, X[0]], [1, X[1]], [1, X[2]]], Y), a = r.b[0], b = r.b[1];
      var Yh = add(sc(un, a), sc(X, b)), u = Y.map(function (v, i) { return v - Yh[i]; });
      var P0 = projection3d(etat.theta, etat.phi, 40, 236, 186);
      var P = function (v) { var q = coords(v); return P0([q[0] - 3.2, q[2], -(q[1] - 1.2)]); };
      var Pc = function (q) { return P0([q[0] - 3.2, q[2], -(q[1] - 1.2)]); };
      function fleche(a0, b0, col, larg, tir) {
        var p = P(a0), q = P(b0);
        el('line', { x1: p[0], y1: p[1], x2: q[0], y2: q[1], stroke: col, 'stroke-width': larg || 2.2, 'stroke-dasharray': tir || '' }, g);
        var ang = Math.atan2(q[1] - p[1], q[0] - p[0]), l = 9;
        if (Math.hypot(q[0] - p[0], q[1] - p[1]) > 12) el('path', { d: 'M' + q[0] + ' ' + q[1] + 'L' + (q[0] - l * Math.cos(ang - 0.4)) + ' ' + (q[1] - l * Math.sin(ang - 0.4)) + 'L' + (q[0] - l * Math.cos(ang + 0.4)) + ' ' + (q[1] - l * Math.sin(ang + 0.4)) + 'Z', fill: col }, g);
        return q;
      }
      /* plan engendré par 1 et X */
      var co = [[-0.6, -1.4], [7.4, -1.4], [7.4, 3.6], [-0.6, 3.6]].map(function (q) { return Pc([q[0], q[1], 0]); });
      el('path', { d: pts2d(co) + 'Z', fill: 'rgba(36,72,199,.07)', stroke: 'rgba(36,72,199,.3)' }, g);
      var lp = Pc([7.2, 3.4, 0]); txt(g, lp[0], lp[1], 'Span(1, X)', 'end', { fill: BLEU });
      var O = [0, 0, 0];
      var t1 = fleche(O, un, GRIS, 1.8); txt(g, t1[0] + 4, t1[1] + 16, '1', 'start', { fill: NOIR, 'font-size': 14 });
      var t2 = fleche(O, X, GRIS, 1.8); txt(g, t2[0] + 8, t2[1] + 4, 'X', 'start', { fill: NOIR, 'font-size': 14 });
      /* ombre de Y : de Y à Ŷ, perpendiculaire au plan */
      var t3 = fleche(O, Yh, BLEU, 2.6); txt(g, t3[0] - 4, t3[1] + 20, 'Ŷ', 'end', { fill: BLEU, 'font-size': 15 });
      fleche(Yh, Y, ROUGE, 2, '5 4');
      var t4 = fleche(O, Y, NOIR, 2.6); txt(g, t4[0] + 8, t4[1] - 6, 'Y', 'start', { fill: NOIR, 'font-size': 15 });
      var mi = P(add(Yh, sc(u, 0.5))); txt(g, mi[0] + 8, mi[1], 'û', 'start', { fill: ROUGE, 'font-size': 15 });
      /* angle droit entre û et le plan */
      var nu = Math.sqrt(dot(u, u)), nh = Math.sqrt(dot(Yh, Yh));
      if (nu > 0.15 && nh > 0.3) {
        var e1 = sc(u, 0.35 / nu), e2 = sc(Yh, -0.35 / nh);
        var q1 = P(add(Yh, e1)), q2 = P(add(add(Yh, e1), e2)), q3 = P(add(Yh, e2));
        el('path', { d: 'M' + q1[0] + ' ' + q1[1] + 'L' + q2[0] + ' ' + q2[1] + 'L' + q3[0] + ' ' + q3[1], fill: 'none', stroke: ROUGE, 'stroke-width': 1.2 }, g);
      }
      var my = (Y[0] + Y[1] + Y[2]) / 3, sct = 0, sce = 0;
      Y.forEach(function (v, i) { sct += (v - my) * (v - my); sce += (Yh[i] - my) * (Yh[i] - my); });
      var p1 = dot(u, un), p2 = dot(u, X);
      c.querySelector('[data-p1]').textContent = fr(Math.abs(p1) < 1e-9 ? 0 : p1, 3);
      c.querySelector('[data-p2]').textContent = fr(Math.abs(p2) < 1e-9 ? 0 : p2, 3);
      c.querySelector('[data-a]').textContent = fr(a, 2); c.querySelector('[data-b]').textContent = fr(b, 2);
      c.querySelector('[data-r2]').textContent = fr(sct ? sce / sct : 1, 3);
      y2.aff(fr(y2.v(), 1));
    }
    glisser(svg, etat, dessine);
    lien([y2.inp], dessine); dessine();
    caption(fig, 'With three observations, the vectors 1 = (1, 1, 1), X = (1, 2, 3) and Y = (1, Y₂, 4) live in a three-dimensional space. OLS projects Y orthogonally onto the plane spanned by 1 and X: the projection is Ŷ = â1 + b̂X, and the residual vector û = Y − Ŷ is orthogonal to the plane, hence to 1 and to X (its inner products with them are zero). Change Y₂ and rotate the figure.');
  };

  /* =====================================================================
     Chapitre 6 : séries temporelles
     ===================================================================== */
  function graduations(lo, hi, n) {
    var pas = (hi - lo) / (n || 4), p10 = Math.pow(10, Math.floor(Math.log(pas) / Math.LN10)), r = pas / p10;
    pas = (r < 1.5 ? 1 : r < 3 ? 2 : r < 7 ? 5 : 10) * p10;
    var out = [];
    for (var v = Math.ceil(lo / pas) * pas; v <= hi + 1e-9; v += pas) out.push(Math.abs(v) < 1e-9 ? 0 : v);
    return out;
  }
  function bornes(vals, marge) {
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals), d = (hi - lo) || 1;
    return [lo - d * (marge || 0.08), hi + d * (marge || 0.08)];
  }
  function normales(seed, m) { var R = S.rng(seed), a = new Float64Array(m); for (var i = 0; i < m; i++) a[i] = R.normal(); return a; }
  /* autocorrélations théoriques d'un ARMA(2,1) par la représentation MA(∞), puis partielles (Durbin-Levinson) */
  function acfArma(f1, f2, th, H) {
    var J = 600, psi = [1, f1 + th];
    for (var j = 2; j < J; j++) psi.push(f1 * psi[j - 1] + f2 * psi[j - 2]);
    var g = [];
    for (var h = 0; h <= H; h++) { var s = 0; for (j = 0; j + h < J; j++) s += psi[j] * psi[j + h]; g.push(s); }
    return g.map(function (v) { return v / g[0]; });
  }
  function pacf(r, H) {
    var out = [], phi = [];
    for (var k = 1; k <= H; k++) {
      var num = r[k], den = 1;
      for (var j = 1; j < k; j++) { num -= phi[j - 1] * r[k - j]; den -= phi[j - 1] * r[j]; }
      var a = Math.abs(den) < 1e-12 ? 0 : num / den, nv = [];
      for (j = 1; j < k; j++) nv.push(phi[j - 1] - a * phi[k - j - 1]);
      nv.push(a); phi = nv; out.push(a);
    }
    return out;
  }
  function acfEmp(x, H) {
    var m = moyenne(x), g0 = 0, out = [1];
    x.forEach(function (v) { g0 += (v - m) * (v - m); });
    for (var h = 1; h <= H; h++) { var s = 0; for (var t = h; t < x.length; t++) s += (x[t] - m) * (x[t - h] - m); out.push(g0 > 0 ? s / g0 : 1); }
    return out;
  }
  function choixListe(c, label, options) {
    var l = document.createElement('label');
    l.innerHTML = label + (document.documentElement.lang === 'en' ? ' ' : ' ') + '<select>' + options.map(function (o, i) { return '<option value="' + i + '">' + o + '</option>'; }).join('') + '</select>';
    c.appendChild(l);
    return l.querySelector('select');
  }
  function histogramme(svg, X, Y, vals, a, b, larg, couleur) {
    var nb = Math.round((b - a) / larg), cpt = new Array(nb).fill(0);
    vals.forEach(function (v) { var k = Math.floor((Math.min(Math.max(v, a), b - 1e-9) - a) / larg); cpt[k]++; });
    var g = el('g', {}, svg);
    cpt.forEach(function (n, k) {
      var dens = n / vals.length / larg;
      el('rect', { x: X(a + k * larg) + 0.5, y: Y(dens), width: Math.max(0, X(a + (k + 1) * larg) - X(a + k * larg) - 1), height: Math.max(0, Y(0) - Y(dens)), fill: couleur, 'fill-opacity': 0.55 }, g);
    });
    return g;
  }
  function densiteNormale(X, Y, a, b) {
    var pts = [];
    for (var v = a; v <= b + 1e-9; v += (b - a) / 200) pts.push([v, Math.exp(-v * v / 2) / Math.sqrt(2 * Math.PI)]);
    return chemin(pts, X, Y);
  }

  /* ---- Autocorrélogrammes simple et partiel d'un ARMA ---- */
  F['acf-pacf'] = function (fig) {
    var seed = 4, n = 200, H = 12;
    var gr = grille(fig);
    var svg = el('svg', { viewBox: '0 0 480 430', class: 'fi-graphe', role: 'img', 'aria-label': 'Simulated path and autocorrelation and partial autocorrelation functions' }, gr);
    var c = cotes(gr, '<div class="fi-petit">Process</div><div class="fi-grand" data-type style="font-size:26px"></div><div class="fi-petit" data-stat style="margin-top:6px"></div>');
    var f1 = curseur(c, 'Coefficient φ₁', -1.5, 1.5, 0.7, 0.05), f2 = curseur(c, 'Coefficient φ₂', -0.9, 0.9, 0, 0.05), th = curseur(c, 'Coefficient θ', -0.9, 0.9, 0, 0.05);
    var nouveau = bouton(c, 'New path →');
    var g = el('g', {}, svg);
    function panneau(x0, x1, y0, y1, titre) {
      var X = function (h) { return x0 + (h - 0.5) / H * (x1 - x0); }, Y = function (v) { return (y0 + y1) / 2 - v * (y1 - y0) / 2; };
      return { X: X, Y: Y, x0: x0, x1: x1, y0: y0, y1: y1, titre: titre };
    }
    var PA = panneau(44, 250, 200, 400, 'autocorrelation ρ(h)'), PP = panneau(274, 470, 200, 400, 'partial autocorrelation r(h)');
    function update() {
      vider(g);
      var a = f1.v(), b = f2.v(), t = th.v();
      var stat = a + b < 1 && b - a < 1 && Math.abs(b) < 1, inv = Math.abs(t) < 1;
      var type = (b !== 0 ? 'AR(2)' : (a !== 0 ? 'AR(1)' : '')) ;
      if (t !== 0) type = b !== 0 ? 'ARMA(2,1)' : (a !== 0 ? 'ARMA(1,1)' : 'MA(1)');
      if (!type) type = 'white noise';
      c.querySelector('[data-type]').textContent = type;
      c.querySelector('[data-stat]').textContent = stat ? (b !== 0 && a * a + 4 * b < 0 ? 'Stationary, complex roots: damped cycles' : 'Stationary') : 'Not stationary: outside the triangle φ₁ + φ₂ < 1, φ₂ − φ₁ < 1, |φ₂| < 1';
      f1.aff(fr(a, 2)); f2.aff(fr(b, 2)); th.aff(fr(t, 2));
      /* trajectoire */
      var e = normales(seed, n + 100), x = [], x1 = 0, x2 = 0;
      for (var k = 0; k < n + 100; k++) {
        var v = a * x1 + b * x2 + e[k] + t * (k ? e[k - 1] : 0);
        if (!isFinite(v) || Math.abs(v) > 1e6) v = Math.sign(v || 1) * 1e6;
        x2 = x1; x1 = v; if (k >= 100) x.push(v);
      }
      var bo = bornes(x), Xs = function (k) { return 44 + k / (n - 1) * 426; }, Ys = function (v) { return 150 - (v - bo[0]) / (bo[1] - bo[0]) * 136; };
      el('line', { x1: 44, x2: 470, y1: 150, y2: 150, stroke: '#c9ccd4' }, g);
      txt(g, 44, 10, 'Simulated path (' + n + ' dates)', 'start');
      el('path', { d: chemin(x.map(function (v, k) { return [k, v]; }), Xs, Ys), fill: 'none', stroke: BLEU, 'stroke-width': 1.3 }, g);
      /* corrélogrammes */
      var rt = stat ? acfArma(a, b, t, H) : null, pt = rt ? pacf(rt, H) : null, re = acfEmp(x, H), pe = pacf(re, H), bande = 1.96 / Math.sqrt(n);
      [[PA, rt ? rt.slice(1) : null, re.slice(1)], [PP, pt, pe]].forEach(function (q) {
        var P = q[0];
        el('line', { x1: P.x0, x2: P.x1, y1: P.Y(0), y2: P.Y(0), stroke: '#c9ccd4' }, g);
        [-1, -0.5, 0.5, 1].forEach(function (v) { el('line', { x1: P.x0, x2: P.x1, y1: P.Y(v), y2: P.Y(v), stroke: '#f0f1f4' }, g); });
        if (P === PA) [-1, 0, 1].forEach(function (v) { txt(g, P.x0 - 6, P.Y(v) + 4, fr(v, 1), 'end'); });
        el('rect', { x: P.x0, y: P.Y(bande), width: P.x1 - P.x0, height: P.Y(-bande) - P.Y(bande), fill: 'rgba(36,72,199,.07)' }, g);
        txt(g, P.x0, P.y0 - 8, P.titre, 'start');
        for (var h = 1; h <= H; h++) {
          var w = (P.x1 - P.x0) / H;
          el('rect', { x: P.X(h) - w * 0.32, y: P.Y(Math.max(0, q[2][h - 1])), width: w * 0.28, height: Math.abs(P.Y(q[2][h - 1]) - P.Y(0)), fill: GRIS, 'fill-opacity': 0.55 }, g);
          if (q[1]) el('rect', { x: P.X(h) + w * 0.02, y: P.Y(Math.max(0, q[1][h - 1])), width: w * 0.3, height: Math.abs(P.Y(q[1][h - 1]) - P.Y(0)), fill: BLEU }, g);
          if (h % 3 === 0) txt(g, P.X(h), P.y1 + 16, h);
        }
      });
    }
    lien([f1.inp, f2.inp, th.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Process Xₜ = φ₁Xₜ₋₁ + φ₂Xₜ₋₂ + vₜ + θvₜ₋₁. In blue, the theoretical autocorrelations; in grey, those estimated on the simulated path; the band is ±1.96/√n. For an MA(1) (φ₁ = φ₂ = 0), the autocorrelation vanishes after one lag and the partial autocorrelation decays; for an AR(1) or an AR(2) (θ = 0), it is the other way round. The estimates deviate from the theoretical values from one path to another.');
  };

  /* ---- Prévision d'un AR(1) : retour à la moyenne ou marche aléatoire ---- */
  F['prevision-ar'] = function (fig) {
    var seed = 12, n = 80, Hm = 40;
    var gr = grille(fig), zone = document.createElement('div');
    zone.style.flex = '1 1 340px'; zone.style.maxWidth = '480px'; gr.appendChild(zone);
    var c = cotes(gr, '<div class="fi-petit">Half-width of the 95% interval at horizon 40</div><div class="fi-grand" data-l></div><div class="fi-petit">Horizon 1: <span data-l1></span></div><div class="fi-petit">Limit as h → ∞: <span data-linf></span></div>');
    var phi = curseur(c, 'Coefficient φ', 0, 1, 0.8, 0.05), nouveau = bouton(c, 'New path →');
    function update() {
      var p = phi.v(), e = normales(seed, n + 200), x = [], v = 0;
      for (var k = 0; k < n + 200; k++) { v = p * v + e[k]; if (k >= 200) x.push(v); }
      if (p === 1) { x = []; v = 0; for (k = 200; k < n + 200; k++) { v += e[k]; x.push(v); } }
      var xT = x[n - 1], fc = [], lar = [];
      for (var h = 0; h <= Hm; h++) {
        fc.push(Math.pow(p, h) * xT);
        lar.push(1.96 * Math.sqrt(p === 1 ? h : (1 - Math.pow(p, 2 * h)) / (1 - p * p)));
      }
      var bo = bornes(x.concat(fc.map(function (f, h) { return f + lar[h]; }), fc.map(function (f, h) { return f - lar[h]; })));
      vider(zone);
      var R = repere(zone, { x: [0, n + Hm], y: bo, xt: [0, 20, 40, 60, 80, 100, 120], yt: graduations(bo[0], bo[1]), xf: function (v) { return v; }, xl: 'date', label: 'Path, forecasts and 95% forecast interval' });
      R.svg.style.width = '100%';
      var haut = fc.map(function (f, h) { return [n - 1 + h, f + lar[h]]; }), bas = fc.map(function (f, h) { return [n - 1 + h, f - lar[h]]; }).reverse();
      el('path', { d: chemin(haut.concat(bas), R.X, R.Y) + 'Z', fill: 'rgba(217,142,4,.16)' }, R.g);
      el('line', { x1: R.X(0), x2: R.X(n + Hm), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4', 'stroke-dasharray': '4 4' }, R.g);
      el('path', { d: chemin(x.map(function (v, k) { return [k, v]; }), R.X, R.Y), fill: 'none', stroke: BLEU, 'stroke-width': 1.6 }, R.g);
      el('path', { d: chemin(fc.map(function (f, h) { return [n - 1 + h, f]; }), R.X, R.Y), fill: 'none', stroke: ORANGE, 'stroke-width': 2.2 }, R.g);
      c.querySelector('[data-l]').textContent = fr(lar[Hm], 2);
      c.querySelector('[data-l1]').textContent = fr(lar[1], 2);
      c.querySelector('[data-linf]').textContent = p === 1 ? 'none, the width grows like √h' : fr(1.96 / Math.sqrt(1 - p * p), 2);
      phi.aff(fr(p, 2));
    }
    lien([phi.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Process Xₜ = φXₜ₋₁ + vₜ with zero mean and σ = 1, observed up to date 80, then forecast over 40 periods. For φ < 1, the forecast reverts to the mean and the interval stabilises at ±1.96σ/√(1 − φ²). For φ = 1, a random walk, the forecast stays equal to the last observation and the interval widens without limit.');
  };

  /* ---- Régression fallacieuse entre marches aléatoires indépendantes ---- */
  F['regression-fallacieuse'] = function (fig) {
    var seed = 31, M = 400;
    var gr = grille(fig), zone = document.createElement('div');
    zone.style.flex = '1 1 340px'; zone.style.maxWidth = '480px'; gr.appendChild(zone);
    var c = cotes(gr, '<div class="fi-petit">Proportion of rejections of b = 0 at the 5% level</div><div class="fi-grand" data-rej></div><div class="fi-petit">Median R²: <span data-r2></span></div>');
    var nn = curseur(c, 'Number of observations n', 20, 400, 100, 10);
    var mode = choixListe(c, 'Variables', ['in levels (random walks)', 'in differences (white noises)']);
    var nouveau = bouton(c, 'New draws →');
    function update() {
      var n = nn.v(), diff = mode.value === '1', R = S.rng(seed), ts = [], r2 = [];
      for (var m = 0; m < M; m++) {
        var x = 0, y = 0, sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0;
        for (var t = 0; t < n; t++) {
          var ex = R.normal(), ey = R.normal();
          if (diff) { x = ex; y = ey; } else { x += ex; y += ey; }
          sx += x; sy += y; sxx += x * x; syy += y * y; sxy += x * y;
        }
        var cxx = sxx - sx * sx / n, cyy = syy - sy * sy / n, cxy = sxy - sx * sy / n, b = cxy / cxx;
        var s2 = Math.max(cyy - b * cxy, 1e-12) / (n - 2);
        ts.push(b / Math.sqrt(s2 / cxx)); r2.push(cxy * cxy / (cxx * cyy));
      }
      vider(zone);
      var R2 = repere(zone, { x: [-12, 12], y: [0, 0.45], xt: [-12, -8, -4, 0, 4, 8, 12], yt: [0, 0.1, 0.2, 0.3, 0.4], xf: function (v) { return fr(v, 0); }, xl: 't statistic of the slope', label: 'Distribution of the t statistic over 400 regressions' });
      R2.svg.style.width = '100%';
      histogramme(R2.g, R2.X, R2.Y, ts, -12, 12, 0.5, BLEU);
      el('path', { d: densiteNormale(R2.X, R2.Y, -12, 12), fill: 'none', stroke: ROUGE, 'stroke-width': 2 }, R2.g);
      [-1.96, 1.96].forEach(function (v) { el('line', { x1: R2.X(v), x2: R2.X(v), y1: R2.Y(0), y2: R2.Y(0.45), stroke: ROUGE, 'stroke-dasharray': '4 4' }, R2.g); });
      var rej = ts.filter(function (v) { return Math.abs(v) > 1.96; }).length / M;
      r2.sort(function (u, v) { return u - v; });
      c.querySelector('[data-rej]').textContent = fr(100 * rej, 0) + '%';
      c.querySelector('[data-rej]').style.color = rej > 0.1 ? ROUGE : VERT;
      c.querySelector('[data-r2]').textContent = fr(r2[M / 2], 3);
      nn.aff(n);
    }
    lien([nn.inp, mode], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Y is regressed 400 times on X, two independent simulated series, and the distribution of the t statistic of the slope is plotted, compared with the normal distribution (in red). In levels, both series are random walks: the statistic is widely dispersed, and b = 0 is wrongly rejected in most cases, all the more often as n is large. In differences, the series are white noises and the test recovers its 5% level.');
  };

  /* ---- Distribution de Dickey-Fuller ---- */
  F['dickey-fuller'] = function (fig) {
    var seed = 77, M = 1000, n = 100, E = normales(seed, M * n);
    var gr = grille(fig), zone = document.createElement('div');
    zone.style.flex = '1 1 340px'; zone.style.maxWidth = '480px'; gr.appendChild(zone);
    var c = cotes(gr, '<div class="fi-petit">Rejections with the Dickey-Fuller critical value</div><div class="fi-grand" data-df></div><div class="fi-petit">Rejections with the normal quantile (−1.645): <span data-n></span></div><div class="fi-petit">5% Dickey-Fuller critical value: <span data-cv></span></div>');
    var spec = choixListe(c, 'Regression', ['without constant', 'with constant', 'with constant and trend']);
    spec.value = '1';
    var rho = curseur(c, 'True value of ρ', 0.8, 1, 1, 0.01), nouveau = bouton(c, 'New draws →');
    var CV = [-1.94, -2.86, -3.41];
    function tstat(x, sp) {
      /* régression de ΔXₜ sur (1, t) éventuels et Xₜ₋₁ ; statistique t du coefficient de Xₜ₋₁ */
      var k = sp + 1, A = [], bvec = [], i, j, T = x.length - 1, rows = [];
      for (var t = 1; t <= T; t++) { var r = []; if (sp >= 1) r.push(1); if (sp === 2) r.push(t); r.push(x[t - 1]); rows.push([r, x[t] - x[t - 1]]); }
      for (i = 0; i < k; i++) { A.push(new Array(k).fill(0)); bvec.push(0); }
      rows.forEach(function (q) { for (i = 0; i < k; i++) { bvec[i] += q[0][i] * q[1]; for (j = 0; j < k; j++) A[i][j] += q[0][i] * q[0][j]; } });
      var inv = inverse(A), beta = inv.map(function (l) { return l.reduce(function (s, v, j) { return s + v * bvec[j]; }, 0); }), scr = 0;
      rows.forEach(function (q) { var f = 0; for (i = 0; i < k; i++) f += beta[i] * q[0][i]; scr += (q[1] - f) * (q[1] - f); });
      return beta[k - 1] / Math.sqrt(scr / (T - k) * inv[k - 1][k - 1]);
    }
    function inverse(A) {
      var k = A.length, M2 = A.map(function (l, i) { return l.concat(A.map(function (_, j) { return i === j ? 1 : 0; })); });
      for (var i = 0; i < k; i++) {
        var p = i; for (var r = i + 1; r < k; r++) if (Math.abs(M2[r][i]) > Math.abs(M2[p][i])) p = r;
        var tmp = M2[i]; M2[i] = M2[p]; M2[p] = tmp;
        var d = M2[i][i]; for (var j = 0; j < 2 * k; j++) M2[i][j] /= d;
        for (r = 0; r < k; r++) if (r !== i) { var f = M2[r][i]; for (j = 0; j < 2 * k; j++) M2[r][j] -= f * M2[i][j]; }
      }
      return M2.map(function (l) { return l.slice(k); });
    }
    function update() {
      var sp = Number(spec.value), r = rho.v(), ts = [];
      for (var m = 0; m < M; m++) {
        var x = [0];
        for (var t = 1; t < n; t++) x.push(r * x[t - 1] + E[m * n + t]);
        ts.push(tstat(x, sp));
      }
      vider(zone);
      var R = repere(zone, { x: [-6, 4], y: [0, 0.6], xt: [-6, -4, -2, 0, 2, 4], yt: [0, 0.2, 0.4, 0.6], xf: function (v) { return fr(v, 0); }, xl: 't statistic of the coefficient γ', label: 'Distribution of the Dickey-Fuller statistic' });
      R.svg.style.width = '100%';
      histogramme(R.g, R.X, R.Y, ts, -6, 4, 0.25, BLEU);
      el('path', { d: densiteNormale(R.X, R.Y, -6, 4), fill: 'none', stroke: ROUGE, 'stroke-width': 2 }, R.g);
      el('line', { x1: R.X(CV[sp]), x2: R.X(CV[sp]), y1: R.Y(0), y2: R.Y(0.6), stroke: BLEU, 'stroke-width': 2 }, R.g);
      el('line', { x1: R.X(-1.645), x2: R.X(-1.645), y1: R.Y(0), y2: R.Y(0.6), stroke: ROUGE, 'stroke-dasharray': '4 4' }, R.g);
      var a = ts.filter(function (v) { return v < CV[sp]; }).length / M, b = ts.filter(function (v) { return v < -1.645; }).length / M;
      c.querySelector('[data-df]').textContent = fr(100 * a, 1) + '%';
      c.querySelector('[data-n]').textContent = fr(100 * b, 1) + '%';
      c.querySelector('[data-cv]').textContent = fr(CV[sp], 2);
      rho.aff(fr(r, 2));
    }
    lien([rho.inp, spec], update); nouveau.addEventListener('click', function () { seed = graine(); E = normales(seed, M * n); update(); }); update();
    caption(fig, 'A thousand series of 100 observations are simulated from Xₜ = ρXₜ₋₁ + vₜ, and the Dickey-Fuller test statistic is computed for each. For ρ = 1, the null hypothesis, the distribution (in blue) is shifted to the left relative to the normal distribution (in red): the Dickey-Fuller critical value (blue line) rejects in 5% of cases, the normal quantile (red line) much more often. For ρ < 1, the proportion of rejections measures the power of the test, which is low as long as ρ stays close to 1.');
  };

  /* ---- Volatilité d'un GARCH(1,1) ---- */
  F['garch'] = function (fig) {
    var seed = 21, n = 750;
    var gr = grille(fig), zone = document.createElement('div');
    zone.style.flex = '1 1 340px'; zone.style.maxWidth = '480px'; gr.appendChild(zone);
    var c = cotes(gr, '<div class="fi-petit">Persistence α + β</div><div class="fi-grand" data-p></div><div class="fi-petit">Half-life of a volatility shock: <span data-hl></span></div><div class="fi-petit">Kurtosis of returns: <span data-k></span></div><div class="fi-petit">First-order autocorrelation of returns: <span data-r1></span></div><div class="fi-petit">First-order autocorrelation of their squares: <span data-r2></span></div>');
    var al = curseur(c, 'Coefficient α', 0, 0.3, 0.08, 0.01), be = curseur(c, 'Coefficient β', 0, 0.97, 0.9, 0.01), nouveau = bouton(c, 'New path →');
    function update() {
      var a = al.v(), b = be.v();
      if (a + b > 0.995) { b = Math.floor((0.995 - a) * 100 + 1e-9) / 100; be.inp.value = b; }
      var w = 1 - a - b, eta = normales(seed, n + 200), eps = [], sig = [], s2 = 1, e = 0;
      for (var t = 0; t < n + 200; t++) {
        s2 = w + a * e * e + b * s2; e = Math.sqrt(s2) * eta[t];
        if (t >= 200) { eps.push(e); sig.push(Math.sqrt(s2)); }
      }
      var lim = Math.max(4, Math.min(12, Math.ceil(Math.max.apply(null, eps.map(Math.abs)))));
      vider(zone);
      var R = repere(zone, { x: [0, n], y: [-lim, lim], xt: [0, 250, 500, 750], yt: graduations(-lim, lim), xf: function (v) { return v; }, xl: 'day', label: 'Simulated returns and band of ±2 conditional standard deviations' });
      R.svg.style.width = '100%';
      var haut = sig.map(function (s, t) { return [t, 2 * s]; }), bas = sig.map(function (s, t) { return [t, -2 * s]; }).reverse();
      el('path', { d: chemin(haut.concat(bas), R.X, R.Y) + 'Z', fill: 'rgba(217,142,4,.18)' }, R.g);
      el('path', { d: chemin(eps.map(function (v, t) { return [t, v]; }), R.X, R.Y), fill: 'none', stroke: BLEU, 'stroke-width': 0.9 }, R.g);
      var m2 = moyenne(eps.map(function (v) { return v * v; })), m4 = moyenne(eps.map(function (v) { return v * v * v * v; }));
      var r1 = acfEmp(eps, 1)[1], r2 = acfEmp(eps.map(function (v) { return v * v; }), 1)[1];
      c.querySelector('[data-p]').textContent = fr(a + b, 2);
      c.querySelector('[data-hl]').textContent = a + b > 0 && a + b < 1 ? fr(Math.log(0.5) / Math.log(a + b), 1) + ' d' : '—';
      c.querySelector('[data-k]').textContent = fr(m4 / (m2 * m2), 2);
      c.querySelector('[data-r1]').textContent = fr(r1, 2);
      c.querySelector('[data-r2]').textContent = fr(r2, 2);
      al.aff(fr(a, 2)); be.aff(fr(b, 2));
    }
    lien([al.inp, be.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Returns vₜ = σₜηₜ with σₜ² = ω + αvₜ₋₁² + βσₜ₋₁², the constant ω = 1 − α − β setting the unconditional variance to 1. The orange band is ±2σₜ. With α = 0, volatility is constant and we recover a Gaussian white noise, with kurtosis close to 3. With α > 0, large moves cluster, the squares of the returns become autocorrelated while the returns are not, and the kurtosis exceeds 3. The closer α + β is to 1, the longer turbulent episodes last.');
  };

  /* ---- Chapitre 6 : figures complémentaires ---- */
  function phiN(x) { var t = 1 / (1 + 0.2316419 * Math.abs(x)), d = 0.3989422804014327 * Math.exp(-x * x / 2);
    var q = d * t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429)))); return x >= 0 ? 1 - q : q; }
  function chi2Sup(x, k) { /* P(χ²(k) > x), approximation de Wilson et Hilferty */
    var z = (Math.pow(x / k, 1 / 3) - (1 - 2 / (9 * k))) / Math.sqrt(2 / (9 * k)); return 1 - phiN(z); }
  function zone(gr) { var z = document.createElement('div'); z.style.flex = '1 1 340px'; z.style.maxWidth = '480px'; gr.appendChild(z); return z; }
  function barres(g, P, vals, couleur, decal, larg) {
    vals.forEach(function (v, k) {
      var x = P.X(k + 1), w = (P.X(2) - P.X(1)) * (larg || 0.6);
      el('rect', { x: x - w / 2 + (decal || 0), y: P.Y(Math.max(0, v)), width: w, height: Math.abs(P.Y(v) - P.Y(0)), fill: couleur }, g);
    });
  }

  /* ---- Stationnarité : vue d'ensemble de nombreuses trajectoires ---- */
  F['stationnarite'] = function (fig) {
    var seed = 41, M = 400, MV = 40, n = 200;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Standard deviation across 400 paths</div><div class="fi-petit" style="margin-top:4px">at date 20</div><div class="fi-grand" data-a style="font-size:26px"></div><div class="fi-petit">at date 200</div><div class="fi-grand" data-b style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var proc = choixListe(c, 'Process', ['white noise', 'AR(1)', 'deterministic trend', 'random walk', 'random walk with drift']);
    proc.value = '1';
    var phi = curseur(c, 'Coefficient φ of the AR(1)', 0, 0.95, 0.8, 0.05), nouveau = bouton(c, 'New paths →');
    function update() {
      var k = Number(proc.value), p = phi.v(), E = normales(seed, M * (n + 1)), traj = [];
      for (var m = 0; m < M; m++) {
        var x = [], v = 0, u = E[m * (n + 1)] / Math.sqrt(1 - 0.25);
        if (k === 1) v = E[m * (n + 1)] / Math.sqrt(1 - p * p);
        for (var t = 1; t <= n; t++) {
          var e = E[m * (n + 1) + t];
          if (k === 0) v = e;
          else if (k === 1) v = p * v + e;
          else if (k === 2) { u = 0.5 * u + e; v = 0.04 * t + u; }
          else if (k === 3) v = v + e;
          else v = 0.15 + v + e;
          x.push(v);
        }
        traj.push(x);
      }
      var moy = [], et = [];
      for (t = 0; t < n; t++) {
        var col = traj.map(function (x) { return x[t]; }), mm = moyenne(col);
        moy.push(mm); et.push(Math.sqrt(varEmp(col)));
      }
      var lo = Math.min.apply(null, moy.map(function (mm, t) { return mm - 2.6 * et[t]; })), hi = Math.max.apply(null, moy.map(function (mm, t) { return mm + 2.6 * et[t]; }));
      vider(z);
      var R = repere(z, { x: [0, n], y: [lo, hi], xt: [0, 50, 100, 150, 200], yt: graduations(lo, hi), xf: function (v) { return v; }, xl: 'date t', label: 'Forty paths of the same process' });
      R.svg.style.width = '100%';
      traj.slice(0, MV).forEach(function (x) { el('path', { d: chemin(x.map(function (v, t) { return [t + 1, v]; }), R.X, R.Y), fill: 'none', stroke: BLEU, 'stroke-opacity': 0.18, 'stroke-width': 1 }, R.g); });
      el('path', { d: chemin(moy.map(function (v, t) { return [t + 1, v]; }), R.X, R.Y), fill: 'none', stroke: NOIR, 'stroke-width': 2 }, R.g);
      [-2, 2].forEach(function (s) { el('path', { d: chemin(moy.map(function (v, t) { return [t + 1, v + s * et[t]]; }), R.X, R.Y), fill: 'none', stroke: ORANGE, 'stroke-width': 2, 'stroke-dasharray': '6 4' }, R.g); });
      c.querySelector('[data-a]').textContent = fr(et[19], 2);
      c.querySelector('[data-b]').textContent = fr(et[199], 2);
      c.querySelector('[data-st]').textContent = k <= 1 ? 'Stationary: the mean and the dispersion do not depend on the date.' : (k === 2 ? 'Not stationary: the mean depends on the date, the dispersion stays stable.' : 'Not stationary: the dispersion grows like the square root of t.');
      phi.aff(fr(p, 2));
    }
    lien([proc, phi.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Forty independent paths of the same process, its mean (in black) and the band of plus or minus two standard deviations (in orange), computed over 400 paths. For a stationary process, the band keeps the same position and the same width at all dates; for a deterministic trend, it rises with the date; for a random walk, it keeps widening.');
  };

  /* ---- Représentation de Wold : réponse à un choc ---- */
  F['reponse-choc'] = function (fig) {
    var H = 30;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Effect of the shock after 5 periods, ψ₅</div><div class="fi-grand" data-p5></div><div class="fi-petit">Sum of the ψⱼ² (variance of the process for σ² = 1): <span data-s></span></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var f1 = curseur(c, 'Coefficient φ₁', -1.5, 1.8, 0.9, 0.05), f2 = curseur(c, 'Coefficient φ₂', -0.95, 0.5, -0.3, 0.05);
    function update() {
      var a = f1.v(), b = f2.v(), psi = [1, a];
      for (var j = 2; j <= H; j++) psi.push(a * psi[j - 1] + b * psi[j - 2]);
      var stat = a + b < 1 && b - a < 1 && Math.abs(b) < 1;
      var lim = Math.max(1.2, Math.min(4, Math.max.apply(null, psi.map(Math.abs)) * 1.1));
      vider(z);
      var R = repere(z, { x: [-0.8, H + 0.8], y: [-lim, lim], xt: [0, 5, 10, 15, 20, 25, 30], yt: graduations(-lim, lim), xf: function (v) { return v; }, xl: 'periods j after the shock', label: 'Coefficients ψⱼ of the infinite moving average representation' });
      R.svg.style.width = '100%';
      el('line', { x1: R.X(-0.8), x2: R.X(H + 0.8), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
      psi.forEach(function (v, j) {
        var w = (R.X(1) - R.X(0)) * 0.6, vv = Math.max(-lim, Math.min(lim, v));
        el('rect', { x: R.X(j) - w / 2, y: R.Y(Math.max(0, vv)), width: w, height: Math.abs(R.Y(vv) - R.Y(0)), fill: stat ? BLEU : ROUGE }, R.g);
      });
      var s = psi.reduce(function (x, v) { return x + v * v; }, 0);
      c.querySelector('[data-p5]').textContent = fr(psi[5], 3);
      c.querySelector('[data-s]').textContent = stat ? fr(s, 3) : 'unbounded';
      c.querySelector('[data-st]').textContent = stat ? (a * a + 4 * b < 0 ? 'Stationary, complex roots: the response oscillates while dying out.' : 'Stationary: the response dies out.') : 'Not stationary: the effect of the shock does not die out.';
      f1.aff(fr(a, 2)); f2.aff(fr(b, 2));
    }
    lien([f1.inp, f2.inp], update); update();
    caption(fig, 'Process Xₜ = φ₁Xₜ₋₁ + φ₂Xₜ₋₂ + vₜ. The coefficient ψⱼ of its representation Xₜ = Σ ψⱼ vₜ₋ⱼ measures the effect, after j periods, of a unit shock. It satisfies the same recurrence as the process: ψⱼ = φ₁ψⱼ₋₁ + φ₂ψⱼ₋₂, with ψ₀ = 1 and ψ₁ = φ₁. When the process is stationary, the ψⱼ decay and the sum of their squares is finite: this is the condition of the Wold representation.');
  };

  /* ---- Bandes de Bartlett et test de Ljung-Box ---- */
  F['bandes-bartlett'] = function (fig) {
    var seed = 14, H = 20;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Autocorrelations outside the band</div><div class="fi-grand" data-k></div><div class="fi-petit">Ljung-Box statistic Q(20): <span data-q></span></div><div class="fi-petit">p-value: <span data-p></span></div>');
    var nn = curseur(c, 'Number of observations n', 50, 500, 150, 10);
    var serie = choixListe(c, 'Series', ['white noise', 'AR(1) with coefficient 0.3']);
    var nouveau = bouton(c, 'New draw →');
    function update() {
      var n = nn.v(), E = normales(seed, n + 50), x = [], v = 0, a = serie.value === '1' ? 0.3 : 0;
      for (var t = 0; t < n + 50; t++) { v = a * v + E[t]; if (t >= 50) x.push(v); }
      var r = acfEmp(x, H).slice(1), b = 1.96 / Math.sqrt(n);
      var Q = n * (n + 2) * r.reduce(function (s, v, h) { return s + v * v / (n - h - 1); }, 0), p = chi2Sup(Q, H);
      vider(z);
      var R = repere(z, { x: [0.3, H + 0.7], y: [-0.4, 0.5], xt: [1, 5, 10, 15, 20], yt: [-0.4, -0.2, 0, 0.2, 0.4], xf: function (v) { return v; }, xl: 'lag h', label: 'Sample autocorrelations and 95% band' });
      R.svg.style.width = '100%';
      el('rect', { x: R.X(0.3), y: R.Y(b), width: R.X(H + 0.7) - R.X(0.3), height: R.Y(-b) - R.Y(b), fill: 'rgba(36,72,199,.08)' }, R.g);
      el('line', { x1: R.X(0.3), x2: R.X(H + 0.7), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
      var hors = 0;
      r.forEach(function (v, h) {
        var out = Math.abs(v) > b; if (out) hors++;
        var w = (R.X(2) - R.X(1)) * 0.55;
        el('rect', { x: R.X(h + 1) - w / 2, y: R.Y(Math.max(0, v)), width: w, height: Math.abs(R.Y(v) - R.Y(0)), fill: out ? ROUGE : BLEU }, R.g);
      });
      c.querySelector('[data-k]').textContent = hors + ' / ' + H;
      c.querySelector('[data-q]').textContent = fr(Q, 2);
      c.querySelector('[data-p]').textContent = fr(p, 3);
      nn.aff(n);
    }
    lien([nn.inp, serie], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Sample autocorrelations of the first 20 lags and band ±1.96/√n. For a white noise, each bar falls outside the band with a probability of about 5%: over twenty lags, a red bar is expected from time to time without the series having any memory. The Ljung-Box test avoids this trap by testing the twenty autocorrelations jointly. With an AR(1) with coefficient 0.3, the first-order autocorrelation falls clearly outside the band and the test rejects as soon as n is large enough.');
  };

  /* ---- MA(1) : autocorrélation d'ordre 1 et inversibilité ---- */
  F['ma1-inversibilite'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">First-order autocorrelation, ρ(1)</div><div class="fi-grand" data-r></div><div class="fi-petit">Same autocorrelation for θ′ = 1/θ = <span data-i></span></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var th = curseur(c, 'Coefficient θ', -3, 3, 0.5, 0.05);
    var R = repere(z, { x: [-3, 3], y: [-0.6, 0.6], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [-0.5, -0.25, 0, 0.25, 0.5], xf: function (v) { return fr(v, 0); }, xl: 'θ', label: 'First-order autocorrelation of an MA(1) as a function of θ' });
    R.svg.style.width = '100%';
    el('rect', { x: R.X(-1), y: R.Y(0.6), width: R.X(1) - R.X(-1), height: R.Y(-0.6) - R.Y(0.6), fill: 'rgba(31,122,77,.08)' }, R.g);
    var pts = []; for (var v = -3; v <= 3.0001; v += 0.02) pts.push([v, v / (1 + v * v)]);
    el('path', { d: chemin(pts, R.X, R.Y), fill: 'none', stroke: BLEU, 'stroke-width': 2.2 }, R.g);
    [-0.5, 0.5].forEach(function (y) { el('line', { x1: R.X(-3), x2: R.X(3), y1: R.Y(y), y2: R.Y(y), stroke: GRIS, 'stroke-dasharray': '4 4' }, R.g); });
    var ligne = el('line', { stroke: ORANGE, 'stroke-dasharray': '4 4', 'stroke-width': 1.5 }, R.g), p1 = el('circle', { r: 6, fill: BLEU }, R.svg), p2 = el('circle', { r: 6, fill: '#fff', stroke: ORANGE, 'stroke-width': 2.5 }, R.svg);
    txt(R.svg, R.X(0), R.Y(0.6) + 14, 'invertible region |θ| < 1', 'middle', { fill: VERT });
    function update() {
      var t = th.v(), r = t / (1 + t * t);
      p1.setAttribute('cx', R.X(t)); p1.setAttribute('cy', R.Y(r));
      var ok = Math.abs(t) > 1e-9;
      p2.style.display = ok && Math.abs(1 / t) <= 3 ? '' : 'none';
      if (ok) { p2.setAttribute('cx', R.X(1 / t)); p2.setAttribute('cy', R.Y(r)); ligne.setAttribute('x1', R.X(t)); ligne.setAttribute('x2', R.X(Math.max(-3, Math.min(3, 1 / t)))); ligne.setAttribute('y1', R.Y(r)); ligne.setAttribute('y2', R.Y(r)); }
      c.querySelector('[data-r]').textContent = fr(r, 3);
      c.querySelector('[data-i]').textContent = ok ? fr(1 / t, 3) : '—';
      c.querySelector('[data-st]').textContent = Math.abs(t) < 1 ? 'Invertible representation: the shock vₜ can be reconstructed from the past of the series.' : (Math.abs(t) === 1 ? 'Unit root of the polynomial Θ: non-invertible representation.' : 'Non-invertible representation: the one with parameter 1/θ is preferred.');
      th.aff(fr(t, 2));
    }
    lien([th.inp], update); update();
    caption(fig, 'For an MA(1), Xₜ = vₜ + θvₜ₋₁, the first-order autocorrelation equals θ/(1 + θ²) and never exceeds 1/2 in absolute value (grey dashed lines). The parameters θ and 1/θ (orange point) give the same autocorrelation: the data cannot distinguish them, and by convention the invertible representation, |θ| < 1 (green region), is retained.');
  };

  /* ---- AR(2) : triangle de stationnarité et autocorrélations ---- */
  F['triangle-ar2'] = function (fig) {
    var H = 20;
    var gr = grille(fig);
    var svg = el('svg', { viewBox: '0 0 480 450', class: 'fi-graphe', role: 'img', 'aria-label': 'Stationarity triangle and autocorrelations of an AR(2)' }, gr);
    var c = cotes(gr, '<div class="fi-petit">Regime</div><div class="fi-grand" data-reg style="font-size:22px;line-height:30px"></div><div class="fi-petit" data-det style="margin-top:6px"></div>');
    var f1 = curseur(c, 'Coefficient φ₁', -2, 2, 1, 0.05), f2 = curseur(c, 'Coefficient φ₂', -1, 1, -0.5, 0.05);
    var X = function (a) { return 50 + (a + 2.2) / 4.4 * 410; }, Y = function (b) { return 230 - (b + 1.2) / 2.4 * 210; };
    el('path', { d: 'M' + X(-2) + ' ' + Y(-1) + 'L' + X(2) + ' ' + Y(-1) + 'L' + X(0) + ' ' + Y(1) + 'Z', fill: 'rgba(36,72,199,.07)', stroke: BLEU, 'stroke-width': 1.5 }, svg);
    var para = []; for (var a = -2; a <= 2.0001; a += 0.05) para.push([a, -a * a / 4]);
    el('path', { d: chemin(para, X, Y), fill: 'none', stroke: ORANGE, 'stroke-width': 1.8, 'stroke-dasharray': '5 4' }, svg);
    el('line', { x1: X(-2.2), x2: X(2.2), y1: Y(0), y2: Y(0), stroke: '#e3e5ea' }, svg); el('line', { x1: X(0), x2: X(0), y1: Y(-1.2), y2: Y(1.2), stroke: '#e3e5ea' }, svg);
    txt(svg, X(2.2), Y(0) - 6, 'φ₁', 'end'); txt(svg, X(0) + 6, Y(1.2) + 12, 'φ₂', 'start');
    txt(svg, X(0), Y(-0.62), 'complex roots', 'middle', { fill: ORANGE }); txt(svg, X(0), Y(0.3), 'real roots', 'middle', { fill: BLEU });
    var pt = el('circle', { r: 7, fill: ROUGE, stroke: '#fff', 'stroke-width': 2 }, svg);
    var g = el('g', {}, svg);
    var P = { X: function (h) { return 50 + (h - 0.5) / H * 410; }, Y: function (v) { return 345 - v * 85; } };
    svg.addEventListener('click', function (e) {
      var r = svg.getBoundingClientRect(), sx = (e.clientX - r.left) * 480 / r.width, sy = (e.clientY - r.top) * 450 / r.height;
      if (sy > 240) return;
      f1.inp.value = Math.round(((sx - 50) / 410 * 4.4 - 2.2) * 20) / 20; f2.inp.value = Math.round(((230 - sy) / 210 * 2.4 - 1.2) * 20) / 20; update();
    });
    svg.style.cursor = 'crosshair';
    function update() {
      var a = f1.v(), b = f2.v(), stat = a + b < 1 && b - a < 1 && Math.abs(b) < 1, cplx = a * a + 4 * b < 0;
      pt.setAttribute('cx', X(a)); pt.setAttribute('cy', Y(b));
      vider(g);
      el('line', { x1: 50, x2: 460, y1: P.Y(0), y2: P.Y(0), stroke: '#c9ccd4' }, g);
      txt(g, 50, 262, 'autocorrelation ρ(h)', 'start');
      [1, 5, 10, 15, 20].forEach(function (h) { txt(g, P.X(h), 446, h); });
      var reg, det;
      if (stat) {
        var r = acfArma(a, b, 0, H).slice(1);
        r.forEach(function (v, k) { var w = 410 / H * 0.55; el('rect', { x: P.X(k + 1) - w / 2, y: P.Y(Math.max(0, v)), width: w, height: Math.abs(P.Y(v) - P.Y(0)), fill: BLEU }, g); });
        if (cplx) {
          var per = 2 * Math.PI / Math.acos(a / (2 * Math.sqrt(-b)));
          reg = 'Stationary, damped cycles'; det = 'Pseudo-period: ' + fr(per, 1) + ' periods; damping √(−φ₂) = ' + fr(Math.sqrt(-b), 2) + ' per period.';
        } else { reg = 'Stationary, exponential decay'; det = 'ρ(1) = φ₁/(1 − φ₂) = ' + fr(a / (1 - b), 3) + '.'; }
      } else { reg = 'Not stationary'; det = 'The point is outside the triangle φ₁ + φ₂ < 1, φ₂ − φ₁ < 1, |φ₂| < 1.'; txt(g, 255, 350, 'no autocorrelation defined', 'middle', { fill: ROUGE }); }
      c.querySelector('[data-reg]').textContent = reg; c.querySelector('[data-det]').textContent = det;
      f1.aff(fr(a, 2)); f2.aff(fr(b, 2));
    }
    lien([f1.inp, f2.inp], update); update();
    caption(fig, 'At the top, the plane of the coefficients (φ₁, φ₂): the AR(2) process is stationary inside the triangle, and its roots are complex below the parabola φ₁² + 4φ₂ = 0. Click in the plane or use the sliders. At the bottom, the corresponding autocorrelations: exponential decay above the parabola, damped sine wave below.');
  };

  /* ---- VAR(1) : fonctions de réponse orthogonalisées ---- */
  F['irf-var'] = function (fig) {
    var H = 15;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Response of x₁ after 1 period</div><div class="fi-grand" data-r1></div><div class="fi-petit">Largest modulus of the eigenvalues: <span data-vp></span></div>');
    var a12 = curseur(c, 'Effect of x₂ on x₁ (a₁₂)', -0.6, 0.6, 0.3, 0.05), a21 = curseur(c, 'Effect of x₁ on x₂ (a₂₁)', -0.6, 0.6, 0, 0.05), rho = curseur(c, 'Correlation of the shocks', -0.8, 0.8, 0.4, 0.05);
    var choc = choixListe(c, 'Shock on', ['x₁', 'x₂']), ordre = choixListe(c, 'Cholesky ordering', ['x₁ then x₂', 'x₂ then x₁']);
    function update() {
      var A = [[0.5, a12.v()], [a21.v(), 0.6]], r = rho.v(), k = Number(choc.value);
      var Pm = ordre.value === '0' ? [[1, 0], [r, Math.sqrt(1 - r * r)]] : [[Math.sqrt(1 - r * r), r], [0, 1]];
      var v = [Pm[0][k], Pm[1][k]], rep = [];
      for (var h = 0; h <= H; h++) { rep.push(v.slice()); v = [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]; }
      var tr = A[0][0] + A[1][1], det = A[0][0] * A[1][1] - A[0][1] * A[1][0], disc = tr * tr - 4 * det;
      var mod = disc >= 0 ? Math.max(Math.abs((tr + Math.sqrt(disc)) / 2), Math.abs((tr - Math.sqrt(disc)) / 2)) : Math.sqrt(det);
      vider(z);
      var R = repere(z, { x: [0, H], y: [-0.6, 1.2], xt: [0, 5, 10, 15], yt: [-0.5, 0, 0.5, 1], xf: function (v) { return v; }, xl: 'horizon h', label: 'Responses of x₁ and x₂ to an orthogonalised shock' });
      R.svg.style.width = '100%';
      el('line', { x1: R.X(0), x2: R.X(H), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
      el('path', { d: chemin(rep.map(function (v, h) { return [h, v[0]]; }), R.X, R.Y), fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g);
      el('path', { d: chemin(rep.map(function (v, h) { return [h, v[1]]; }), R.X, R.Y), fill: 'none', stroke: ORANGE, 'stroke-width': 2.5 }, R.g);
      txt(R.svg, R.X(H) - 4, R.Y(1.2) + 14, 'x₁', 'end', { fill: BLEU, 'font-size': 14 }); txt(R.svg, R.X(H) - 4, R.Y(1.2) + 30, 'x₂', 'end', { fill: ORANGE, 'font-size': 14 });
      c.querySelector('[data-r1]').textContent = fr(rep[1][0], 3);
      c.querySelector('[data-vp]').textContent = fr(mod, 3) + (mod < 1 ? ' (stationary)' : ' (not stationary)');
      a12.aff(fr(a12.v(), 2)); a21.aff(fr(a21.v(), 2)); rho.aff(fr(r, 2));
    }
    lien([a12.inp, a21.inp, rho.inp, choc, ordre], update); update();
    caption(fig, 'Two-variable VAR(1), with a₁₁ = 0.5 and a₂₂ = 0.6. The curves give the response of x₁ (blue) and x₂ (orange) to an orthogonalised one-standard-deviation shock. When the shocks are correlated, the response at date 0 depends on the Cholesky ordering: the variable placed first can affect the other instantaneously, not the other way round. With a₂₁ = 0, x₁ does not Granger-cause x₂: a shock on x₁ reaches x₂ only through the instantaneous correlation of the shocks.');
  };

  /* ---- Cointégration et force de rappel ---- */
  F['cointegration'] = function (fig) {
    var seed = 6, n = 200, beta = 1;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Engle-Granger test on the deviation</div><div class="fi-grand" data-t></div><div class="fi-petit">5% critical value: −3.34</div><div class="fi-petit" data-v style="margin-top:6px"></div><div class="fi-petit">Half-life of a deviation: <span data-hl></span></div>');
    var lam = curseur(c, 'Restoring force λ', -0.6, 0, -0.2, 0.01), nouveau = bouton(c, 'New series →');
    function update() {
      var l = lam.v(), E = normales(seed, 2 * n), x = [0], zz = [0], y = [0];
      for (var t = 1; t < n; t++) { x.push(x[t - 1] + E[t]); zz.push((1 + l) * zz[t - 1] + 0.7 * E[n + t]); y.push(2 + beta * x[t] + zz[t]); }
      /* régression statique de y sur x, puis test de Dickey-Fuller augmenté (sans constante, un retard) sur les résidus */
      var m = mco(x.map(function (v) { return [1, v]; }), y), u = y.map(function (v, t) { return v - m.b[0] - m.b[1] * x[t]; });
      var s11 = 0, s12 = 0, s22 = 0, r1 = 0, r2 = 0, k, du = [];
      for (t = 2; t < n; t++) { var a = u[t - 1], b = u[t - 1] - u[t - 2], d = u[t] - u[t - 1]; s11 += a * a; s12 += a * b; s22 += b * b; r1 += a * d; r2 += b * d; du.push([a, b, d]); }
      var det = s11 * s22 - s12 * s12, g = (s22 * r1 - s12 * r2) / det, dl = (s11 * r2 - s12 * r1) / det, scr = 0;
      du.forEach(function (q) { var e = q[2] - g * q[0] - dl * q[1]; scr += e * e; });
      var tg = g / Math.sqrt(scr / (du.length - 2) * s22 / det);
      vider(z);
      var bo = bornes(x.concat(y));
      var R = repere(z, { x: [0, n], y: bo, xt: [0, 50, 100, 150, 200], yt: graduations(bo[0], bo[1]), xf: function (v) { return v; }, label: 'Two integrated series and their deviation', h: 260 });
      R.svg.style.width = '100%';
      el('path', { d: chemin(x.map(function (v, t) { return [t, v]; }), R.X, R.Y), fill: 'none', stroke: BLEU, 'stroke-width': 1.6 }, R.g);
      el('path', { d: chemin(y.map(function (v, t) { return [t, v]; }), R.X, R.Y), fill: 'none', stroke: ORANGE, 'stroke-width': 1.6 }, R.g);
      txt(R.svg, R.ml + 4, 24, 'xₜ', 'start', { fill: BLEU, 'font-size': 14 }); txt(R.svg, R.ml + 26, 24, 'yₜ', 'start', { fill: ORANGE, 'font-size': 14 });
      var bz = bornes(u);
      var R2 = repere(z, { x: [0, n], y: bz, xt: [0, 50, 100, 150, 200], yt: graduations(bz[0], bz[1], 3), xf: function (v) { return v; }, xl: 'date t', label: 'Deviation from the long-run relationship', h: 170 });
      R2.svg.style.width = '100%';
      el('line', { x1: R2.X(0), x2: R2.X(n), y1: R2.Y(0), y2: R2.Y(0), stroke: '#c9ccd4' }, R2.g);
      el('path', { d: chemin(u.map(function (v, t) { return [t, v]; }), R2.X, R2.Y), fill: 'none', stroke: VERT, 'stroke-width': 1.4 }, R2.g);
      txt(R2.svg, R2.ml + 4, 24, 'deviation ẑₜ', 'start', { fill: VERT, 'font-size': 13 });
      c.querySelector('[data-t]').textContent = fr(tg, 2);
      c.querySelector('[data-t]').style.color = tg < -3.34 ? VERT : ROUGE;
      c.querySelector('[data-v]').textContent = tg < -3.34 ? 'The absence of cointegration is rejected at the 5% level.' : 'The absence of cointegration is not rejected at the 5% level.';
      c.querySelector('[data-hl]').textContent = l < 0 ? fr(Math.log(0.5) / Math.log(1 + l), 1) + ' periods' : 'infinite';
      lam.aff(fr(l, 2));
    }
    lien([lam.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'The series x is a random walk; y follows 2 + x, up to a deviation that shrinks at rate λ each period. At the top, the two series, both integrated of order 1; at the bottom, the estimated deviation from their long-run relationship. With λ < 0, the deviation is stationary: the series are cointegrated, and the Engle-Granger test detects it all the better as the restoring force is strong. With λ = 0, the deviation becomes a random walk: the series drift apart.');
  };

  /* ---- ARCH(1) : queues épaisses ---- */
  F['arch-queues'] = function (fig) {
    var seed = 33, n = 5000;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Kurtosis</div><div class="fi-petit" style="margin-top:4px">theoretical</div><div class="fi-grand" data-kt style="font-size:26px"></div><div class="fi-petit">empirical (5,000 draws): <span data-ke></span></div><div class="fi-petit">Returns beyond 3 standard deviations: <span data-q></span> (normal distribution: 0.27%)</div>');
    var al = curseur(c, 'Coefficient α', 0, 0.8, 0.4, 0.02), nouveau = bouton(c, 'New draw →');
    function update() {
      var a = al.v(), w = 1 - a, E = normales(seed, n + 100), e = 0, x = [];
      for (var t = 0; t < n + 100; t++) { e = Math.sqrt(w + a * e * e) * E[t]; if (t >= 100) x.push(e); }
      var m2 = moyenne(x.map(function (v) { return v * v; })), m4 = moyenne(x.map(function (v) { return v * v * v * v; })), sd = Math.sqrt(m2);
      var zst = x.map(function (v) { return v / sd; }), q = zst.filter(function (v) { return Math.abs(v) > 3; }).length / n;
      vider(z);
      var R = repere(z, { x: [-5, 5], y: [0, 0.75], xt: [-4, -2, 0, 2, 4], yt: [0, 0.25, 0.5, 0.75], xf: function (v) { return fr(v, 0); }, xl: 'standardised return', label: 'Histogram of returns and density of the normal distribution' });
      R.svg.style.width = '100%';
      histogramme(R.g, R.X, R.Y, zst, -5, 5, 0.25, BLEU);
      el('path', { d: densiteNormale(R.X, R.Y, -5, 5), fill: 'none', stroke: ROUGE, 'stroke-width': 2 }, R.g);
      c.querySelector('[data-kt]').textContent = 3 * a * a < 1 ? fr(3 * (1 - a * a) / (1 - 3 * a * a), 2) : 'infinite';
      c.querySelector('[data-ke]').textContent = fr(m4 / (m2 * m2), 2);
      c.querySelector('[data-q]').textContent = fr(100 * q, 2) + '%';
      al.aff(fr(a, 2));
    }
    lien([al.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); }); update();
    caption(fig, 'Returns vₜ = σₜηₜ of an ARCH(1), with σₜ² = (1 − α) + αvₜ₋₁² and Gaussian ηₜ, scaled to a variance of 1 and compared with the normal distribution (in red). As α increases, the distribution becomes more peaked at the centre and its tails thicken: large moves are much more frequent than the normal distribution predicts. Beyond α = 1/√3 ≈ 0.58, the fourth moment no longer exists and the sample kurtosis varies strongly from one draw to the next.');
  };

  /* ---- Stationnarité en moyenne et en variance : quatre formes de séries ---- */
  F['formes-series'] = function (fig) {
    var n = 200, seed = 21, L = 10;
    var gr = grille(fig);
    gr.style.alignItems = 'flex-start';
    gr.style.gap = '12px 32px';
    var cas = ['Stationary in mean and in variance', 'Not stationary in mean', 'Not stationary in variance', 'Not stationary in mean or in variance'];
    var zones = cas.map(function (t) {
      var z = zone(gr);
      z.style.flex = '1 1 300px';
      var h = document.createElement('div');
      h.className = 'fi-petit';
      h.style.fontWeight = '600';
      h.textContent = t;
      z.appendChild(h);
      var d = document.createElement('div');
      z.appendChild(d);
      return d;
    });
    var bas = document.createElement('div');
    fig.appendChild(bas);
    var nouveau = bouton(bas, 'New draw →');
    function locales(x) {
      var m = [], s = [];
      for (var t = 0; t < x.length; t++) {
        var a = Math.max(0, t - L), b = Math.min(x.length - 1, t + L), w = x.slice(a, b + 1);
        var mm = moyenne(w);
        m.push(mm);
        s.push(Math.sqrt(w.reduce(function (acc, v) { return acc + (v - mm) * (v - mm); }, 0) / w.length));
      }
      return { m: m, s: s };
    }
    function update() {
      var E = normales(seed, 4 * n), S4 = [[], [], [], []], u = [0, 0, 0, 0];
      for (var t = 0; t < n; t++) {
        for (var k = 0; k < 4; k++) u[k] = 0.5 * u[k] + E[k * n + t];
        S4[0].push(10 + u[0]);
        S4[1].push(4 + 0.06 * t + u[1]);
        S4[2].push(10 + (0.15 + 0.022 * t) * u[2]);
        S4[3].push(5 * Math.exp(0.011 * t) * (1 + 0.1 * u[3]));
      }
      S4.forEach(function (x, k) {
        var d = zones[k], loc = locales(x);
        while (d.firstChild) d.removeChild(d.firstChild);
        var bas_ = loc.m.map(function (v, t) { return v - 2 * loc.s[t]; }), haut = loc.m.map(function (v, t) { return v + 2 * loc.s[t]; });
        var lo = Math.min(Math.min.apply(null, x), Math.min.apply(null, bas_)), hi = Math.max(Math.max.apply(null, x), Math.max.apply(null, haut));
        var marge = (hi - lo) * 0.06;
        lo -= marge; hi += marge;
        var R = repere(d, { x: [0, n - 1], y: [lo, hi], xt: [0, 50, 100, 150], yt: graduations(lo, hi, 3), xf: function (v) { return v; }, yf: function (v) { return fr(v, 0); }, xl: 'date t', label: cas[k], w: 480, h: 220 });
        R.svg.style.width = '100%';
        el('path', { d: chemin(x.map(function (v, t) { return [t, v]; }), R.X, R.Y), fill: 'none', stroke: BLEU, 'stroke-width': 1.2 }, R.g);
        el('path', { d: chemin(loc.m.map(function (v, t) { return [t, v]; }), R.X, R.Y), fill: 'none', stroke: NOIR, 'stroke-width': 2 }, R.g);
        [bas_, haut].forEach(function (y) { el('path', { d: chemin(y.map(function (v, t) { return [t, v]; }), R.X, R.Y), fill: 'none', stroke: ORANGE, 'stroke-width': 2, 'stroke-dasharray': '6 4' }, R.g); });
      });
    }
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'Four simulated series, with their local mean (in black, computed over the 21 dates surrounding each date) and an envelope of plus or minus two local standard deviations (in orange). A stationary series oscillates around a fixed mean, within a band of constant width, like the regular trace of an electrocardiogram. A trend makes the series non-stationary in mean: the band rises without widening, and the first difference makes it stationary. A growing dispersion gives the series the shape of a funnel: the mean is stable, but the series is not stationary in variance. Exponential growth combines both defects: the log difference, which turns the series into a growth rate, makes it stationary in variance and in mean.');
  };

  /* ---- Algorithme des k-means pas à pas ---- */
  F['kmeans'] = function (fig) {
    var COUL = ['#2448c7', '#b3261e', '#1f7a4d', '#d98e04', '#7b3fb5', '#0e8a8a'];
    var G = [[2, 2.6], [2.6, 7.6], [7.2, 2.2], [7.6, 7.2]], P = [], E = normales(5, 240);
    for (var i = 0; i < 120; i++) { var g0 = G[i % 4]; P.push([g0[0] + 0.85 * E[2 * i], g0[1] + 0.85 * E[2 * i + 1]]); }
    var n = P.length, gx = moyenne(P.map(function (p) { return p[0]; })), gy = moyenne(P.map(function (p) { return p[1]; })), IT = 0;
    P.forEach(function (p) { IT += (p[0] - gx) * (p[0] - gx) + (p[1] - gy) * (p[1] - gy); });
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Assignments carried out</div><div class="fi-grand" data-it></div><div class="fi-petit">Share of within-cluster inertia: <span data-iw></span></div><div class="fi-petit" data-st style="margin-top:6px"></div><div class="fi-petit" data-h style="margin-top:6px"></div>');
    var kk = curseur(c, 'Number of clusters k', 2, 6, 4);
    var bPas = bouton(c, 'Next step →'), bFin = bouton(c, 'Run to convergence →'), bInit = bouton(c, 'New initialisation →');
    [bPas, bFin, bInit].forEach(function (b) { b.style.display = 'block'; b.style.marginTop = '10px'; });
    var m, lab, phase, it, conv, traces, hist = [], etat;
    function initialiser() {
      var k = kk.v(), pris = [];
      while (pris.length < k) { var j = Math.floor(Math.random() * n); if (pris.indexOf(j) < 0) pris.push(j); }
      m = pris.map(function (j) { return P[j].slice(); });
      traces = m.map(function (p) { return [p.slice()]; });
      lab = null; phase = 'A'; it = 0; conv = false;
      etat = 'Initialisation: ' + k + ' individuals drawn at random serve as starting centres.';
    }
    function partInertie() {
      if (!lab) return null;
      var k = m.length, sx = new Array(k).fill(0), sy = new Array(k).fill(0), nb = new Array(k).fill(0), w = 0;
      P.forEach(function (p, i) { sx[lab[i]] += p[0]; sy[lab[i]] += p[1]; nb[lab[i]]++; });
      P.forEach(function (p, i) { var j = lab[i], bx = sx[j] / nb[j], by = sy[j] / nb[j]; w += (p[0] - bx) * (p[0] - bx) + (p[1] - by) * (p[1] - by); });
      return w / IT;
    }
    function etape() {
      if (conv) return;
      if (phase === 'A') {
        var nouv = P.map(function (p, i) {
          var best = lab ? lab[i] : 0, db = Infinity;
          if (lab) { var a = m[lab[i]]; db = (p[0] - a[0]) * (p[0] - a[0]) + (p[1] - a[1]) * (p[1] - a[1]); }
          m.forEach(function (a, j) { var d = (p[0] - a[0]) * (p[0] - a[0]) + (p[1] - a[1]) * (p[1] - a[1]); if (d < db) { db = d; best = j; } });
          return best;
        });
        var change = !lab || nouv.some(function (v, i) { return v !== lab[i]; });
        if (!change) {
          conv = true;
          etat = 'Convergence: no individual changes cluster any more. The partition obtained depends on the starting centres.';
          hist.push(partInertie());
          return;
        }
        lab = nouv; it++; phase = 'M';
        etat = 'Assignment: each individual joins the cluster of the nearest centre.';
      } else {
        m = m.map(function (a, j) {
          var sx = 0, sy = 0, nb = 0;
          P.forEach(function (p, i) { if (lab[i] === j) { sx += p[0]; sy += p[1]; nb++; } });
          return nb ? [sx / nb, sy / nb] : a;
        });
        m.forEach(function (a, j) { traces[j].push(a.slice()); });
        phase = 'A';
        etat = 'Update: each centre is replaced by the barycentre of its cluster.';
      }
    }
    function dessiner() {
      vider(z);
      var R = repere(z, { x: [-1, 11], y: [-1, 11], xt: [0, 2, 4, 6, 8, 10], yt: [0, 2, 4, 6, 8, 10], xf: function (v) { return v; }, yf: function (v) { return v; }, label: 'Cloud of individuals, clusters and centres', h: 420 });
      R.svg.style.width = '100%';
      P.forEach(function (p, i) { el('circle', { cx: R.X(p[0]), cy: R.Y(p[1]), r: 4.5, fill: lab ? COUL[lab[i]] : GRIS, 'fill-opacity': 0.75 }, R.g); });
      traces.forEach(function (tr, j) { if (tr.length > 1) el('path', { d: chemin(tr, R.X, R.Y), fill: 'none', stroke: COUL[j], 'stroke-width': 1.5, 'stroke-dasharray': '4 3' }, R.g); });
      m.forEach(function (a, j) {
        var x = R.X(a[0]), y = R.Y(a[1]), s = 9;
        el('path', { d: 'M' + x + ' ' + (y - s) + 'L' + (x + s) + ' ' + y + 'L' + x + ' ' + (y + s) + 'L' + (x - s) + ' ' + y + 'Z', fill: COUL[j], stroke: NOIR, 'stroke-width': 2 }, R.g);
      });
      c.querySelector('[data-it]').textContent = it;
      var q = partInertie();
      c.querySelector('[data-iw]').textContent = q === null ? '—' : fr(100 * q, 1) + '%';
      c.querySelector('[data-st]').textContent = etat;
      c.querySelector('[data-h]').textContent = hist.length ? 'Shares obtained at convergence over successive initialisations: ' + hist.slice(-6).map(function (v) { return fr(100 * v, 1) + '%'; }).join(' ; ') : '';
      kk.aff(m.length);
    }
    bPas.addEventListener('click', function () { etape(); dessiner(); });
    bFin.addEventListener('click', function () { var g = 0; while (!conv && g++ < 200) etape(); dessiner(); });
    bInit.addEventListener('click', function () { initialiser(); dessiner(); });
    lien([kk.inp], function () { if (kk.v() !== m.length) { hist = []; initialiser(); dessiner(); } });
    initialiser(); dessiner();
    caption(fig, 'One hundred and twenty individuals spread over four groups. Each step alternates the assignment of each individual to the nearest centre and the move of each centre to the barycentre of its cluster; the dotted lines trace the path of the centres. The within-cluster inertia decreases at each step, and the algorithm stops when no individual changes cluster any more. By rerunning several initialisations, one sees that the final partition depends on them: some stop at a local minimum, where two groups are merged into a single cluster while another is cut in two.');
  };

  /* ---- Compromis biais-variance : ajustement polynomial et erreurs d'entraînement et de test ---- */
  F['biais-variance'] = function (fig) {
    var nA = 30, nT = 300, sig = 0.3, dmax = 12, seed = 11;
    function g(x) { return Math.sin(2 * Math.PI * x); }
    function legendre(x, d) { var P = [1, x]; for (var k = 1; k < d; k++) P.push(((2 * k + 1) * x * P[k] - k * P[k - 1]) / (k + 1)); return P.slice(0, d + 1); }
    function resoudre(A, b) {
      var n = b.length, M = A.map(function (r, i) { return r.concat([b[i]]); });
      for (var c = 0; c < n; c++) {
        var p = c; for (var r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
        var t = M[c]; M[c] = M[p]; M[p] = t;
        for (r = c + 1; r < n; r++) { var f = M[r][c] / M[c][c]; for (var k = c; k <= n; k++) M[r][k] -= f * M[c][k]; }
      }
      var x = new Array(n).fill(0);
      for (var i = n - 1; i >= 0; i--) { var s = M[i][n]; for (var j = i + 1; j < n; j++) s -= M[i][j] * x[j]; x[i] = s / M[i][i]; }
      return x;
    }
    function ajuster(xs, ys, d) {
      var B = xs.map(function (x) { return legendre(2 * x - 1, d); }), A = [], b = [];
      for (var i = 0; i <= d; i++) { A.push([]); b.push(0); for (var j = 0; j <= d; j++) A[i].push(0); }
      B.forEach(function (r, k) { for (var i = 0; i <= d; i++) { b[i] += r[i] * ys[k]; for (var j = 0; j <= d; j++) A[i][j] += r[i] * r[j]; } });
      for (i = 0; i <= d; i++) A[i][i] += 1e-10;
      var c = resoudre(A, b);
      return function (x) { var r = legendre(2 * x - 1, d), s = 0; for (var i = 0; i <= d; i++) s += c[i] * r[i]; return s; };
    }
    var gr = grille(fig), z = zone(gr), c = cotes(gr, '<div class="fi-petit">Mean squared error</div><div class="fi-petit" style="margin-top:4px">on the training set</div><div class="fi-grand" data-a style="font-size:26px"></div><div class="fi-petit">on the test set</div><div class="fi-grand" data-t style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var dg = curseur(c, 'Degree of the polynomial (complexity)', 1, dmax, 3, 1);
    var nouveau = bouton(c, 'New sample →');
    var z2 = document.createElement('div'); z2.style.flex = '1 1 100%'; gr.appendChild(z2);
    var xa, ya, xt, yt, errA, errT;
    function tirer() {
      var E = normales(seed, nA + nT), U = S.rng(seed + 1);
      xa = []; ya = []; xt = []; yt = [];
      for (var i = 0; i < nA; i++) { var x = U.u(); xa.push(x); ya.push(g(x) + sig * E[i]); }
      for (i = 0; i < nT; i++) { x = U.u(); xt.push(x); yt.push(g(x) + sig * E[nA + i]); }
      errA = []; errT = [];
      for (var d = 1; d <= dmax; d++) {
        var f = ajuster(xa, ya, d), sa = 0, st = 0;
        xa.forEach(function (x, k) { sa += Math.pow(ya[k] - f(x), 2); });
        xt.forEach(function (x, k) { st += Math.pow(yt[k] - f(x), 2); });
        errA.push(sa / nA); errT.push(st / nT);
      }
    }
    function update() {
      var d = dg.v(); dg.aff(d);
      vider(z); vider(z2);
      var R = repere(z, { x: [0, 1], y: [-2, 2], xt: [0, 0.25, 0.5, 0.75, 1], yt: [-2, -1, 0, 1, 2], xf: function (v) { return fr(v, 2); }, yf: function (v) { return fr(v, 0); }, xl: 'x', label: 'Training data, true function and fitted polynomial' });
      R.svg.style.width = '100%';
      var pts = []; for (var k = 0; k <= 200; k++) pts.push([k / 200, g(k / 200)]);
      el('path', { d: chemin(pts, R.X, R.Y), fill: 'none', stroke: GRIS, 'stroke-width': 2, 'stroke-dasharray': '6 4' }, R.g);
      var f = ajuster(xa, ya, d), q = [];
      for (k = 0; k <= 400; k++) { var y = f(k / 400); q.push([k / 400, Math.max(-2.2, Math.min(2.2, y))]); }
      el('path', { d: chemin(q, R.X, R.Y), fill: 'none', stroke: ORANGE, 'stroke-width': 2.5 }, R.g);
      xa.forEach(function (x, i) { el('circle', { cx: R.X(x), cy: R.Y(ya[i]), r: 4, fill: BLEU }, R.g); });
      var hi = Math.min(1.2, Math.max.apply(null, errT) * 1.1);
      var R2 = repere(z2, { x: [0.5, dmax + 0.5], y: [0, hi], xt: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], yt: graduations(0, hi, 4), xf: function (v) { return v; }, yf: function (v) { return fr(v, 2); }, xl: 'degree of the polynomial', label: 'Training error and test error by complexity', h: 260, w: 900 });
      R2.svg.style.width = '100%';
      el('line', { x1: R2.X(d), x2: R2.X(d), y1: R2.Y(0), y2: R2.Y(hi), stroke: GRIS, 'stroke-dasharray': '4 4' }, R2.g);
      el('line', { x1: R2.X(0.5), x2: R2.X(dmax + 0.5), y1: R2.Y(sig * sig), y2: R2.Y(sig * sig), stroke: GRIS, 'stroke-width': 1 }, R2.g);
      [[errA, BLEU], [errT, ROUGE]].forEach(function (s) {
        var pts2 = s[0].map(function (v, k) { return [k + 1, Math.min(v, hi)]; });
        el('path', { d: chemin(pts2, R2.X, R2.Y), fill: 'none', stroke: s[1], 'stroke-width': 2.5 }, R2.g);
        pts2.forEach(function (p) { el('circle', { cx: R2.X(p[0]), cy: R2.Y(p[1]), r: 3.5, fill: s[1] }, R2.g); });
      });
      txt(R2.g, R2.X(dmax + 0.3), R2.Y(Math.min(errA[dmax - 1], hi)) - 8, 'training', 'end', { fill: BLEU, 'font-size': 13 });
      txt(R2.g, R2.X(dmax + 0.3), R2.Y(Math.min(errT[dmax - 1], hi)) - 8, 'test', 'end', { fill: ROUGE, 'font-size': 13 });
      c.querySelector('[data-a]').textContent = fr(errA[d - 1], 3);
      c.querySelector('[data-t]').textContent = fr(errT[d - 1], 3);
      var best = errT.indexOf(Math.min.apply(null, errT)) + 1;
      c.querySelector('[data-st]').textContent = d < best - 1 ? 'Underfitting: the model is too simple, it is biased.' : d > best + 2 ? 'Overfitting: the model follows the noise, its variance is high.' : 'Good trade-off between bias and variance (best degree on this sample: ' + best + ').';
    }
    lien([dg.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); tirer(); update(); });
    tirer(); update();
    caption(fig, 'Thirty training points (in blue) are drawn around a sine curve (grey dotted line), with a noise of standard deviation 0.3. The polynomial fitted by least squares (in orange) is all the more flexible as its degree is high. Below, the mean squared error on the training points (in blue) always decreases with the degree, while the error on 300 test points (in red) decreases then rises again: too low a degree gives a biased model, too high a degree a model that follows the noise. The horizontal grey line marks the irreducible error, the variance of the noise.');
  };

  /* ---- Courbe ROC : scores de deux classes, seuil, AUC ---- */
  F['roc'] = function (fig) {
    var gr = grille(fig), z = zone(gr), c = cotes(gr, '<div class="fi-petit">AUC</div><div class="fi-grand" data-auc></div><div class="fi-petit">For 100 individuals of each class, at the chosen threshold:</div><div class="fi-petit" data-mc style="margin-top:4px"></div><div class="fi-petit" data-tx style="margin-top:6px"></div>');
    var sep = curseur(c, 'Gap between the mean scores of the two classes', 0, 3, 1.5, 0.1);
    var seuil = curseur(c, 'Decision threshold c', -3, 4.5, 0.75, 0.05);
    var z2 = zone(gr);
    function update() {
      var d = sep.v(), s = seuil.v(); sep.aff(fr(d, 1)); seuil.aff(fr(s, 2));
      vider(z); vider(z2);
      var R = repere(z, { x: [-4, 6], y: [0, 0.45], xt: [-4, -2, 0, 2, 4, 6], yt: [0, 0.2, 0.4], xf: function (v) { return v; }, yf: function (v) { return fr(v, 1); }, xl: 'score', label: 'Distribution of the scores of the two classes' });
      R.svg.style.width = '100%';
      function dens(m, coul, rempl) {
        var pts = [], aire = [];
        for (var v = -4; v <= 6.001; v += 0.05) { var y = Math.exp(-(v - m) * (v - m) / 2) / Math.sqrt(2 * Math.PI); pts.push([v, y]); if (v >= s) aire.push([v, y]); }
        if (aire.length) { aire = [[aire[0][0], 0]].concat(aire, [[aire[aire.length - 1][0], 0]]); el('path', { d: chemin(aire, R.X, R.Y) + 'Z', fill: coul, 'fill-opacity': rempl, stroke: 'none' }, R.g); }
        el('path', { d: chemin(pts, R.X, R.Y), fill: 'none', stroke: coul, 'stroke-width': 2.5 }, R.g);
      }
      dens(0, BLEU, 0.18); dens(d, ROUGE, 0.18);
      el('line', { x1: R.X(s), x2: R.X(s), y1: R.Y(0), y2: R.Y(0.45), stroke: NOIR, 'stroke-width': 2, 'stroke-dasharray': '6 4' }, R.g);
      txt(R.g, R.X(0), R.Y(0.42), 'class 0', 'middle', { fill: BLEU, 'font-size': 13 });
      txt(R.g, R.X(d), R.Y(0.42) + 16, 'class 1', 'middle', { fill: ROUGE, 'font-size': 13 });
      var R2 = repere(z2, { x: [0, 1], y: [0, 1], xt: [0, 0.25, 0.5, 0.75, 1], yt: [0, 0.25, 0.5, 0.75, 1], xf: function (v) { return fr(v, 2); }, yf: function (v) { return fr(v, 2); }, xl: 'false positive rate (FPR)', label: 'ROC curve' });
      R2.svg.style.width = '100%';
      el('line', { x1: R2.X(0), y1: R2.Y(0), x2: R2.X(1), y2: R2.Y(1), stroke: GRIS, 'stroke-dasharray': '5 4' }, R2.g);
      var pts = [[0, 0]];
      for (var t = 8; t >= -6; t -= 0.05) pts.push([1 - phiN(t), 1 - phiN(t - d)]);
      pts.push([1, 1]);
      el('path', { d: chemin(pts.concat([[1, 0]]), R2.X, R2.Y) + 'Z', fill: ROUGE, 'fill-opacity': 0.08, stroke: 'none' }, R2.g);
      el('path', { d: chemin(pts, R2.X, R2.Y), fill: 'none', stroke: ROUGE, 'stroke-width': 2.5 }, R2.g);
      var fpr = 1 - phiN(s), tpr = 1 - phiN(s - d);
      el('circle', { cx: R2.X(fpr), cy: R2.Y(tpr), r: 6, fill: NOIR }, R2.g);
      txt(R2.g, R2.X(0.02), R2.Y(0.95), 'TPR', 'start', { fill: NOIR, 'font-size': 12 });
      var auc = phiN(d / Math.SQRT2);
      c.querySelector('[data-auc]').textContent = fr(auc, 3);
      var t1 = Math.round(100 * tpr), f1 = Math.round(100 * fpr);
      c.querySelector('[data-mc]').innerHTML = 'true positives <b>' + t1 + '</b>, false negatives <b>' + (100 - t1) + '</b><br>false positives <b>' + f1 + '</b>, true negatives <b>' + (100 - f1) + '</b>';
      c.querySelector('[data-tx]').textContent = 'TPR = ' + fr(tpr, 2) + '; FPR = ' + fr(fpr, 2) + '.';
    }
    lien([sep.inp, seuil.inp], update);
    update();
    caption(fig, 'The scores of class 0 (in blue) and class 1 (in red) follow two normal distributions with the same standard deviation. Individuals whose score exceeds the threshold (dotted line) are classified as 1: the shaded area under the red curve to the right of the threshold is the true positive rate, the one under the blue curve the false positive rate. Moving the threshold travels along the ROC curve (black dot); moving the two distributions apart pulls the curve away from the diagonal and increases the AUC, which here equals the probability that an individual of class 1 has a higher score than an individual of class 0.');
  };

  /* ---- IA : température et top-p sur la distribution du prochain token ---- */
  F['softmax-temperature'] = function (fig) {
    var mots = 'sofa|bed|rug|roof|ledge|keyboard|newspaper|cloud'.split('|');
    var logits = [3.1, 2.8, 2.0, 1.3, 1.0, 0.4, 0.0, -1.0];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit" data-ctx></div><div class="fi-petit" style="margin-top:6px">Probability of the most likely token</div><div class="fi-grand" data-p1 style="font-size:26px"></div><div class="fi-petit">Tokens kept by top-p</div><div class="fi-grand" data-m style="font-size:26px"></div><div class="fi-petit" data-tir style="margin-top:6px"></div>');
    c.querySelector('[data-ctx]').textContent = 'Context: “The cat is sleeping on the …”';
    var tp = curseur(c, 'Temperature T', 0.1, 2, 1, 0.05);
    var pp = curseur(c, 'Top-p threshold', 0.1, 1, 0.9, 0.05);
    var tirer = bouton(c, 'Draw 20 tokens →');
    var dernier = '';
    function probas(T) {
      var m = Math.max.apply(null, logits), e = logits.map(function (z0) { return Math.exp((z0 - m) / T); });
      var s = e.reduce(function (a, b) { return a + b; }, 0);
      return e.map(function (v) { return v / s; });
    }
    function noyau(P, p) {
      var cum = 0, M = 0;
      while (M < P.length && cum < p - 1e-9) { cum += P[M]; M++; }
      return { M: Math.max(1, M), masse: cum };
    }
    function update() {
      var T = tp.v(), p = pp.v(); tp.aff(fr(T, 2)); pp.aff(fr(p, 2));
      vider(z);
      var P = probas(T), P1 = probas(1), N = noyau(P, p);
      var hi = Math.min(1, Math.max(0.5, Math.ceil(Math.max(P[0], P1[0]) * 10 + 0.5) / 10));
      var R = repere(z, { x: [0.4, 8.6], y: [0, hi], xt: [], yt: graduations(0, hi, 4), yf: function (v) { return fr(v, 1); }, label: 'Probability of each candidate token', mb: 74 });
      R.svg.style.width = '100%';
      P.forEach(function (v, k) {
        var x = R.X(k + 1), w = (R.X(2) - R.X(1)) * 0.62, dans = k < N.M;
        el('rect', { x: x - w / 2, y: R.Y(v), width: w, height: R.Y(0) - R.Y(v), fill: dans ? BLEU : GRIS, 'fill-opacity': dans ? 0.85 : 0.35 }, R.g);
        el('line', { x1: x - w / 2 - 3, x2: x + w / 2 + 3, y1: R.Y(P1[k]), y2: R.Y(P1[k]), stroke: NOIR, 'stroke-width': 1.5, 'stroke-dasharray': '3 3' }, R.g);
        txt(R.svg, x + 4, R.h - R.mb + 14, mots[k], 'end', { transform: 'rotate(-35 ' + (x + 4) + ' ' + (R.h - R.mb + 14) + ')', 'font-size': 12, fill: dans ? NOIR : GRIS });
      });
      c.querySelector('[data-p1]').textContent = fr(P[0], 3);
      c.querySelector('[data-m]').textContent = N.M + ' / 8';
      c.querySelector('[data-tir]').textContent = dernier;
    }
    tirer.addEventListener('click', function () {
      var P = probas(tp.v()), N = noyau(P, pp.v()), Q = P.slice(0, N.M), s = Q.reduce(function (a, b) { return a + b; }, 0), n = [];
      for (var i = 0; i < Q.length; i++) n.push(0);
      for (var t = 0; t < 20; t++) {
        var u = Math.random() * s, k = 0;
        while (k < Q.length - 1 && u > Q[k]) { u -= Q[k]; k++; }
        n[k]++;
      }
      dernier = 'Draw: ' + n.map(function (v, k2) { return v ? mots[k2] + ' × ' + v : ''; }).filter(Boolean).join(', ') + '.';
      update();
    });
    lien([tp.inp, pp.inp], function () { dernier = ''; update(); });
    update();
    caption(fig, 'The model assigns a raw score (logit) to each candidate token; the softmax function, applied to the logits divided by the temperature, turns them into probabilities (bars). The black dashes recall the probabilities at temperature 1. A low temperature concentrates the probability on the dominant token, a high temperature flattens the distribution. Top-p then keeps only the most likely tokens whose cumulative probabilities reach the threshold (in blue): the draw is made among them, after renormalisation. The logits are fictitious.');
  };

  /* ---- IA : coût mensuel d'un usage par API selon le volume de requêtes ---- */
  F['cout-api'] = function (fig) {
    var TARIFS = [[3, 15, ORANGE, 'standard model ($3 and $15)'], [0.5, 1.5, VERT, 'economy model ($0.5 and $1.5)']];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Cost of one request</div><div class="fi-petit" data-cr style="margin-top:4px"></div><div class="fi-petit" style="margin-top:8px">Monthly cost at the chosen volume</div><div class="fi-grand" data-cm style="font-size:24px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var te = curseur(c, 'Input tokens per request', 100, 6000, 1500, 100);
    var ts = curseur(c, 'Output tokens per request', 50, 3000, 400, 50);
    var nr = curseur(c, 'Requests per month', 100, 20000, 2000, 100);
    function cout(t, e, s) { return (e * t[0] + s * t[1]) / 1e6; }
    function update() {
      var e = te.v(), s = ts.v(), n = nr.v(); te.aff(e); ts.aff(s); nr.aff(n);
      vider(z);
      var c0 = cout(TARIFS[0], e, s), c1 = cout(TARIFS[1], e, s), xmax = 20000;
      var hi = Math.max(30, c0 * xmax * 1.08);
      var R = repere(z, { x: [0, xmax], y: [0, hi], xt: [0, 5000, 10000, 15000, 20000], yt: graduations(0, hi, 4), xf: function (v) { return v ? fr(v / 1000, 0) + ' k' : '0'; }, yf: function (v) { return fr(v, 0); }, xl: 'requests per month', yl: 'monthly cost ($)', label: 'Monthly API cost by number of requests', ml: 50 });
      R.svg.style.width = '100%';
      el('line', { x1: R.X(0), x2: R.X(xmax), y1: R.Y(20), y2: R.Y(20), stroke: BLEU, 'stroke-width': 2, 'stroke-dasharray': '7 4' }, R.g);
      txt(R.g, R.X(xmax * 0.55), R.Y(20) - 6, '$20 subscription', 'middle', { fill: BLEU, 'font-size': 12 });
      [c0, c1].forEach(function (cr, k) {
        el('path', { d: chemin([[0, 0], [xmax, cr * xmax]], R.X, R.Y), fill: 'none', stroke: TARIFS[k][2], 'stroke-width': 2.5 }, R.g);
        el('circle', { cx: R.X(n), cy: R.Y(cr * n), r: 5, fill: TARIFS[k][2] }, R.g);
      });
      var yS = Math.min(c0 * xmax, hi * 0.97), xS = yS < c0 * xmax ? yS / c0 : xmax;
      txt(R.g, R.X(xS) - 6, R.Y(yS) + 14, 'standard', 'end', { fill: ORANGE, 'font-size': 12 });
      txt(R.g, R.X(xmax) - 4, R.Y(c1 * xmax) - 8, 'economy', 'end', { fill: VERT, 'font-size': 12 });
      el('line', { x1: R.X(n), x2: R.X(n), y1: R.Y(0), y2: R.Y(hi), stroke: GRIS, 'stroke-dasharray': '4 4' }, R.g);
      c.querySelector('[data-cr]').innerHTML = TARIFS[0][3] + ': <b>' + fr(c0, 4) + ' USD</b><br>' + TARIFS[1][3] + ': <b>' + fr(c1, 4) + ' USD</b>';
      c.querySelector('[data-cm]').textContent = fr(c0 * n, 2) + ' USD / ' + fr(c1 * n, 2) + ' USD';
      var seuil = Math.ceil(20 / c0), sep = document.documentElement.lang === 'en' ? ',' : '\u00a0';
      var seuilTxt = String(seuil).replace(/\B(?=(\d{3})+(?!\d))/g, sep);
      c.querySelector('[data-st]').textContent = 'The standard model costs more than $20 a month beyond ' + seuilTxt + ' requests.';
    }
    lien([te.inp, ts.inp, nr.inp], update);
    update();
    caption(fig, 'The cost of a request through the API is the number of input tokens multiplied by the input rate plus the number of output tokens multiplied by the output rate, the rates being expressed in dollars per million tokens (indicative values from the course). The monthly cost grows in proportion to the number of requests (in orange for a standard model, in green for an economy model). The blue line recalls the price of a mid-tier subscription, which covers human use in the application and not automated calls: it only serves as an order of magnitude.');
  };

  /* ---- IA : mémoire nécessaire selon la taille du modèle et la quantification ---- */
  F['memoire-quantification'] = function (fig) {
    var BITS = [16, 8, 5, 4], CARTES = [8, 12, 16, 24, 48, 80];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Memory required at 16 bits</div><div class="fi-grand" data-a style="font-size:26px"></div><div class="fi-petit">at 4 bits</div><div class="fi-grand" data-b style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var nb = curseur(c, 'Model size (billions of parameters)', 1, 72, 8, 1);
    function memoire(N, b) { return N * b / 8; }
    function update() {
      var N = nb.v(); nb.aff(N);
      vider(z);
      var m16 = memoire(N, 16) * 1.2, hi = Math.max(10, m16 * 1.1);
      var R = repere(z, { x: [0.4, 4.6], y: [0, hi], xt: [], yt: graduations(0, hi, 4), yf: function (v) { return fr(v, 0); }, yl: 'GB', label: 'Memory required by precision of the weights', mb: 40 });
      R.svg.style.width = '100%';
      CARTES.forEach(function (v) {
        if (v > hi) return;
        el('line', { x1: R.X(0.4), x2: R.X(4.6), y1: R.Y(v), y2: R.Y(v), stroke: GRIS, 'stroke-dasharray': '5 4' }, R.g);
        txt(R.g, R.X(4.6) - 4, R.Y(v) - 4, v + ' GB of video memory', 'end', { 'font-size': 11 });
      });
      BITS.forEach(function (b, k) {
        var x = R.X(k + 1), w = (R.X(2) - R.X(1)) * 0.5, p = memoire(N, b), t = p * 1.2;
        el('rect', { x: x - w / 2, y: R.Y(p), width: w, height: R.Y(0) - R.Y(p), fill: BLEU, 'fill-opacity': 0.85 }, R.g);
        el('rect', { x: x - w / 2, y: R.Y(t), width: w, height: R.Y(p) - R.Y(t), fill: BLEU, 'fill-opacity': 0.3 }, R.g);
        txt(R.svg, x, R.h - R.mb + 18, b + ' bits', 'middle', { fill: NOIR });
        txt(R.g, x, R.Y(t) - 6, fr(t, 1), 'middle', { fill: NOIR, 'font-size': 12 });
      });
      var m4 = memoire(N, 4) * 1.2;
      c.querySelector('[data-a]').textContent = fr(m16, 1) + ' GB';
      c.querySelector('[data-b]').textContent = fr(m4, 1) + ' GB';
      var carte = CARTES.filter(function (v) { return v >= m4; })[0];
      c.querySelector('[data-st]').textContent = carte ? 'At 4 bits, the model fits in a card with ' + carte + ' GB.' : 'At 4 bits, the model exceeds 80 GB: several cards are needed, or the model must be spread over the system memory, at the cost of a major slowdown.';
    }
    lien([nb.inp], update);
    update();
    caption(fig, 'The weights of a model with N billion parameters coded on b bits take up N × b / 8 gigabytes (dark part of the bars); about 20 % is added here for the context and the runtime engine (light part), which gives orders of magnitude, not exact values. An 8-billion-parameter model thus requires nearly 20 GB at 16 bits but less than 5 GB at 4 bits: quantisation makes it fit in a consumer graphics card. The dashes indicate a few video memory capacities.');
  };

  /* ---- IA : recherche des passages par similarité cosinus (RAG) ---- */
  F['rag-cosinus'] = function (fig) {
    var PASSAGES = 'paid leave|time off in lieu|remote work|expense claims|business travel|health insurance|training|IT security'.split('|');
    var ANG = [20, 45, 80, 150, 175, 230, 280, 330], NORME = [0.95, 0.8, 0.9, 0.85, 0.95, 0.8, 0.9, 0.85];
    var QUESTIONS = ['How much leave do I have left?', 'Refund a train journey?', 'Work from home on Fridays?', 'What to do with a suspicious email?'];
    var QANG = [30, 165, 70, 325];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Passages kept, by decreasing cosine similarity</div><div class="fi-petit" data-l style="margin-top:6px"></div>');
    var q = choixListe(c, 'Question', QUESTIONS);
    var dq = curseur(c, 'Adjust the direction of the question (degrees)', -40, 40, 0, 1);
    var kk = curseur(c, 'Number k of passages passed to the model', 1, 4, 2, 1);
    function update() {
      var a = QANG[+q.value] + dq.v(), k = kk.v(); dq.aff(dq.v()); kk.aff(k);
      vider(z);
      var W = 460, H = 360, cx = W / 2, cy = H / 2, ray = 118;
      var svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Passages and question in a two-dimensional embedding space' }, z);
      svg.style.width = '100%';
      var R = { X: function (x) { return cx + ray * x; }, Y: function (y) { return cy - ray * y; }, g: svg };
      el('circle', { cx: cx, cy: cy, r: ray, fill: 'none', stroke: '#e3e5ea' }, svg);
      var rad = Math.PI / 180, qa = a * rad;
      var sims = ANG.map(function (t, i) { return { i: i, s: Math.cos(t * rad - qa) }; }).sort(function (u, v) { return v.s - u.s; });
      var garde = {}; sims.slice(0, k).forEach(function (o) { garde[o.i] = true; });
      ANG.forEach(function (t, i) {
        var x = NORME[i] * Math.cos(t * rad), y = NORME[i] * Math.sin(t * rad), col = garde[i] ? BLEU : GRIS;
        el('line', { x1: R.X(0), y1: R.Y(0), x2: R.X(x), y2: R.Y(y), stroke: col, 'stroke-width': garde[i] ? 2.5 : 1.5 }, R.g);
        el('circle', { cx: R.X(x), cy: R.Y(y), r: 5, fill: col }, R.g);
        var ex = 1.1 * Math.cos(t * rad), ey = 1.1 * Math.sin(t * rad);
        txt(R.g, R.X(ex), R.Y(ey) + 4, PASSAGES[i], ex > 0.2 ? 'start' : ex < -0.2 ? 'end' : 'middle', { fill: col, 'font-size': 12 });
      });
      var qx = Math.cos(qa), qy = Math.sin(qa);
      el('line', { x1: R.X(0), y1: R.Y(0), x2: R.X(qx), y2: R.Y(qy), stroke: ROUGE, 'stroke-width': 3 }, R.g);
      el('circle', { cx: R.X(qx), cy: R.Y(qy), r: 6, fill: ROUGE }, R.g);
      c.querySelector('[data-l]').innerHTML = sims.map(function (o, r) {
        return (r < k ? '<b>' : '') + (r + 1) + '. ' + PASSAGES[o.i] + ' : ' + fr(o.s, 2) + (r < k ? '</b>' : '');
      }).join('<br>');
    }
    lien([q, dq.inp, kk.inp], update);
    update();
    caption(fig, 'Each passage of the document (in grey) and the question (in red) are represented by a vector, their embedding. The cosine similarity between the question and a passage is the cosine of the angle between them: it equals 1 for two identical directions, 0 for two orthogonal directions, and does not depend on the length of the vectors. The system passes the k most similar passages (in blue) to the model. Real embeddings have hundreds of dimensions; the plane only serves to visualise the principle.');
  };

  /* ---- Data mining : k plus proches voisins, frontière de décision selon k ---- */
  F['knn-frontiere'] = function (fig) {
    var seed = 5, n = 80, nt = 400, A, T;
    function tirer() {
      var R = S.rng(seed), E = normales(seed + 1, 4 * (n + nt));
      function pt(k) { var c = R.u() < 0.5 ? 0 : 1, cx = c ? 0.62 : 0.38, cy = c ? 0.58 : 0.42; return { x: cx + 0.17 * E[2 * k], y: cy + 0.17 * E[2 * k + 1], c: c }; }
      A = []; T = [];
      for (var i = 0; i < n; i++) A.push(pt(i));
      for (i = 0; i < nt; i++) T.push(pt(n + i));
    }
    function pred(p, k, exclu) {
      var d = A.map(function (q, i) { return { d: i === exclu ? Infinity : (q.x - p.x) * (q.x - p.x) + (q.y - p.y) * (q.y - p.y), c: q.c }; });
      d.sort(function (a, b) { return a.d - b.d; });
      var s = 0; for (var j = 0; j < k; j++) s += d[j].c;
      return s * 2 > k ? 1 : 0;
    }
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Error on the 80 training points</div><div class="fi-grand" data-a style="font-size:26px"></div><div class="fi-petit">Error on 400 test points</div><div class="fi-grand" data-t style="font-size:26px"></div>');
    var kk = curseur(c, 'Number of neighbours k', 1, 39, 1, 2);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var k = kk.v(); kk.aff(k); vider(z);
      var R = repere(z, { x: [0, 1], y: [0, 1], xt: [0, 0.5, 1], yt: [0, 0.5, 1], xl: 'x₁', label: 'Training points and decision boundary of the k nearest neighbours' });
      R.svg.style.width = '100%';
      var m = 40, pas = 1 / m;
      for (var i = 0; i < m; i++) for (var j = 0; j < m; j++) {
        var cl = pred({ x: (i + 0.5) * pas, y: (j + 0.5) * pas }, k, -1);
        el('rect', { x: R.X(i * pas), y: R.Y((j + 1) * pas), width: R.X(pas) - R.X(0) + 0.5, height: R.Y(0) - R.Y(pas) + 0.5, fill: cl ? 'rgba(179,38,30,.10)' : 'rgba(36,72,199,.10)' }, R.g);
      }
      A.forEach(function (p) { el('circle', { cx: R.X(p.x), cy: R.Y(p.y), r: 4, fill: p.c ? ROUGE : BLEU }, R.g); });
      var ea = 0, et = 0;
      A.forEach(function (p) { if (pred(p, k, -1) !== p.c) ea++; });
      T.forEach(function (p) { if (pred(p, k, -1) !== p.c) et++; });
      c.querySelector('[data-a]').textContent = fr(100 * ea / n, 1) + '%';
      c.querySelector('[data-t]').textContent = fr(100 * et / nt, 1) + '%';
    }
    lien([kk.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); tirer(); update(); });
    tirer(); update();
    caption(fig, 'Two classes (in blue and red) overlap. Each point of the plane is coloured according to the majority class of its k nearest neighbours among the 80 training points. With k = 1, the boundary follows every point and the training error is zero, but the test error is high: this is overfitting. As k increases, the boundary becomes smoother; beyond a certain value, it becomes too rigid and the test error rises again.');
  };

  /* ---- Data mining : découpages successifs d'un arbre de décision ---- */
  F['arbre-decoupage'] = function (fig) {
    var seed = 8, n = 120, P;
    function tirer() {
      var R = S.rng(seed); P = [];
      for (var i = 0; i < n; i++) {
        var x = R.u(), y = R.u(), p = (x > 0.55 && y > 0.35) || (x < 0.3 && y > 0.7) ? 0.85 : 0.15;
        P.push({ x: x, y: y, c: R.u() < p ? 1 : 0 });
      }
    }
    function gini(pts) { if (!pts.length) return 0; var p = pts.reduce(function (s, q) { return s + q.c; }, 0) / pts.length; return 2 * p * (1 - p); }
    function decouper(pts, prof, maxi, boite, out) {
      var p1 = pts.reduce(function (s, q) { return s + q.c; }, 0) / Math.max(1, pts.length);
      if (prof === maxi || pts.length < 6 || gini(pts) === 0) { out.push({ b: boite, c: p1 > 0.5 ? 1 : 0, n: pts.length }); return; }
      var best = null;
      ['x', 'y'].forEach(function (v) {
        var vals = pts.map(function (q) { return q[v]; }).sort(function (a, b) { return a - b; });
        for (var i = 1; i < vals.length; i++) {
          var s = (vals[i - 1] + vals[i]) / 2, g = pts.filter(function (q) { return q[v] <= s; }), d = pts.filter(function (q) { return q[v] > s; });
          if (g.length < 3 || d.length < 3) continue;
          var imp = (g.length * gini(g) + d.length * gini(d)) / pts.length;
          if (!best || imp < best.imp) best = { v: v, s: s, g: g, d: d, imp: imp };
        }
      });
      if (!best || best.imp >= gini(pts) - 1e-9) { out.push({ b: boite, c: p1 > 0.5 ? 1 : 0, n: pts.length }); return; }
      var bg = boite.slice(), bd = boite.slice();
      if (best.v === 'x') { bg[1] = best.s; bd[0] = best.s; } else { bg[3] = best.s; bd[2] = best.s; }
      out.push({ trait: best.v, s: best.s, b: boite });
      decouper(best.g, prof + 1, maxi, bg, out); decouper(best.d, prof + 1, maxi, bd, out);
    }
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Number of leaves</div><div class="fi-grand" data-f style="font-size:26px"></div><div class="fi-petit">Error on the training data</div><div class="fi-grand" data-e style="font-size:26px"></div>');
    var pp = curseur(c, 'Maximum depth of the tree', 0, 6, 2, 1);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var d = pp.v(); pp.aff(d); vider(z);
      var R = repere(z, { x: [0, 1], y: [0, 1], xt: [0, 0.5, 1], yt: [0, 0.5, 1], xl: 'x₁', label: 'Splits of a decision tree' });
      R.svg.style.width = '100%';
      var out = []; decouper(P, 0, d, [0, 1, 0, 1], out);
      var feuilles = out.filter(function (o) { return o.trait === undefined; }), err = 0;
      feuilles.forEach(function (f) {
        el('rect', { x: R.X(f.b[0]), y: R.Y(f.b[3]), width: R.X(f.b[1]) - R.X(f.b[0]), height: R.Y(f.b[2]) - R.Y(f.b[3]), fill: f.c ? 'rgba(179,38,30,.10)' : 'rgba(36,72,199,.10)' }, R.g);
      });
      out.forEach(function (o) {
        if (o.trait === 'x') el('line', { x1: R.X(o.s), x2: R.X(o.s), y1: R.Y(o.b[2]), y2: R.Y(o.b[3]), stroke: NOIR, 'stroke-width': 1.5 }, R.g);
        if (o.trait === 'y') el('line', { x1: R.X(o.b[0]), x2: R.X(o.b[1]), y1: R.Y(o.s), y2: R.Y(o.s), stroke: NOIR, 'stroke-width': 1.5 }, R.g);
      });
      P.forEach(function (p) {
        var f = feuilles.filter(function (f) { return p.x >= f.b[0] && p.x <= f.b[1] && p.y >= f.b[2] && p.y <= f.b[3]; })[0];
        if (f && f.c !== p.c) err++;
        el('circle', { cx: R.X(p.x), cy: R.Y(p.y), r: 3.5, fill: p.c ? ROUGE : BLEU }, R.g);
      });
      c.querySelector('[data-f]').textContent = feuilles.length;
      c.querySelector('[data-e]').textContent = fr(100 * err / n, 1) + '%';
    }
    lien([pp.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); tirer(); update(); });
    tirer(); update();
    caption(fig, 'At each node, the tree chooses the variable and the threshold that most reduce the Gini index of the two child nodes; each split is a black line parallel to an axis. The coloured regions are the leaves, which predict their majority class. The deeper the tree, the lower the training error, until isolated points are singled out: a new sample then gives a very different tree, which illustrates the instability of trees.');
  };

  /* ---- Data mining : marge d'un hyperplan séparateur ---- */
  F['svm-marge'] = function (fig) {
    var P = [[0.18, 0.30, 0], [0.25, 0.55, 0], [0.32, 0.20, 0], [0.40, 0.42, 0], [0.12, 0.62, 0], [0.48, 0.18, 0], [0.30, 0.70, 0],
             [0.62, 0.78, 1], [0.70, 0.55, 1], [0.82, 0.70, 1], [0.58, 0.62, 1], [0.88, 0.40, 1], [0.75, 0.88, 1], [0.66, 0.40, 1]];
    function marge(t) {
      var u = [Math.cos(t), Math.sin(t)], p0 = [], p1 = [];
      P.forEach(function (p) { (p[2] ? p1 : p0).push(p[0] * u[0] + p[1] * u[1]); });
      var a = Math.max.apply(null, p0), b = Math.min.apply(null, p1);
      return { u: u, m: (b - a) / 2, s: (a + b) / 2, a: a, b: b };
    }
    var best = 0, bm = -1;
    for (var k = 0; k <= 3600; k++) { var t = -Math.PI / 2 + Math.PI * k / 3600, r = marge(t); if (r.m > bm) { bm = r.m; best = t; } }
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Half-margin of the chosen line</div><div class="fi-grand" data-m style="font-size:26px"></div><div class="fi-petit">Maximum half-margin (SVM)</div><div class="fi-grand" style="font-size:26px">' + fr(bm, 3) + '</div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var an = curseur(c, 'Orientation of the line (degrees)', -80, 80, -10, 1);
    var opt = bouton(c, 'Show the maximum-margin line →');
    function update() {
      var t = an.v() * Math.PI / 180; an.aff(an.v()); vider(z);
      var r = marge(t), u = r.u;
      var R = repere(z, { x: [0, 1], y: [0, 1], xt: [0, 0.5, 1], yt: [0, 0.5, 1], xl: 'x₁', label: 'Separating line and margin' });
      R.svg.style.width = '100%';
      function droite(s, st, w, dash) {
        var pts = [], v = [-u[1], u[0]];
        pts.push([s * u[0] - 2 * v[0], s * u[1] - 2 * v[1]]); pts.push([s * u[0] + 2 * v[0], s * u[1] + 2 * v[1]]);
        el('path', { d: chemin(pts, R.X, R.Y), stroke: st, 'stroke-width': w, fill: 'none', 'stroke-dasharray': dash || '' }, R.g);
      }
      if (r.m > 0) { droite(r.a, GRIS, 1.5, '5 4'); droite(r.b, GRIS, 1.5, '5 4'); }
      droite(r.s, r.m > 0 ? NOIR : ROUGE, 2.5);
      P.forEach(function (p) {
        var proj = p[0] * u[0] + p[1] * u[1], sv = r.m > 0 && Math.min(Math.abs(proj - r.a), Math.abs(proj - r.b)) < 1e-9;
        el('circle', { cx: R.X(p[0]), cy: R.Y(p[1]), r: sv ? 7 : 5, fill: p[2] ? ROUGE : BLEU, stroke: sv ? NOIR : 'none', 'stroke-width': 2 }, R.g);
      });
      c.querySelector('[data-m]').textContent = r.m > 0 ? fr(r.m, 3) : 'none';
      c.querySelector('[data-st]').textContent = r.m <= 0 ? 'No line with this orientation separates the two classes.' : Math.abs(r.m - bm) < 0.002 ? 'This is the maximum-margin line: it depends only on the circled points, the support vectors.' : 'The circled points, closest to the line, set the margin.';
    }
    lien([an.inp], update);
    opt.addEventListener('click', function () { an.inp.value = Math.round(best * 180 / Math.PI); update(); });
    update();
    caption(fig, 'For a given orientation, the separating line (in black) is placed equidistant from the two classes; the dashed lines pass through the closest points, and the gap between them is the margin. The SVM chooses the orientation that maximises this margin. Only the circled points, the support vectors, determine the solution: moving another point without crossing the dashed lines does not change it.');
  };

  /* ---- Data mining : un neurone et sa fonction d'activation ---- */
  F['neurone'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Network output at x = 0</div><div class="fi-grand" data-s style="font-size:26px"></div>');
    var act = choixListe(c, 'Activation function', ['sigmoid', 'ReLU', 'hyperbolic tangent']);
    var w1 = curseur(c, 'Weight of neuron 1', -6, 6, 4, 0.5), b1 = curseur(c, 'Bias of neuron 1', -6, 6, 2, 0.5);
    var w2 = curseur(c, 'Weight of neuron 2', -6, 6, 4, 0.5), b2 = curseur(c, 'Bias of neuron 2', -6, 6, -2, 0.5);
    var sg = curseur(c, 'Sign of neuron 2 in the output', -1, 1, -1, 2);
    function f(a, x) { return a === 0 ? 1 / (1 + Math.exp(-x)) : a === 1 ? Math.max(0, x) : Math.tanh(x); }
    function update() {
      var a = +act.value, W1 = w1.v(), B1 = b1.v(), W2 = w2.v(), B2 = b2.v(), sgn = sg.v();
      w1.aff(fr(W1, 1)); b1.aff(fr(B1, 1)); w2.aff(fr(W2, 1)); b2.aff(fr(B2, 1)); sg.aff(sgn > 0 ? '+' : '−');
      vider(z);
      var lo = a === 1 ? -3 : -2, hi = a === 1 ? 6 : 2;
      var R = repere(z, { x: [-2, 2], y: [lo, hi], xt: [-2, -1, 0, 1, 2], yt: graduations(lo, hi, 4), xl: 'x', label: 'Outputs of the two neurons and of the network' });
      R.svg.style.width = '100%';
      var p1 = [], p2 = [], p3 = [];
      for (var k = 0; k <= 200; k++) {
        var x = -2 + 4 * k / 200, h1 = f(a, W1 * x + B1), h2 = f(a, W2 * x + B2);
        p1.push([x, h1]); p2.push([x, h2]); p3.push([x, Math.max(lo - 1, Math.min(hi + 1, h1 + sgn * h2))]);
      }
      el('path', { d: chemin(p1, R.X, R.Y), fill: 'none', stroke: BLEU, 'stroke-width': 1.5, 'stroke-dasharray': '5 4' }, R.g);
      el('path', { d: chemin(p2, R.X, R.Y), fill: 'none', stroke: VERT, 'stroke-width': 1.5, 'stroke-dasharray': '5 4' }, R.g);
      el('path', { d: chemin(p3, R.X, R.Y), fill: 'none', stroke: ORANGE, 'stroke-width': 3 }, R.g);
      c.querySelector('[data-s]').textContent = fr(f(a, B1) + sgn * f(a, B2), 3);
    }
    lien([act, w1.inp, b1.inp, w2.inp, b2.inp, sg.inp], update);
    update();
    caption(fig, 'Each neuron computes φ(wx + b): the weight sets the slope of the transition, the bias its position. The outputs of the two neurons (in dashed blue and green) are combined into one output (in orange). With the sigmoid and a negative sign, the difference of two shifted steps forms a “bump”: by adding enough bumps, a network with one hidden layer can approximate any continuous function.');
  };

  /* ---- Data mining : écart à l'indépendance dans un tableau de contingence ---- */
  F['afc-ecart'] = function (fig) {
    var LIG = ['Paris', 'Provinces'], COL = ['Train', 'Car', 'Plane'];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Chi-square statistic</div><div class="fi-grand" data-k style="font-size:26px"></div><div class="fi-petit">Total inertia Φ² = χ²/n</div><div class="fi-grand" data-p style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var s = [curseur(c, 'Paris, train', 0, 200, 120, 5), curseur(c, 'Paris, car', 0, 200, 40, 5), curseur(c, 'Paris, plane', 0, 200, 40, 5),
             curseur(c, 'Provinces, train', 0, 200, 60, 5), curseur(c, 'Provinces, car', 0, 200, 110, 5), curseur(c, 'Provinces, plane', 0, 200, 30, 5)];
    function update() {
      var N = s.map(function (q) { q.aff(q.v()); return q.v(); }), n = N.reduce(function (a, b) { return a + b; }, 0) || 1;
      var L = [N[0] + N[1] + N[2], N[3] + N[4] + N[5]], C = [N[0] + N[3], N[1] + N[4], N[2] + N[5]], chi = 0, tab = '';
      vider(z);
      var W = 460, H = 300, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Row profiles compared with the average profile' }, z);
      svg.style.width = '100%';
      var cols = [BLEU, ORANGE, VERT], larg = 340, x0 = 100;
      [['Paris', L[0], N.slice(0, 3)], ['Provinces', L[1], N.slice(3)], ['Average profile', n, C]].forEach(function (r, i) {
        var y = 40 + 80 * i, cum = 0;
        txt(svg, x0 - 10, y + 22, r[0], 'end', { fill: NOIR, 'font-size': 13 });
        r[2].forEach(function (v, j) {
          var w = r[1] ? larg * v / r[1] : 0;
          el('rect', { x: x0 + cum, y: y, width: w, height: 34, fill: cols[j], opacity: i === 2 ? 0.45 : 0.85 }, svg);
          if (w > 40) txt(svg, x0 + cum + w / 2, y + 22, fr(100 * v / r[1], 0) + '%', 'middle', { fill: '#fff', 'font-size': 12 });
          cum += w;
        });
      });
      COL.forEach(function (m, j) { el('rect', { x: x0 + 110 * j, y: 270, width: 12, height: 12, fill: cols[j] }, svg); txt(svg, x0 + 110 * j + 18, 281, m, 'start', { fill: NOIR }); });
      for (var i = 0; i < 2; i++) for (var j = 0; j < 3; j++) { var e = L[i] * C[j] / n; if (e > 0) chi += Math.pow(N[3 * i + j] - e, 2) / e; }
      c.querySelector('[data-k]').textContent = fr(chi, 1);
      c.querySelector('[data-p]').textContent = fr(chi / n, 3);
      c.querySelector('[data-st]').textContent = 'Test threshold at the 5% level (2 degrees of freedom): 5.99. ' + (chi > 5.99 ? 'Independence is rejected.' : 'Independence is not rejected.');
    }
    lien(s.map(function (q) { return q.inp; }), update);
    update();
    caption(fig, 'The sliders set the counts of a contingency table crossing the region of residence and the mode of transport. Each bar is a row profile: the distribution of modes of transport in a region. Under independence, all row profiles are equal to the average profile. The chi-square statistic measures the gap between the profiles, and the total inertia Φ² = χ²/n, which CA decomposes along its axes, is its version divided by the sample size.');
  };

  /* ---- Data mining : du questionnaire au tableau disjonctif complet et au tableau de Burt ---- */
  F['acm-disjonctif'] = function (fig) {
    var Q = [['Sex', ['F', 'H']], ['Age', ['young', 'old']], ['Transport', ['train', 'car', 'bike']]];
    var IND = [[0, 0, 2], [1, 0, 1], [0, 1, 0], [1, 1, 1], [0, 0, 0], [1, 1, 1]];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit" data-st></div>');
    var sel = Q.map(function (q) { return choixListe(c, 'Individual 6, ' + q[0].toLowerCase(), q[1]); });
    sel.forEach(function (s, k) { s.value = IND[5][k]; });
    function update() {
      IND[5] = sel.map(function (s) { return +s.value; });
      vider(z);
      var mods = []; Q.forEach(function (q, k) { q[1].forEach(function (m, j) { mods.push({ q: k, j: j, lab: m }); }); });
      var Z = IND.map(function (r) { return mods.map(function (m) { return r[m.q] === m.j ? 1 : 0; }); });
      var h = '<table class="fi-table" style="font-size:13px;border-collapse:collapse;margin-bottom:12px"><tr><th></th>' + mods.map(function (m) { return '<th style="padding:2px 6px">' + m.lab + '</th>'; }).join('') + '</tr>';
      Z.forEach(function (r, i) { h += '<tr><th style="padding:2px 6px;text-align:left">' + (i + 1) + '</th>' + r.map(function (v) { return '<td style="padding:2px 6px;text-align:center;' + (i === 5 ? 'color:#2448c7;font-weight:600' : '') + '">' + v + '</td>'; }).join('') + '</tr>'; });
      h += '<tr><th style="padding:2px 6px;text-align:left">Total</th>' + mods.map(function (m, j) { return '<td style="padding:2px 6px;text-align:center;font-weight:600">' + Z.reduce(function (s, r) { return s + r[j]; }, 0) + '</td>'; }).join('') + '</tr></table>';
      var B = mods.map(function (a, i) { return mods.map(function (b, j) { return Z.reduce(function (s, r) { return s + r[i] * r[j]; }, 0); }); });
      h += '<div class="fi-petit" style="margin-bottom:4px">Burt table</div><table class="fi-table" style="font-size:13px;border-collapse:collapse"><tr><th></th>' + mods.map(function (m) { return '<th style="padding:2px 6px">' + m.lab + '</th>'; }).join('') + '</tr>';
      B.forEach(function (r, i) { h += '<tr><th style="padding:2px 6px;text-align:left">' + mods[i].lab + '</th>' + r.map(function (v, j) { var diag = mods[i].q === mods[j].q; return '<td style="padding:2px 6px;text-align:center;' + (diag ? 'background:#f3f4f7' : '') + '">' + v + '</td>'; }).join('') + '</tr>'; });
      h += '</table>';
      var d = document.createElement('div'); d.innerHTML = h; z.appendChild(d);
      c.querySelector('[data-st]').textContent = 'Each row of the disjunctive table contains exactly three 1s, one per question. The grey blocks of the Burt table, on the diagonal, are diagonal: they give the counts of each category.';
    }
    sel.forEach(function (s) { s.addEventListener('change', update); });
    update();
    caption(fig, 'Six individuals answer three questions. The complete disjunctive table devotes one column to each category and puts a 1 in the column of the chosen answer. The Burt table crosses all the categories: it puts side by side all the contingency tables of the questions taken two by two. Changing the answers of individual 6 updates both tables; MCA is the CA of either one.');
  };

  /* ---- Économétrie appliquée : tendances parallèles et doubles différences ---- */
  F['tendances-paralleles'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Difference-in-differences estimate</div><div class="fi-grand" data-d style="font-size:26px"></div><div class="fi-petit">True effect</div><div class="fi-grand" data-v style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var ef = curseur(c, 'Effect of the policy', -2, 4, 2, 0.5);
    var dv = curseur(c, 'Annual slope gap of the treated group, excluding the policy', -1, 1, 0, 0.1);
    function update() {
      var e = ef.v(), d = dv.v(); ef.aff(fr(e, 1)); dv.aff(fr(d, 1)); vider(z);
      var an = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023], t0 = 2020;
      var temoin = an.map(function (a) { return 10 + 0.5 * (a - 2016); });
      var cf = an.map(function (a) { return 13 + (0.5 + d) * (a - 2016); });
      var traite = an.map(function (a, i) { return cf[i] + (a >= t0 ? e : 0); });
      var ys = temoin.concat(traite, cf), lo = Math.floor(Math.min.apply(null, ys)) - 1, hi = Math.ceil(Math.max.apply(null, ys)) + 1;
      var R = repere(z, { x: [2015.5, 2023.5], y: [lo, hi], xt: an, yt: graduations(lo, hi, 5), xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 0); }, xl: 'year', label: 'Evolution of the treated group and of the control group' });
      R.svg.style.width = '100%';
      el('line', { x1: R.X(t0 - 0.5), x2: R.X(t0 - 0.5), y1: R.Y(lo), y2: R.Y(hi), stroke: GRIS, 'stroke-dasharray': '4 4' }, R.g);
      var par = an.map(function (a, i) { return [a, temoin[i] + 3]; });
      el('path', { d: chemin(par.filter(function (p) { return p[0] >= t0 - 1; }), R.X, R.Y), fill: 'none', stroke: GRIS, 'stroke-width': 1.5, 'stroke-dasharray': '6 4' }, R.g);
      el('path', { d: chemin(an.map(function (a, i) { return [a, cf[i]]; }).filter(function (p) { return p[0] >= t0 - 1; }), R.X, R.Y), fill: 'none', stroke: ROUGE, 'stroke-width': 1.5, 'stroke-dasharray': '2 4' }, R.g);
      [[temoin, BLEU], [traite, ROUGE]].forEach(function (s) {
        var pts = an.map(function (a, i) { return [a, s[0][i]]; });
        el('path', { d: chemin(pts, R.X, R.Y), fill: 'none', stroke: s[1], 'stroke-width': 2.5 }, R.g);
        pts.forEach(function (p) { el('circle', { cx: R.X(p[0]), cy: R.Y(p[1]), r: 3.5, fill: s[1] }, R.g); });
      });
      function moy(v, apres) { var s = 0, k = 0; an.forEach(function (a, i) { if ((a >= t0) === apres) { s += v[i]; k++; } }); return s / k; }
      var dd = (moy(traite, true) - moy(traite, false)) - (moy(temoin, true) - moy(temoin, false));
      c.querySelector('[data-d]').textContent = fr(dd, 2);
      c.querySelector('[data-v]').textContent = fr(e, 2);
      c.querySelector('[data-st]').textContent = Math.abs(d) < 1e-9 ? 'Parallel trends: difference-in-differences recovers the effect.' : 'Trends are not parallel before 2020: the bias is ' + fr(dd - e, 2) + '.';
    }
    lien([ef.inp, dv.inp], update);
    update();
    caption(fig, 'The control group (in blue) and the treated group (in red) are observed from 2016 to 2023; the policy applies to the treated group from 2020. The red dots show what the treated group would have been without the policy, the grey dashes the evolution assumed by difference-in-differences, parallel to that of the control group. If trends diverge before 2020, the slope gap continues and difference-in-differences wrongly attributes it to the policy: this is what the pre-reform coefficients of an event study reveal.');
  };

  /* ---- Économétrie appliquée : régression sur discontinuité et fenêtre ---- */
  F['rdd-fenetre'] = function (fig) {
    var seed = 2, n = 400, X, Y;
    function tirer() {
      var R = S.rng(seed), E = normales(seed + 1, n); X = []; Y = [];
      for (var i = 0; i < n; i++) { var x = -6 + 12 * R.u(); X.push(x); Y.push(6 + 0.3 * x + 0.02 * x * x * x + (x >= 0 ? 1 : 0) + 1.2 * E[i]); }
    }
    function droite(xs, ys, ws) {
      var sw = 0, sx = 0, sy = 0, sxx = 0, sxy = 0;
      xs.forEach(function (x, i) { var w = ws[i]; sw += w; sx += w * x; sy += w * ys[i]; sxx += w * x * x; sxy += w * x * ys[i]; });
      var b = (sw * sxy - sx * sy) / (sw * sxx - sx * sx); return { a: (sy - b * sx) / sw, b: b };
    }
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Estimated effect at the threshold</div><div class="fi-grand" data-e style="font-size:26px"></div><div class="fi-petit">True effect: 1 · observations used</div><div class="fi-grand" data-n style="font-size:26px"></div>');
    var hh = curseur(c, 'Bandwidth h (points on either side of the threshold)', 0.5, 6, 2, 0.5);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var h = hh.v(); hh.aff(fr(h, 1)); vider(z);
      var R = repere(z, { x: [-6, 6], y: [-2, 14], xt: [-6, -3, 0, 3, 6], yt: [0, 4, 8, 12], xf: function (v) { return fr(v + 10, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'exam mark', label: 'Regression discontinuity' });
      R.svg.style.width = '100%';
      el('rect', { x: R.X(-h), y: R.Y(14), width: R.X(h) - R.X(-h), height: R.Y(-2) - R.Y(14), fill: 'rgba(36,72,199,.06)' }, R.g);
      el('line', { x1: R.X(0), x2: R.X(0), y1: R.Y(-2), y2: R.Y(14), stroke: GRIS, 'stroke-dasharray': '4 4' }, R.g);
      X.forEach(function (x, i) { el('circle', { cx: R.X(x), cy: R.Y(Y[i]), r: 2.5, fill: Math.abs(x) < h ? (x >= 0 ? ROUGE : BLEU) : '#c9ccd4' }, R.g); });
      var res = [-1, 1].map(function (cote) {
        var xs = [], ys = [], ws = [];
        X.forEach(function (x, i) { if (Math.abs(x) < h && (cote > 0 ? x >= 0 : x < 0)) { xs.push(x); ys.push(Y[i]); ws.push(1 - Math.abs(x) / h); } });
        var d = xs.length > 2 ? droite(xs, ys, ws) : { a: NaN, b: 0 };
        if (isFinite(d.a)) el('path', { d: chemin([[0, d.a], [cote * h, d.a + d.b * cote * h]], R.X, R.Y), stroke: cote > 0 ? ROUGE : BLEU, 'stroke-width': 3, fill: 'none' }, R.g);
        return { a: d.a, n: xs.length };
      });
      var vrai = []; for (var k = -60; k <= 60; k++) { var x = k / 10; vrai.push([x, 6 + 0.3 * x + 0.02 * x * x * x + (x >= 0 ? 1 : 0)]); }
      el('path', { d: chemin(vrai.filter(function (p) { return p[0] < 0; }), R.X, R.Y), stroke: NOIR, 'stroke-width': 1, fill: 'none', 'stroke-dasharray': '3 3' }, R.g);
      el('path', { d: chemin(vrai.filter(function (p) { return p[0] >= 0; }), R.X, R.Y), stroke: NOIR, 'stroke-width': 1, fill: 'none', 'stroke-dasharray': '3 3' }, R.g);
      c.querySelector('[data-e]').textContent = isFinite(res[1].a - res[0].a) ? fr(res[1].a - res[0].a, 2) : '—';
      c.querySelector('[data-n]').textContent = res[0].n + res[1].n;
    }
    lien([hh.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); tirer(); update(); });
    tirer(); update();
    caption(fig, 'Pupils whose mark reaches 10 receive a grant, which raises their mark the following year by one point. The relationship between the two marks (in dashed black) is not linear. A line is fitted on each side of the threshold, on the observations of the bandwidth only (in colour), giving more weight to the closest ones; the estimated effect is the gap between the two lines at the threshold. A narrow bandwidth gives an unbiased but variable estimate; a wide bandwidth, a precise estimate biased by the curvature.');
  };

  /* ---- Économétrie : biais des MCO sous endogénéité et variables instrumentales ---- */
  F['vi-biais'] = function (fig) {
    var seed = 4, n = 200, b = 1;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Least squares slope</div><div class="fi-grand" data-m style="font-size:26px"></div><div class="fi-petit">Instrumental variables slope</div><div class="fi-grand" data-v style="font-size:26px"></div><div class="fi-petit">True slope: 1</div>');
    var rho = curseur(c, 'Correlation between X and the disturbance', -0.8, 0.8, 0.5, 0.1);
    var force = curseur(c, 'Strength of the instrument (correlation between Z and X)', 0.05, 0.9, 0.6, 0.05);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var r = rho.v(), f = force.v(); rho.aff(fr(r, 1)); force.aff(fr(f, 2)); vider(z);
      var E = normales(seed, 3 * n), x = [], y = [], zz = [];
      for (var i = 0; i < n; i++) {
        var zi = E[i], u = E[n + i], v = E[2 * n + i];
        var xi = f * zi + Math.sqrt(1 - f * f) * (r * u + Math.sqrt(1 - r * r) * v);
        zz.push(zi); x.push(xi); y.push(b * xi + u);
      }
      var mx = moyenne(x), my = moyenne(y), mz = moyenne(zz), sxy = 0, sxx = 0, szy = 0, szx = 0;
      for (i = 0; i < n; i++) { sxy += (x[i] - mx) * (y[i] - my); sxx += (x[i] - mx) * (x[i] - mx); szy += (zz[i] - mz) * (y[i] - my); szx += (zz[i] - mz) * (x[i] - mx); }
      var bm = sxy / sxx, bv = szy / szx;
      var R = repere(z, { x: [-3.5, 3.5], y: [-5, 5], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [-4, -2, 0, 2, 4], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'X', label: 'Scatter plot, true line, OLS line and instrumental variables line' });
      R.svg.style.width = '100%';
      x.forEach(function (xi, i) { el('circle', { cx: R.X(xi), cy: R.Y(y[i]), r: 2.5, fill: '#c9ccd4' }, R.g); });
      [[b, my - b * mx, NOIR, '5 4'], [bm, my - bm * mx, ROUGE, ''], [bv, my - bv * mx, BLEU, '']].forEach(function (d) {
        el('path', { d: chemin([[-3.5, d[1] - 3.5 * d[0]], [3.5, d[1] + 3.5 * d[0]]], R.X, R.Y), stroke: d[2], 'stroke-width': 2.5, fill: 'none', 'stroke-dasharray': d[3] }, R.g);
      });
      c.querySelector('[data-m]').textContent = fr(bm, 3);
      c.querySelector('[data-v]').textContent = isFinite(bv) && Math.abs(bv) < 100 ? fr(bv, 3) : '—';
    }
    lien([rho.inp, force.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, '200 observations of Y = X + u are simulated, where X is correlated with the disturbance u. The least squares line (in red) moves away from the true line (in dashed black) all the more as this correlation is strong, whatever the sample size. The instrument Z, correlated with X but not with u, gives the instrumental variables slope (in blue), <b>Cov</b>(Z, Y)/<b>Cov</b>(Z, X), close to the true one. With a weak instrument, this slope becomes very unstable from one sample to another.');
  };

  /* ---- Économétrie : convergence de l'estimateur des MCO ---- */
  F['mco-convergence'] = function (fig) {
    var seed = 6, M = 400;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Standard deviation of the 400 slope estimates</div><div class="fi-grand" data-s style="font-size:26px"></div><div class="fi-petit">Theoretical standard deviation σ/(σₓ√n)</div><div class="fi-grand" data-t style="font-size:26px"></div>');
    var nn = curseur(c, 'Sample size n', 10, 1000, 20, 10);
    var loi = choixListe(c, 'Distribution of the disturbances', ['normale', 'uniforme', 'centred exponential']);
    var nouveau = bouton(c, 'New simulations →');
    function update() {
      var n = nn.v(), L = +loi.value; nn.aff(n); vider(z);
      var R0 = S.rng(seed), est = [];
      for (var m = 0; m < M; m++) {
        var sx = 0, sy = 0, sxx = 0, sxy = 0;
        for (var i = 0; i < n; i++) {
          var x = R0.normal(), u = L === 0 ? R0.normal() : L === 1 ? Math.sqrt(12) * (R0.u() - 0.5) : -Math.log(1 - R0.u()) - 1, y = 2 + x + u;
          sx += x; sy += y; sxx += x * x; sxy += x * y;
        }
        est.push((n * sxy - sx * sy) / (n * sxx - sx * sx));
      }
      var sd = 1 / Math.sqrt(n), hi = Math.max(2, Math.ceil(1.25 * phi(0) / sd)), pts = [];
      var R = repere(z, { x: [0, 2], y: [0, hi], xt: [0, 0.5, 1, 1.5, 2], yt: graduations(0, hi, 4), xf: function (v) { return fr(v, 1); }, yf: function (v) { return fr(v, 0); }, xl: 'estimated slope', label: 'Distribution of the 400 slope estimates' });
      R.svg.style.width = '100%';
      histogramme(R.g, R.X, R.Y, est, 0, 2, n > 200 ? 0.01 : 0.04, 'rgba(36,72,199,.55)');
      for (var k = 0; k <= 400; k++) { var v = k / 200; pts.push([v, phi((v - 1) / sd) / sd]); }
      el('path', { d: chemin(pts, R.X, R.Y), fill: 'none', stroke: ROUGE, 'stroke-width': 2 }, R.g);
      el('line', { x1: R.X(1), x2: R.X(1), y1: R.Y(0), y2: R.Y(hi), stroke: NOIR, 'stroke-dasharray': '4 4' }, R.g);
      c.querySelector('[data-s]').textContent = fr(Math.sqrt(varEmp(est)), 3);
      c.querySelector('[data-t]').textContent = fr(sd, 3);
    }
    lien([nn.inp, loi], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'The slope of the model Y = 2 + X + u is estimated 400 times on samples of size n. The histogram tightens around the true slope, 1, at the rate 1/√n: the estimator is consistent. It also gets closer to the normal distribution (red curve) whatever the distribution of the disturbances, even asymmetric: this is what the central limit theorem guarantees, which justifies asymptotic tests.');
  };

  /* ---- Économétrie, chapitre 1 : une matrice 2 × 2 transforme le carré unité ---- */
  F['matrice-aire'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Determinant ad − bc</div><div class="fi-grand" data-d style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var A = [curseur(c, 'a', -2, 2, 1.5, 0.1), curseur(c, 'b', -2, 2, 0.5, 0.1), curseur(c, 'c', -2, 2, 0.3, 0.1), curseur(c, 'd', -2, 2, 1, 0.1)];
    function update() {
      var a = A[0].v(), b = A[1].v(), cc = A[2].v(), d = A[3].v(); A.forEach(function (q) { q.aff(fr(q.v(), 1)); }); vider(z);
      var R = repere(z, { x: [-3, 3], y: [-3, 3], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [-3, -2, -1, 0, 1, 2, 3], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, label: 'Image of the unit square under the matrix' });
      R.svg.style.width = '100%';
      el('line', { x1: R.X(-3), x2: R.X(3), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
      el('line', { x1: R.X(0), x2: R.X(0), y1: R.Y(-3), y2: R.Y(3), stroke: '#c9ccd4' }, R.g);
      el('path', { d: chemin([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], R.X, R.Y), fill: 'rgba(138,143,155,.12)', stroke: GRIS, 'stroke-dasharray': '4 4' }, R.g);
      var det = a * d - b * cc;
      el('path', { d: chemin([[0, 0], [a, cc], [a + b, cc + d], [b, d], [0, 0]], R.X, R.Y), fill: det >= 0 ? 'rgba(36,72,199,.18)' : 'rgba(179,38,30,.18)', stroke: det >= 0 ? BLEU : ROUGE, 'stroke-width': 2 }, R.g);
      el('line', { x1: R.X(0), y1: R.Y(0), x2: R.X(a), y2: R.Y(cc), stroke: BLEU, 'stroke-width': 3 }, R.g);
      el('line', { x1: R.X(0), y1: R.Y(0), x2: R.X(b), y2: R.Y(d), stroke: ORANGE, 'stroke-width': 3 }, R.g);
      var tr = a + d, disc = tr * tr - 4 * det;
      if (disc >= 0) {
        [(tr + Math.sqrt(disc)) / 2, (tr - Math.sqrt(disc)) / 2].forEach(function (l) {
          var vx = Math.abs(b) > 1e-9 ? b : (Math.abs(l - a) > 1e-9 ? 0 : 1), vy = Math.abs(b) > 1e-9 ? l - a : (Math.abs(l - a) > 1e-9 ? 1 : 0);
          if (Math.abs(b) <= 1e-9 && Math.abs(cc) > 1e-9 && Math.abs(l - d) <= 1e-9) { vx = l - d; vy = cc; }
          var nv = Math.sqrt(vx * vx + vy * vy) || 1;
          el('path', { d: chemin([[-4 * vx / nv, -4 * vy / nv], [4 * vx / nv, 4 * vy / nv]], R.X, R.Y), stroke: VERT, 'stroke-width': 1.2, 'stroke-dasharray': '6 4', fill: 'none' }, R.g);
        });
      }
      c.querySelector('[data-d]').textContent = fr(det, 2);
      c.querySelector('[data-st]').textContent = (Math.abs(det) < 1e-9 ? 'Zero determinant: the square is flattened onto a line, the matrix is not invertible. ' : det < 0 ? 'Negative determinant: the orientation is reversed. ' : '') + (disc >= 0 ? 'Real eigenvalues: ' + fr((tr + Math.sqrt(disc)) / 2, 2) + ' and ' + fr((tr - Math.sqrt(disc)) / 2, 2) + '; their eigendirections are in green.' : 'No real eigenvalue: the matrix rotates the plane.');
    }
    lien(A.map(function (q) { return q.inp; }), update);
    update();
    caption(fig, 'The matrix with entries a, b, c, d maps the unit square (in grey) onto a parallelogram, built on its two columns (in blue and orange). The area of the parallelogram is the absolute value of the determinant, and its sign indicates whether the orientation is preserved. The green lines are the eigendirections: the vectors they carry are only stretched by the matrix, by the factor equal to the eigenvalue.');
  };

  /* ---- Économétrie, chapitre 1 : dérivée, sécante et tangente ---- */
  F['derivee-tangente'] = function (fig) {
    var FCT = [['x²', function (x) { return x * x; }, function (x) { return 2 * x; }], ['exp(x)', Math.exp, Math.exp], ['ln(x)', Math.log, function (x) { return 1 / x; }], ['√x', Math.sqrt, function (x) { return 0.5 / Math.sqrt(x); }]];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Slope of the secant (f(a + h) − f(a))/h</div><div class="fi-grand" data-s style="font-size:26px"></div><div class="fi-petit">Derivative f′(a)</div><div class="fi-grand" data-d style="font-size:26px"></div>');
    var ch = choixListe(c, 'Function', FCT.map(function (f) { return f[0]; }));
    var aa = curseur(c, 'Point a', 0.2, 2.5, 1, 0.1), hh = curseur(c, 'Step h', -1, 1.5, 1, 0.05);
    function update() {
      var f = FCT[+ch.value], a = aa.v(), h = hh.v(); if (Math.abs(h) < 1e-6) h = 1e-6; if (a + h <= 0.05 && +ch.value >= 2) h = 0.05 - a;
      aa.aff(fr(a, 2)); hh.aff(fr(h, 2)); vider(z);
      var lo = -1, hi = +ch.value === 1 ? 14 : 7;
      var R = repere(z, { x: [0, 3], y: [lo, hi], xt: [0, 1, 2, 3], yt: graduations(lo, hi, 4), xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'x', label: 'Curve, secant and tangent' });
      R.svg.style.width = '100%';
      var pts = []; for (var k = 1; k <= 300; k++) { var x = 3 * k / 300; pts.push([x, Math.max(lo - 1, Math.min(hi + 1, f[1](x)))]); }
      el('path', { d: chemin(pts, R.X, R.Y), fill: 'none', stroke: NOIR, 'stroke-width': 2 }, R.g);
      var s = (f[1](a + h) - f[1](a)) / h, d = f[2](a);
      [[s, ROUGE, ''], [d, BLEU, '6 4']].forEach(function (q) { el('path', { d: chemin([[0, f[1](a) - q[0] * a], [3, f[1](a) + q[0] * (3 - a)]], R.X, R.Y), stroke: q[1], 'stroke-width': 2, fill: 'none', 'stroke-dasharray': q[2] }, R.g); });
      el('circle', { cx: R.X(a), cy: R.Y(f[1](a)), r: 5, fill: BLEU }, R.g);
      el('circle', { cx: R.X(a + h), cy: R.Y(f[1](a + h)), r: 5, fill: ROUGE }, R.g);
      c.querySelector('[data-s]').textContent = fr(s, 3);
      c.querySelector('[data-d]').textContent = fr(d, 3);
    }
    lien([ch, aa.inp, hh.inp], update);
    update();
    caption(fig, 'The secant (in red) passes through the points of the curve with abscissae a and a + h. As the step h tends to 0, its slope tends to the derivative f′(a), the slope of the tangent (in dashed blue). The tangent is the best affine approximation of the function near a: f(a + h) ≈ f(a) + f′(a) h.');
  };

  /* ---- Économétrie, chapitre 1 : lois usuelles ---- */
  F['lois-usuelles'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Expectation</div><div class="fi-grand" data-e style="font-size:26px"></div><div class="fi-petit">Variance</div><div class="fi-grand" data-v style="font-size:26px"></div>');
    var loi = choixListe(c, 'Distribution', ['binomial B(n, p)', 'Poisson P(λ)', 'normal N(μ, σ²)', 'exponential E(λ)']);
    var p1 = curseur(c, 'First parameter', 1, 30, 10, 1), p2 = curseur(c, 'Second parameter', 0.05, 0.95, 0.3, 0.05);
    function lfact(k) { var s = 0; for (var i = 2; i <= k; i++) s += Math.log(i); return s; }
    function update() {
      var L = +loi.value; vider(z);
      var a = p1.v(), b = p2.v(), esp, vr;
      var R = repere(z, { x: [-1, 31], y: [0, 0.5], xt: [0, 5, 10, 15, 20, 25, 30], yt: [0, 0.1, 0.2, 0.3, 0.4, 0.5], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 1); }, xl: 'x', label: 'Probability distribution or density' });
      R.svg.style.width = '100%';
      if (L === 0 || L === 1) {
        var lam = L === 1 ? a * (0.5 + b) : 0;
        p1.aff(L === 0 ? 'n = ' + a : 'λ = ' + fr(lam, 2)); p2.aff(L === 0 ? 'p = ' + fr(b, 2) : '—');
        for (var k = 0; k <= 30; k++) {
          var pr = L === 0 ? (k > a ? 0 : Math.exp(lfact(a) - lfact(k) - lfact(a - k) + k * Math.log(b) + (a - k) * Math.log(1 - b))) : Math.exp(-lam + k * Math.log(lam) - lfact(k));
          el('rect', { x: R.X(k - 0.3), y: R.Y(Math.min(pr, 0.5)), width: R.X(0.6) - R.X(0), height: R.Y(0) - R.Y(Math.min(pr, 0.5)), fill: BLEU }, R.g);
        }
        esp = L === 0 ? a * b : lam; vr = L === 0 ? a * b * (1 - b) : lam;
      } else {
        var mu = a, sg = 0.5 + 6 * b, l2 = 0.1 + b;
        p1.aff(L === 2 ? 'μ = ' + a : '—'); p2.aff(L === 2 ? 'σ = ' + fr(sg, 2) : 'λ = ' + fr(l2, 2));
        var pts = [];
        for (k = 0; k <= 400; k++) { var x = -1 + 32 * k / 400, d = L === 2 ? phi((x - mu) / sg) / sg : (x < 0 ? 0 : l2 * Math.exp(-l2 * x)); pts.push([x, Math.min(d, 0.52)]); }
        el('path', { d: chemin(pts, R.X, R.Y), fill: 'rgba(36,72,199,.15)', stroke: BLEU, 'stroke-width': 2 }, R.g);
        esp = L === 2 ? mu : 1 / l2; vr = L === 2 ? sg * sg : 1 / (l2 * l2);
      }
      el('line', { x1: R.X(esp), x2: R.X(esp), y1: R.Y(0), y2: R.Y(0.5), stroke: ROUGE, 'stroke-dasharray': '4 4' }, R.g);
      c.querySelector('[data-e]').textContent = fr(esp, 2);
      c.querySelector('[data-v]').textContent = fr(vr, 2);
    }
    lien([loi, p1.inp, p2.inp], update);
    update();
    caption(fig, 'The sliders set the parameters of the chosen distribution; the red line marks the expectation. The binomial distribution B(n, p) counts the successes of n independent trials, with expectation np and variance np(1 − p); the Poisson distribution has expectation and variance both equal to λ; the normal distribution N(μ, σ²) is symmetric around μ; the exponential distribution with parameter λ has expectation 1/λ and variance 1/λ². For large n, the binomial distribution takes the shape of a normal distribution.');
  };

  /* ---- Économétrie, chapitre 7 : censure et modèle Tobit ---- */
  F['tobit-censure'] = function (fig) {
    var seed = 9, n = 300;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">OLS slope on the whole sample</div><div class="fi-grand" data-a style="font-size:24px"></div><div class="fi-petit">OLS slope on the positive observations</div><div class="fi-grand" data-p style="font-size:24px"></div><div class="fi-petit">True slope of the latent variable: 1 · share of zeros</div><div class="fi-grand" data-z style="font-size:24px"></div>');
    var cst = curseur(c, 'Intercept of the latent variable', -3, 3, 0, 0.25);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var a0 = cst.v(); cst.aff(fr(a0, 2)); vider(z);
      var R0 = S.rng(seed), X = [], Y = [], zeros = 0;
      for (var i = 0; i < n; i++) { var x = -3 + 6 * R0.u(), ys = a0 + x + 1.5 * R0.normal(); X.push(x); Y.push(Math.max(0, ys)); if (ys <= 0) zeros++; }
      var all = droiteMCO(X, Y), xp = [], yp = [];
      X.forEach(function (x, i) { if (Y[i] > 0) { xp.push(x); yp.push(Y[i]); } });
      var pos = xp.length > 2 ? droiteMCO(xp, yp) : null;
      var R = repere(z, { x: [-3, 3], y: [-4, 8], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [-4, -2, 0, 2, 4, 6, 8], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'x', label: 'Variable censored at zero and fitted lines' });
      R.svg.style.width = '100%';
      el('line', { x1: R.X(-3), x2: R.X(3), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
      X.forEach(function (x, i) { el('circle', { cx: R.X(x), cy: R.Y(Y[i]), r: 2.5, fill: Y[i] > 0 ? BLEU : ROUGE, opacity: 0.6 }, R.g); });
      el('path', { d: chemin([[-3, a0 - 3], [3, a0 + 3]], R.X, R.Y), stroke: NOIR, 'stroke-width': 2, 'stroke-dasharray': '5 4', fill: 'none' }, R.g);
      var esp = []; for (var k = 0; k <= 120; k++) { var xx = -3 + 6 * k / 120, zz = (a0 + xx) / 1.5; esp.push([xx, Phi(zz) * (a0 + xx) + 1.5 * phi(zz)]); }
      el('path', { d: chemin(esp, R.X, R.Y), stroke: VERT, 'stroke-width': 2.5, fill: 'none' }, R.g);
      el('path', { d: chemin([[-3, all.a - 3 * all.b], [3, all.a + 3 * all.b]], R.X, R.Y), stroke: ORANGE, 'stroke-width': 2, fill: 'none' }, R.g);
      if (pos) el('path', { d: chemin([[-3, pos.a - 3 * pos.b], [3, pos.a + 3 * pos.b]], R.X, R.Y), stroke: BLEU, 'stroke-width': 2, fill: 'none' }, R.g);
      c.querySelector('[data-a]').textContent = fr(all.b, 3);
      c.querySelector('[data-p]').textContent = pos ? fr(pos.b, 3) : '—';
      c.querySelector('[data-z]').textContent = fr(100 * zeros / n, 0) + '%';
    }
    lien([cst.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'The latent variable follows the dashed black line, with slope 1, but only its positive part is observed: the censored observations (in red) are set to zero. The expectation of the observed variable (in green) is not linear. Least squares on the whole sample (in orange) and on the positive observations only (in blue) underestimate the slope, all the more as the share of zeros is large; maximum likelihood of the Tobit model corrects this bias.');
  };

  /* ---- Économétrie, chapitre 7 : droites de régression quantile ---- */
  F['quantile-droites'] = function (fig) {
    var seed = 12, n = 300;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Slopes of the quantiles of orders 0.1, 0.5 and 0.9</div><div class="fi-grand" data-p style="font-size:22px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var het = curseur(c, 'Heteroscedasticity (growth of the standard deviation with x)', 0, 1, 0.6, 0.1);
    var nouveau = bouton(c, 'New sample →');
    function rq(X, Y, tau) {
      var best = null;
      for (var i = 0; i < X.length; i += 3) for (var j = i + 1; j < X.length; j += 3) {
        if (Math.abs(X[j] - X[i]) < 0.2) continue;
        var b = (Y[j] - Y[i]) / (X[j] - X[i]), a = Y[i] - b * X[i], s = 0;
        for (var k = 0; k < X.length; k++) { var u = Y[k] - a - b * X[k]; s += u * (tau - (u < 0 ? 1 : 0)); }
        if (!best || s < best.s) best = { a: a, b: b, s: s };
      }
      return best;
    }
    function update() {
      var h = het.v(); het.aff(fr(h, 1)); vider(z);
      var R0 = S.rng(seed), X = [], Y = [];
      for (var i = 0; i < n; i++) { var x = 10 * R0.u(); X.push(x); Y.push(2 + 0.5 * x + (0.5 + h * x) * R0.normal()); }
      var R = repere(z, { x: [0, 10], y: [-10, 25], xt: [0, 2, 4, 6, 8, 10], yt: [-10, 0, 10, 20], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'x', label: 'Quantile regression lines' });
      R.svg.style.width = '100%';
      X.forEach(function (x, i) { el('circle', { cx: R.X(x), cy: R.Y(Y[i]), r: 2.3, fill: '#c9ccd4' }, R.g); });
      var res = [0.1, 0.5, 0.9].map(function (t, k) {
        var d = rq(X, Y, t);
        el('path', { d: chemin([[0, d.a], [10, d.a + 10 * d.b]], R.X, R.Y), stroke: [BLEU, NOIR, ROUGE][k], 'stroke-width': 2.5, fill: 'none' }, R.g);
        return d.b;
      });
      var m = droiteMCO(X, Y);
      el('path', { d: chemin([[0, m.a], [10, m.a + 10 * m.b]], R.X, R.Y), stroke: ORANGE, 'stroke-width': 2, fill: 'none', 'stroke-dasharray': '5 4' }, R.g);
      c.querySelector('[data-p]').textContent = res.map(function (b) { return fr(b, 2); }).join(' · ');
      c.querySelector('[data-st]').textContent = h < 0.05 ? 'Homoscedastic disturbances: the lines are almost parallel.' : 'The gap between the extreme quantiles grows with x: the dispersion depends on x.';
    }
    lien([het.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'Y = 2 + 0.5 x + (0.5 + h x) ε is simulated, where h sets the heteroscedasticity. The quantile regression lines of orders 0.1 (in blue), 0.5 (in black) and 0.9 (in red) minimise the asymmetric loss ρτ; the least squares line is in dashed orange. Without heteroscedasticity, the lines are parallel and differ only by their intercept; when the dispersion grows with x, their slopes diverge, as in the location-scale model.');
  };

  /* ---- Intelligence artificielle : fiabilité d'un agent qui enchaîne des étapes ---- */
  F['agent-fiabilite'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Probability of completing the whole task</div><div class="fi-grand" data-p style="font-size:26px"></div><div class="fi-petit">With a check that catches part of the errors</div><div class="fi-grand" data-v style="font-size:26px"></div>');
    var pp = curseur(c, 'Reliability of each step (%)', 80, 99.9, 95, 0.1);
    var nn = curseur(c, 'Number of steps in the task', 1, 50, 10, 1);
    var rr = curseur(c, 'Share of errors caught by the check (%)', 0, 90, 50, 5);
    function update() {
      var p = pp.v() / 100, n = nn.v(), r = rr.v() / 100; pp.aff(fr(100 * p, 1) + '%'); nn.aff(n); rr.aff(fr(100 * r, 0) + '%'); vider(z);
      var pv = p + (1 - p) * r;
      var R = repere(z, { x: [0, 50], y: [0, 1], xt: [0, 10, 20, 30, 40, 50], yt: [0, 0.25, 0.5, 0.75, 1], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(100 * v, 0) + '%'; }, xl: 'number of steps', label: 'Probability of success according to the number of steps' });
      R.svg.style.width = '100%';
      [[p, ROUGE], [pv, BLEU]].forEach(function (q) {
        var pts = []; for (var k = 0; k <= 50; k++) pts.push([k, Math.pow(q[0], k)]);
        el('path', { d: chemin(pts, R.X, R.Y), fill: 'none', stroke: q[1], 'stroke-width': 2.5 }, R.g);
        el('circle', { cx: R.X(n), cy: R.Y(Math.pow(q[0], n)), r: 5, fill: q[1] }, R.g);
      });
      c.querySelector('[data-p]').textContent = fr(100 * Math.pow(p, n), 1) + '%';
      c.querySelector('[data-v]').textContent = fr(100 * Math.pow(pv, n), 1) + '%';
    }
    lien([pp.inp, nn.inp, rr.inp], update);
    update();
    caption(fig, 'An agent that chains n independent steps, each succeeding with probability p, completes the whole task with probability pⁿ (in red): with 95% reliability per step, ten steps succeed together only six times out of ten. A check step that detects and corrects part of the errors raises the reliability of each step (in blue). This is why useful agents split the task, check their intermediate results and let a human validate important actions.');
  };

  /* ---- Intelligence artificielle : remplissage de la fenêtre de contexte ---- */
  F['fenetre-contexte'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Tokens used</div><div class="fi-grand" data-u style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var fen = choixListe(c, 'Size of the context window', ['8,000 tokens', '32,000 tokens', '128,000 tokens', '1,000,000 tokens']);
    fen.value = 1;
    var sys = curseur(c, 'System instructions (tokens)', 0, 4000, 800, 100);
    var doc = curseur(c, 'Attached documents (pages, about 500 tokens each)', 0, 300, 20, 1);
    var tours = curseur(c, 'Exchanges already held (about 600 tokens each)', 0, 200, 15, 1);
    var rep = curseur(c, 'Expected answer (tokens)', 200, 8000, 1500, 100);
    function update() {
      var W = [8000, 32000, 128000, 1000000][+fen.value], parts = [sys.v(), 500 * doc.v(), 600 * tours.v(), rep.v()];
      sys.aff(sys.v()); doc.aff(doc.v()); tours.aff(tours.v()); rep.aff(rep.v()); vider(z);
      var tot = parts.reduce(function (a, b) { return a + b; }, 0);
      var Wd = 460, H = 170, svg = el('svg', { viewBox: '0 0 ' + Wd + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Occupation of the context window' }, z);
      svg.style.width = '100%';
      var x0 = 20, larg = 420, cum = 0, cols = [GRIS, VERT, BLEU, ORANGE], noms = ['instructions', 'documents', 'history', 'answer'];
      el('rect', { x: x0, y: 40, width: larg, height: 44, fill: '#f3f4f7', stroke: '#c9ccd4' }, svg);
      parts.forEach(function (v, i) {
        var w = Math.min(larg - cum, larg * v / W);
        if (w > 0) el('rect', { x: x0 + cum, y: 40, width: w, height: 44, fill: cols[i], opacity: 0.85 }, svg);
        cum += Math.max(0, w);
        el('rect', { x: x0 + 110 * i, y: 110, width: 12, height: 12, fill: cols[i] }, svg); txt(svg, x0 + 110 * i + 18, 121, noms[i], 'start', { fill: NOIR });
      });
      if (tot > W) txt(svg, x0 + larg, 30, 'overflow: ' + fr(tot - W, 0) + ' tokens', 'end', { fill: ROUGE, 'font-size': 13 });
      c.querySelector('[data-u]').textContent = fr(tot, 0) + ' / ' + fr(W, 0);
      c.querySelector('[data-st]').textContent = tot > W ? 'The window is exceeded: the history must be summarised, only the useful passages attached (retrieval augmentation) or a model with a larger window chosen.' : tot > 0.75 * W ? 'The window is almost full: information buried in the middle of a long context is less well taken into account.' : 'The request easily fits in the window.';
    }
    lien([fen, sys.inp, doc.inp, tours.inp, rep.inp], update);
    update();
    caption(fig, 'Everything the model reads and writes in a conversation takes up its context window, measured in tokens: the system instructions, the attached documents, the history of exchanges and the answer itself. Beyond the window, the oldest elements are truncated or the request is refused. Each token read is also billed in API usage: a long history costs at each new exchange.');
  };

  /* ---- Data mining : pénalisations ridge, lasso et elastic net (régresseurs orthonormés) ---- */
  F['penalisation'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Variables kept</div><div class="fi-grand" data-k style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var meth = choixListe(c, 'Penalty', ['ridge', 'lasso', 'elastic net (half and half)']);
    meth.value = 1;
    var lam = curseur(c, 'Penalty parameter λ', 0, 6, 1, 0.1);
    var B = [2.4, -1.6, 1.1, 0.6, -0.35, 0.15];
    function update() {
      var L = lam.v(), m = +meth.value, a = [0, 1, 0.5][m]; lam.aff(fr(L, 1)); vider(z);
      var P = B.map(function (b) { var s = (b > 0 ? 1 : -1) * Math.max(Math.abs(b) - a * L / 2, 0); return s / (1 + (1 - a) * L); });
      var R = repere(z, { x: [0, 6], y: [-2, 3], xt: [], yt: [-2, -1, 0, 1, 2, 3], yf: function (v) { return fr(v, 0); }, label: 'Least squares coefficients and penalised coefficients' });
      R.svg.style.width = '100%';
      el('line', { x1: R.X(0), x2: R.X(6), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
      B.forEach(function (b, i) {
        var x = i + 0.5;
        el('rect', { x: R.X(x - 0.38), y: R.Y(Math.max(b, 0)), width: R.X(0.36) - R.X(0), height: Math.abs(R.Y(b) - R.Y(0)), fill: '#d9dce3' }, R.g);
        el('rect', { x: R.X(x + 0.02), y: R.Y(Math.max(P[i], 0)), width: R.X(0.36) - R.X(0), height: Math.max(Math.abs(R.Y(P[i]) - R.Y(0)), P[i] === 0 ? 0 : 1), fill: BLEU }, R.g);
        txt(R.svg, R.X(x), R.h - R.mb + 18, 'b' + (i + 1));
      });
      var k = P.filter(function (v) { return v !== 0; }).length;
      c.querySelector('[data-k]').textContent = k + ' / 6';
      c.querySelector('[data-st]').textContent = m === 0 ? 'Ridge regression shrinks every coefficient in the same proportion, without setting any of them to zero.' : m === 1 ? 'The lasso subtracts λ/2 from each absolute value: coefficients smaller than this threshold are set to zero.' : 'The elastic net sets the smallest coefficients to zero, like the lasso, and shrinks the others, like ridge regression.';
    }
    lien([meth, lam.inp], update);
    update();
    caption(fig, 'With orthonormal explanatory variables, each penalised coefficient (in blue) follows from the least squares coefficient (in grey). Ridge regression divides it by 1 + λ; the lasso moves it towards 0 by λ/2 and sets it to zero if it is smaller than this threshold; the elastic net, which splits the penalty between the two, does both at once. As λ increases, the lasso keeps fewer and fewer variables.');
  };

  /* ---- Data mining : DBSCAN sur deux demi-lunes et six points isolés ---- */
  F['dbscan'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Clusters</div><div class="fi-grand" data-k style="font-size:26px"></div><div class="fi-petit">Noise points</div><div class="fi-grand" data-b style="font-size:26px"></div>');
    var eps = curseur(c, 'Radius ε', 0.05, 0.6, 0.2, 0.01);
    var mm = curseur(c, 'Minimum number of points m', 2, 12, 5, 1);
    var pts = [], k;
    for (k = 0; k < 100; k++) { var t = Math.PI * k / 99; pts.push([Math.cos(t) + 0.06 * Math.sin(37 * t), Math.sin(t) + 0.06 * Math.sin(53 * t)]); }
    for (k = 0; k < 100; k++) { var u = Math.PI * k / 99; pts.push([1 - Math.cos(u) + 0.06 * Math.sin(41 * u), 0.5 - Math.sin(u) + 0.06 * Math.sin(29 * u)]); }
    [[-1.2, -0.8], [2.3, 1.1], [0.5, 1.6], [1.6, -0.9], [-0.6, 0.6], [2.4, -0.2]].forEach(function (q) { pts.push(q); });
    var n = pts.length, D = [];
    for (var i = 0; i < n; i++) { D.push([]); for (var j = 0; j < n; j++) D[i].push(Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1])); }
    var COUL = [BLEU, ORANGE, VERT, ROUGE, '#7b4fb8', '#0f8b8d', '#a0522d', '#c2185b'];
    function update() {
      var e = eps.v(), m = mm.v(); eps.aff(fr(e, 2)); mm.aff(m); vider(z);
      var vois = [], cl = new Array(n).fill(-1), central = [], nc = 0;
      for (var i = 0; i < n; i++) { vois.push([]); for (var j = 0; j < n; j++) if (D[i][j] <= e) vois[i].push(j); central.push(vois[i].length >= m); }
      for (i = 0; i < n; i++) {
        if (!central[i] || cl[i] >= 0) continue;
        var pile = [i]; cl[i] = nc;
        while (pile.length) { var q = pile.pop(); if (!central[q]) continue; vois[q].forEach(function (r) { if (cl[r] < 0) { cl[r] = nc; pile.push(r); } }); }
        nc++;
      }
      var R = repere(z, { x: [-1.5, 2.6], y: [-1.1, 1.8], xt: [-1, 0, 1, 2], yt: [-1, 0, 1], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, label: 'Clusters found by DBSCAN' });
      R.svg.style.width = '100%';
      var nb = 0;
      pts.forEach(function (q, i) {
        if (cl[i] < 0) { nb++; el('path', { d: 'M' + (R.X(q[0]) - 4) + ' ' + (R.Y(q[1]) - 4) + 'l8 8m0 -8l-8 8', stroke: GRIS, 'stroke-width': 1.6 }, R.g); }
        else el('circle', { cx: R.X(q[0]), cy: R.Y(q[1]), r: central[i] ? 3.6 : 2.4, fill: COUL[cl[i] % COUL.length], opacity: central[i] ? 0.9 : 0.55 }, R.g);
      });
      c.querySelector('[data-k]').textContent = nc;
      c.querySelector('[data-b]').textContent = nb;
    }
    lien([eps.inp, mm.inp], update);
    update();
    caption(fig, 'A point is a core point if at least m points, itself included, lie within distance ε; a cluster gathers core points that are neighbours step by step and the border points around them (small discs). The grey crosses are noise. With ε = 0.2 and m = 5, DBSCAN recovers the two half-moons and isolates almost all the isolated points; too small an ε breaks the half-moons up, too large an ε merges them.');
  };

  /* ---- Intelligence artificielle : la chaîne de déploiement GitHub, GitHub Actions, Render ---- */
  F['deploiement'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">What happens</div><div class="fi-petit" data-st style="margin-top:6px;color:#16181d;font-size:14px;line-height:1.5"></div><div class="fi-petit" style="margin-top:12px">What to do?</div><div class="fi-petit" data-r style="margin-top:6px;color:#16181d;font-size:14px;line-height:1.5"></div>');
    var sc = choixListe(c, 'Situation', ['a commit is pushed to main', 'the robot runs', 'Build failed on Render', 'Render token expired', 'collections stopped', 'first visitor after a long quiet spell']);
    c.insertBefore(sc.parentNode, c.firstChild); sc.parentNode.style.marginBottom = '14px';
    var noms = [['Local machine', 'edit, test'], ['GitHub repository', 'main branch'], ['Render', 'build, start'], ['GitHub Actions', 'every 15 min'], ['Release', 'compressed database'], ['Live site', 'reads the database']];
    var arcs = [[0, 1], [1, 2], [2, 5], [1, 3], [3, 4], [4, 5]];
    var CAS = [
      { on: [0, 1, 2, 5], a: [0, 1, 2], st: 'git push sends the commit to main; Render fetches the code, builds it and restarts the site within a few minutes. The robot’s next collection will also use the new code; the data, stored in the release, are not touched.', r: 'Nothing: check the live page and the service logs.' },
      { on: [1, 3, 4, 5], a: [3, 4, 5], st: 'The runner fetches the code from the repository and the database from the release, collects and analyses the sources, then republishes the database. The site downloads the new database at most five minutes later.', r: 'Nothing: each run appears in green in the Actions tab.' },
      { on: [0, 1], a: [0, 1], ko: 2, st: 'A dependency cannot be found or the Python version is not suitable: the build fails and the new deploy does not take place. The site keeps serving the last successful deploy.', r: 'Read the build log, check requirements.txt and PYTHON_VERSION, then push a corrective commit.' },
      { on: [1, 3, 4, 2], a: [3, 4], ko: 5, st: 'The Render logs show a 401 or 403 error: the site can no longer download the database. At best it only has its last copy, lost at the next spin-down.', r: 'Create a new token and replace it in the Environment tab of the service, never in the code.' },
      { on: [1, 2, 4, 5], a: [2, 5], ko: 3, st: 'After sixty days without activity in the repository, or in a fork whose workflows have not been enabled, scheduled runs are suspended: the release is no longer updated and the site displays frozen data.', r: 'Re-enable the workflow in the Actions tab, then start a run by hand.' },
      { on: [2, 4, 5], a: [2, 5], att: 2, st: 'The free service spun down after fifteen minutes without a visit and its files were erased. It restarts, downloads the latest database and answers after about a minute.', r: 'Nothing: this is a feature of the free plan, not a failure.' }];
    var POS = [[14, 26], [170, 26], [326, 26], [170, 150], [170, 274], [326, 274]], uid = ++NUMFIG;
    function update() {
      var k = +sc.value, C = CAS[k]; vider(z);
      var W = 480, H = 340, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Deployment chain' }, z);
      svg.style.width = '100%';
      var def = el('defs', {}, svg);
      [['fl-b', BLEU], ['fl-g', '#c9ccd4']].forEach(function (m) {
        var mk = el('marker', { id: m[0] + uid, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' }, def);
        el('path', { d: 'M0 0L10 5L0 10z', fill: m[1] }, mk);
      });
      function centre(i) { return [POS[i][0] + 70, POS[i][1] + 26]; }
      arcs.forEach(function (a, n) {
        var p = centre(a[0]), q = centre(a[1]), dx = q[0] - p[0], dy = q[1] - p[1];
        var x1 = p[0] + (dx ? Math.sign(dx) * 70 : 0), y1 = p[1] + (dy ? Math.sign(dy) * 26 : 0), x2 = q[0] - (dx ? Math.sign(dx) * 70 : 0), y2 = q[1] - (dy ? Math.sign(dy) * 26 : 0);
        var actif = C.a.indexOf(n) >= 0, d = 'M' + x1 + ' ' + y1 + ' L' + (x2 - (dx ? Math.sign(dx) * 2 : 0)) + ' ' + (y2 - (dy ? Math.sign(dy) * 2 : 0));
        el('path', { d: d, fill: 'none', stroke: actif ? BLEU : '#c9ccd4', 'stroke-width': actif ? 2.5 : 1.5, 'marker-end': 'url(#' + (actif ? 'fl-b' : 'fl-g') + uid + ')' }, svg);
      });
      noms.forEach(function (nm, i) {
        var x = POS[i][0], y = POS[i][1], on = C.on.indexOf(i) >= 0, ko = C.ko === i, att = C.att === i;
        var fond = ko ? ROUGE : att ? ORANGE : on ? '#dfe6fb' : '#f3f4f7', trait = ko ? ROUGE : att ? ORANGE : on ? BLEU : '#c9ccd4', coul = ko || att ? '#fff' : on ? NOIR : GRIS;
        el('rect', { x: x, y: y, width: 140, height: 52, rx: 10, fill: fond, stroke: trait, 'stroke-width': 1.5 }, svg);
        txt(svg, x + 70, y + 23, nm[0], 'middle', { fill: coul, 'font-size': 13, 'font-weight': 600 });
        txt(svg, x + 70, y + 40, nm[1], 'middle', { fill: coul, 'font-size': 11 });
      });
      c.querySelector('[data-st]').textContent = C.st;
      c.querySelector('[data-r]').textContent = C.r;
    }
    lien([sc], update);
    update();
    caption(fig, 'The GitHub repository feeds two circuits. Each commit pushed to main redeploys the site on Render; every fifteen minutes, GitHub Actions collects and analyses the sources, then places the database in the release, which the site downloads and merely reads. Choosing a situation shows the circuit involved, in blue, and the failing link, in red: this is the second diagnostic reflex, locating the failure on the chain.');
  };

  /* ---- Intelligence artificielle : les poids d'attention d'une phrase ---- */
  F['attention'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Most consulted token</div><div class="fi-grand" data-m style="font-size:24px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var mots = 'The|cat|has|eaten|the|mouse|,|then|it|sleeps'.split('|');
    var q = choixListe(c, 'Querying token', mots);
    q.value = 8;
    var masque = choixListe(c, 'Causal mask', ['yes', 'no']);
    var net = curseur(c, 'Sharpness of the scores', 0.2, 3, 1, 0.1);
    // scores illustratifs : chaque ligne donne les scores d'un token pour tous les autres
    var S = [
      [2, 0.5, 0, 0, 0, 0, 0, 0, 0, 0], [1.5, 2, 0, 0.5, 0, 0, 0, 0, 0, 0], [0, 1.5, 1, 1, 0, 0, 0, 0, 0, 0],
      [0, 2.5, 1, 1, 0, 1.5, 0, 0, 0, 0], [0, 0, 0, 0.5, 1, 1.5, 0, 0, 0, 0], [0, 1, 0, 2, 1.5, 1, 0, 0, 0, 0],
      [0, 0, 0, 1, 0, 1, 1, 0, 0, 0], [0, 0, 0, 1.5, 0, 0.5, 1, 1, 0, 0], [0.5, 3.5, 0, 0.5, 0, 1.5, 0, 0.5, 1, 0.5],
      [0, 2, 0, 1, 0, 0.5, 0, 0.5, 2.5, 1]];
    function update() {
      var i = +q.value, k = net.v(), m = +masque.value === 0; net.aff(fr(k, 1)); vider(z);
      var e = S[i].map(function (x, j) { return (m && j > i) ? 0 : Math.exp(k * x); });
      var tot = e.reduce(function (a, b) { return a + b; }, 0), a = e.map(function (x) { return x / tot; });
      var W = 480, H = 330, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Attention weights' }, z);
      svg.style.width = '100%';
      var x0 = 80, larg = 360, h = 26;
      mots.forEach(function (mt, j) {
        var y = 14 + j * 31, bar = larg * a[j];
        txt(svg, x0 - 10, y + 18, mt, 'end', { fill: j === i ? BLEU : NOIR, 'font-size': 14, 'font-weight': j === i ? 700 : 400 });
        el('rect', { x: x0, y: y, width: larg, height: h, fill: '#f3f4f7' }, svg);
        if (m && j > i) { txt(svg, x0 + 8, y + 18, 'masked', 'start', { fill: GRIS, 'font-size': 12 }); return; }
        el('rect', { x: x0, y: y, width: Math.max(bar, 1), height: h, fill: BLEU, opacity: 0.25 + 0.75 * a[j] / Math.max.apply(null, a) }, svg);
        txt(svg, x0 + Math.max(bar, 1) + 6, y + 18, fr(a[j], 2), 'start', { fill: NOIR, 'font-size': 12 });
      });
      var jm = a.indexOf(Math.max.apply(null, a));
      c.querySelector('[data-m]').textContent = '“' + mots[jm] + '”';
      c.querySelector('[data-st]').textContent = i === 8 && jm === 1 ? 'The pronoun “it” draws most of its information from its antecedent, “cat”.' : 'The weights are positive and sum to 1; with the causal mask, a token consults only itself and the tokens that precede it.';
    }
    lien([q, masque, net.inp], update);
    update();
    caption(fig, 'For the querying token, each bar gives the attention weight granted to a token of the text: the softmax function turns the scores into positive weights summing to 1, and the output of attention is the average of the values weighted by these weights. The scores are set by hand here for illustration; in a model, they are computed from the learnt queries and keys. A greater sharpness, like a division by a number smaller than √<i>d</i><sub><i>k</i></sub>, concentrates the weight on the highest score.');
  };

  /* ---- Intelligence artificielle : un espace de plongements en deux dimensions ---- */
  F['plongements'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Nearest neighbours (distance)</div><div class="fi-petit" data-v style="margin-top:6px;color:#16181d;font-size:15px;line-height:1.7"></div>');
    var mots = 'king|queen|man|woman|prince|princess|Paris|France|Rome|Italy|cat|dog'.split('|');
    var P = [[1.0, 3.0], [2.7, 3.1], [1.0, 0.8], [2.6, 0.8], [0.5, 2.2], [2.2, 2.1], [-3.2, 2.8], [-3.2, 0.8], [-1.5, 2.7], [-1.6, 0.6], [0.4, -2.4], [1.4, -2.9]];
    var ch = choixListe(c, 'Chosen word', mots);
    var ana = choixListe(c, 'Analogy', ['none', 'king − man + woman', 'Paris − France + Italy']);
    function fleche(R, a, b, coul, pointille) {
      var x1 = R.X(a[0]), y1 = R.Y(a[1]), x2 = R.X(b[0]), y2 = R.Y(b[1]), t = Math.atan2(y2 - y1, x2 - x1), r = 7;
      el('line', { x1: x1, y1: y1, x2: x2 - r * Math.cos(t), y2: y2 - r * Math.sin(t), stroke: coul, 'stroke-width': 2, 'stroke-dasharray': pointille ? '5 4' : '' }, R.g);
      el('path', { d: 'M' + (x2 - r * Math.cos(t)) + ',' + (y2 - r * Math.sin(t)) + ' l' + (-9 * Math.cos(t - 0.4)) + ',' + (-9 * Math.sin(t - 0.4)) + ' m' + (9 * Math.cos(t - 0.4)) + ',' + (9 * Math.sin(t - 0.4)) + ' l' + (-9 * Math.cos(t + 0.4)) + ',' + (-9 * Math.sin(t + 0.4)), stroke: coul, 'stroke-width': 2, fill: 'none' }, R.g);
    }
    function update() {
      var k = +ch.value, A = +ana.value; vider(z);
      var R = repere(z, { x: [-4, 4], y: [-4, 4], xt: [-4, -2, 0, 2, 4], yt: [-4, -2, 0, 2, 4], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, label: 'Embeddings in two dimensions' });
      R.svg.style.width = '100%';
      var cible = P[k], tr = null;
      if (A === 1) tr = [0, 2, 3];
      if (A === 2) tr = [6, 7, 9];
      if (tr) cible = [P[tr[0]][0] - P[tr[1]][0] + P[tr[2]][0], P[tr[0]][1] - P[tr[1]][1] + P[tr[2]][1]];
      var d = P.map(function (v) { return Math.hypot(v[0] - cible[0], v[1] - cible[1]); });
      if (tr) { fleche(R, P[tr[1]], P[tr[2]], BLEU, false); fleche(R, P[tr[0]], cible, ROUGE, true); }
      P.forEach(function (v, j) {
        var col = (j === k && !A) ? ROUGE : d[j] < 1.2 ? BLEU : GRIS;
        el('circle', { cx: R.X(v[0]), cy: R.Y(v[1]), r: 5, fill: col }, R.g);
        txt(R.svg, R.X(v[0]) + 7, R.Y(v[1]) - 6, mots[j], 'start', { fill: NOIR, 'font-size': 12 });
      });
      if (A) el('circle', { cx: R.X(cible[0]), cy: R.Y(cible[1]), r: 7, fill: 'none', stroke: ROUGE, 'stroke-width': 2 }, R.g);
      var ordre = mots.map(function (m, j) { return j; }).filter(function (j) { return A ? tr.indexOf(j) < 0 : j !== k; }).sort(function (a, b) { return d[a] - d[b]; }).slice(0, 4);
      c.querySelector('[data-v]').innerHTML = ordre.map(function (j) { return mots[j] + ' : ' + fr(d[j], 2); }).join('<br>');
    }
    lien([ch, ana], update);
    update();
    caption(fig, 'Real embeddings have thousands of dimensions; they are represented here in two dimensions, with positions chosen for illustration. Words used in similar contexts are neighbours; in a model, proximity is most often measured by cosine similarity, which compares the directions of the vectors, whereas the plane simply lets one read distances. Analogies read as displacements: the blue arrow goes from man to woman, and the same arrow, carried over from king, lands near queen; likewise, Paris − France + Italy lands near Rome.');
  };

  /* ---- Outils communs aux figures des chapitres d'économétrie appliquée ---- */
  function resoudre(Am, v) {
    var k = v.length, A = Am.map(function (r, i) { return r.slice().concat([v[i]]); }), i, j, r;
    for (i = 0; i < k; i++) {
      var p = i; for (r = i + 1; r < k; r++) if (Math.abs(A[r][i]) > Math.abs(A[p][i])) p = r;
      var t = A[i]; A[i] = A[p]; A[p] = t;
      for (r = 0; r < k; r++) if (r !== i) { var f = A[r][i] / A[i][i]; for (j = i; j <= k; j++) A[r][j] -= f * A[i][j]; }
    }
    return A.map(function (row, i2) { return row[k] / row[i2]; });
  }
  /* régression binaire par la méthode de Newton : lien 'probit' ou 'logit' */
  function binaire(X, d, lienB) {
    var k = X[0].length, b = new Array(k).fill(0);
    for (var it = 0; it < 30; it++) {
      var g = new Array(k).fill(0), H = [], a, c;
      for (a = 0; a < k; a++) H.push(new Array(k).fill(0));
      X.forEach(function (x, i) {
        var s = 0; for (a = 0; a < k; a++) s += x[a] * b[a];
        var P, w, r;
        if (lienB === 'logit') { P = 1 / (1 + Math.exp(-s)); w = P * (1 - P); r = d[i] - P; }
        else { P = Math.min(Math.max(Phi(s), 1e-10), 1 - 1e-10); var f = phi(s); w = f * f / (P * (1 - P)); r = (d[i] - P) * f / (P * (1 - P)); }
        for (a = 0; a < k; a++) { g[a] += r * x[a]; for (c = 0; c < k; c++) H[a][c] += w * x[a] * x[c]; }
      });
      var pas = resoudre(H, g), m = 0;
      for (a = 0; a < k; a++) { b[a] += pas[a]; m = Math.max(m, Math.abs(pas[a])); }
      if (m < 1e-9) break;
    }
    return b;
  }
  /* projection sur le simplexe (poids positifs de somme 1) */
  function simplexe(v) {
    var u = v.slice().sort(function (a, b) { return b - a; }), s = 0, t = 0;
    for (var i = 0; i < u.length; i++) { s += u[i]; var tt = (s - 1) / (i + 1); if (u[i] - tt > 0) t = tt; }
    return v.map(function (x) { return Math.max(0, x - t); });
  }
  /* poids du contrôle synthétique : moindres carrés sous contrainte, par gradient projeté */
  function poidsSynth(y1b, Y0b) {
    /* comme les poids sont de somme 1, on peut retirer à chaque date la moyenne des témoins : le problème est le même, mais bien mieux conditionné */
    var Y0 = Y0b.map(function (row) { var m = moyenne(row); return row.map(function (v) { return v - m; }); });
    var y1 = y1b.map(function (v, t) { return v - moyenne(Y0b[t]); });
    var T = y1.length, J = Y0[0].length, w = new Array(J).fill(1 / J), L = 0, t, j, l;
    for (j = 0; j < J; j++) for (t = 0; t < T; t++) L += Y0[t][j] * Y0[t][j];
    var pas = 1 / L;
    for (var it = 0; it < 3000; it++) {
      var g = new Array(J).fill(0);
      for (t = 0; t < T; t++) { var e = -y1[t]; for (l = 0; l < J; l++) e += Y0[t][l] * w[l]; for (j = 0; j < J; j++) g[j] += e * Y0[t][j]; }
      w = simplexe(w.map(function (x, k) { return x - pas * g[k]; }));
    }
    return w;
  }
  var PALETTE = [BLEU, ROUGE, VERT, ORANGE, '#7b3fb0', '#0f8a9d'];

  /* ---- Économétrie, chapitre 7 : lois de Poisson et binomiale négative ---- */
  F['poisson-surdispersion'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Probability of zero: Poisson · negative binomial</div><div class="fi-grand" data-z style="font-size:22px"></div><div class="fi-petit">Variance: Poisson · negative binomial</div><div class="fi-grand" data-v style="font-size:22px"></div>');
    var lam = curseur(c, 'Expectation λ', 0.2, 6, 1.5, 0.1);
    var th = curseur(c, 'Parameter θ of the negative binomial', 0.2, 10, 1, 0.1);
    function update() {
      var l = lam.v(), t = th.v(); lam.aff(fr(l, 1)); th.aff(fr(t, 1)); vider(z);
      var K = 12, po = [], nb = [], p = Math.exp(-l), q = Math.pow(t / (t + l), t);
      for (var y = 0; y <= K; y++) { po.push(p); nb.push(q); p = p * l / (y + 1); q = q * (y + t) / (y + 1) * l / (t + l); }
      var hi = Math.max(0.2, Math.ceil((Math.max.apply(null, po.concat(nb)) + 0.02) * 10) / 10);
      var R = repere(z, { x: [-0.7, K + 0.7], y: [0, hi], xt: [0, 2, 4, 6, 8, 10, 12], yt: graduations(0, hi, 4), xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 1); }, xl: 'number of events', label: 'Poisson and negative binomial distributions' });
      R.svg.style.width = '100%';
      var w = (R.X(1) - R.X(0)) * 0.38;
      for (y = 0; y <= K; y++) {
        el('rect', { x: R.X(y) - w, y: R.Y(po[y]), width: w, height: R.Y(0) - R.Y(po[y]), fill: BLEU }, R.g);
        el('rect', { x: R.X(y), y: R.Y(nb[y]), width: w, height: R.Y(0) - R.Y(nb[y]), fill: ORANGE }, R.g);
      }
      c.querySelector('[data-z]').textContent = fr(po[0], 3) + ' · ' + fr(nb[0], 3);
      c.querySelector('[data-v]').textContent = fr(l, 2) + ' · ' + fr(l + l * l / t, 2);
    }
    lien([lam.inp, th.inp], update);
    update();
    caption(fig, 'For the same expectation λ, the blue bars give the probabilities of the Poisson distribution, whose variance equals λ, and the orange bars those of the negative binomial distribution, whose variance equals λ + λ²/θ. The smaller θ, the stronger the heterogeneity: the negative binomial distribution gives more weight to zero and to large values, at the expense of values close to the expectation. As θ increases, it gets closer to the Poisson distribution.');
  };

  /* ---- Économétrie, chapitre 7 : biais de sélection et correction de Heckman ---- */
  F['heckman-selection'] = function (fig) {
    var seed = 21, n = 400;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">OLS slope on the observed persons</div><div class="fi-grand" data-m style="font-size:24px"></div><div class="fi-petit">Slope corrected by the Heckman method</div><div class="fi-grand" data-h style="font-size:24px"></div><div class="fi-petit">True slope: 0.08 · share of observed persons</div><div class="fi-grand" data-p style="font-size:24px"></div>');
    var rho = curseur(c, 'Correlation ρ between the disturbances', -0.9, 0.9, 0.7, 0.1);
    var excl = choixListe(c, 'Exclusion variable', ['yes', 'no']);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var r = rho.v(), ex = +excl.value === 0; rho.aff(fr(r, 1)); vider(z);
      var R0 = S.rng(seed), E = [], Y = [], D = [], Xp = [], Ds = [];
      for (var i = 0; i < n; i++) {
        var e = 8 + 10 * R0.u(), k = R0.u() < 0.5 ? 1 : 0, v = R0.normal(), u = 0.45 * (r * v + Math.sqrt(1 - r * r) * R0.normal());
        var s = ex ? -1.6 + 0.15 * e - 1.2 * k : -2.2 + 0.15 * e;
        E.push(e); Y.push(1 + 0.08 * e + u); D.push(s + v > 0 ? 1 : 0);
        Xp.push(ex ? [1, e, k] : [1, e]); Ds.push(D[i]);
      }
      var g = binaire(Xp, Ds, 'probit'), xs = [], ys = [], xh = [];
      E.forEach(function (e, i2) {
        if (!D[i2]) return;
        var sg = 0; Xp[i2].forEach(function (x, a) { sg += x * g[a]; });
        xs.push([1, e]); ys.push(Y[i2]); xh.push([1, e, phi(sg) / Math.max(Phi(sg), 1e-10)]);
      });
      var bm = mco(xs, ys).b, bh = mco(xh, ys).b;
      var R = repere(z, { x: [7.5, 18.5], y: [0, 4], xt: [8, 10, 12, 14, 16, 18], yt: [0, 1, 2, 3, 4], xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 0); }, xl: 'years of education', label: 'Observed and unobserved wages' });
      R.svg.style.width = '100%';
      E.forEach(function (e, i2) {
        if (D[i2]) el('circle', { cx: R.X(e), cy: R.Y(Y[i2]), r: 2.6, fill: BLEU, opacity: 0.7 }, R.g);
        else el('circle', { cx: R.X(e), cy: R.Y(Y[i2]), r: 2.4, fill: 'none', stroke: '#b9bdc7' }, R.g);
      });
      el('path', { d: chemin([[7.5, 1 + 0.08 * 7.5], [18.5, 1 + 0.08 * 18.5]], R.X, R.Y), stroke: NOIR, 'stroke-width': 2, 'stroke-dasharray': '5 4', fill: 'none' }, R.g);
      el('path', { d: chemin([[7.5, bm[0] + bm[1] * 7.5], [18.5, bm[0] + bm[1] * 18.5]], R.X, R.Y), stroke: ROUGE, 'stroke-width': 2.5, fill: 'none' }, R.g);
      el('path', { d: chemin([[7.5, bh[0] + bh[1] * 7.5], [18.5, bh[0] + bh[1] * 18.5]], R.X, R.Y), stroke: VERT, 'stroke-width': 2.5, fill: 'none' }, R.g);
      c.querySelector('[data-m]').textContent = fr(bm[1], 3);
      c.querySelector('[data-h]').textContent = fr(bh[1], 3);
      c.querySelector('[data-p]').textContent = fr(100 * xs.length / n, 0) + '%';
    }
    lien([rho.inp, excl], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'The logarithm of the potential wage increases with years of education, with a slope of 0.08 (black dashes), but it is observed only for the persons who work (in blue); the grey circles are the potential wages of those who do not work. Participation depends on education, on a disturbance correlated with that of the wage and, if an exclusion variable is included, on the presence of young children. The least squares line on the observed persons (in red) is biased as soon as ρ is not zero; Heckman’s two-step correction (in green) adds the inverse Mills ratio, estimated by a probit, and recovers the true slope. Without an exclusion variable, the correction varies a lot from one sample to another.');
  };

  /* ---- Économétrie, chapitre 7 : variable latente et seuils du logit ordonné ---- */
  F['logit-ordonne-seuils'] = function (fig) {
    var gr = grille(fig), z = zone(gr), c1 = -0.5, c2 = 0.7;
    var c = cotes(gr, '<div class="fi-petit">Probabilities of the three categories</div><div class="fi-petit" style="margin-top:6px">low</div><div class="fi-grand" data-a style="font-size:22px;color:#b3261e"></div><div class="fi-petit">medium</div><div class="fi-grand" data-b style="font-size:22px;color:#d98e04"></div><div class="fi-petit">high</div><div class="fi-grand" data-c style="font-size:22px;color:#2448c7"></div>');
    var ind = curseur(c, 'Index x’b', -3, 3, 0, 0.05);
    function L(t) { return 1 / (1 + Math.exp(-t)); }
    function update() {
      var m = ind.v(); ind.aff(fr(m, 2)); vider(z);
      var R = repere(z, { h: 230, x: [-7, 7], y: [0, 0.27], xt: [-6, -4, -2, 0, 2, 4, 6], yt: [0, 0.1, 0.2], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 1); }, xl: 'latent variable', label: 'Distribution of the latent variable and thresholds' });
      R.svg.style.width = '100%';
      function aire(a, b, coul) {
        var pts = [[a, 0]]; for (var k = 0; k <= 80; k++) { var t = a + (b - a) * k / 80, e = Math.exp(-(t - m)); pts.push([t, e / ((1 + e) * (1 + e))]); }
        pts.push([b, 0]); el('path', { d: chemin(pts, R.X, R.Y) + 'Z', fill: coul, 'fill-opacity': 0.35, stroke: coul }, R.g);
      }
      aire(-7, c1, ROUGE); aire(c1, c2, ORANGE); aire(c2, 7, BLEU);
      [c1, c2].forEach(function (s, k) {
        el('line', { x1: R.X(s), x2: R.X(s), y1: R.Y(0), y2: R.Y(0.26), stroke: NOIR, 'stroke-dasharray': '4 3' }, R.g);
        txt(R.svg, R.X(s) + (k ? 4 : -4), R.Y(0.245), k ? 'c₂' : 'c₁', k ? 'start' : 'end', { fill: NOIR, 'font-size': 13 });
      });
      el('line', { x1: R.X(m), x2: R.X(m), y1: R.Y(0), y2: R.Y(0.25), stroke: GRIS }, R.g);
      var P = [], idx = [];
      for (var k = 0; k <= 120; k++) { var t = -3 + 6 * k / 120; idx.push(t); P.push([L(c1 - t), L(c2 - t) - L(c1 - t), 1 - L(c2 - t)]); }
      var R2 = repere(z, { h: 200, x: [-3, 3], y: [0, 1], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [0, 0.5, 1], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 1); }, xl: 'index x’b', label: 'Probabilities of the categories according to the index' });
      R2.svg.style.width = '100%';
      [ROUGE, ORANGE, BLEU].forEach(function (coul, j) {
        el('path', { d: chemin(idx.map(function (t, k2) { return [t, P[k2][j]]; }), R2.X, R2.Y), stroke: coul, 'stroke-width': 2.5, fill: 'none' }, R2.g);
      });
      el('line', { x1: R2.X(m), x2: R2.X(m), y1: R2.Y(0), y2: R2.Y(1), stroke: GRIS, 'stroke-dasharray': '4 3' }, R2.g);
      var pa = L(c1 - m), pb = L(c2 - m) - pa, pc = 1 - L(c2 - m);
      c.querySelector('[data-a]').textContent = fr(pa, 3);
      c.querySelector('[data-b]').textContent = fr(pb, 3);
      c.querySelector('[data-c]').textContent = fr(pc, 3);
    }
    lien([ind.inp], update);
    update();
    caption(fig, 'At the top, the logistic density of the latent variable, centred on the index x’b, and the thresholds c₁ = −0.5 and c₂ = 0.7: the red, orange and blue areas are the probabilities of low, medium and high satisfaction. At the bottom, these three probabilities as functions of the index. When the index increases, the whole distribution moves to the right: the probability of the high category rises, that of the low category falls, and that of the intermediate category rises then falls. The sign of a coefficient therefore says nothing, on its own, about its effect on an intermediate category.');
  };

  /* ---- Économétrie, chapitre 7 : perte quantile et quantile empirique ---- */
  F['perte-quantile'] = function (fig) {
    var obs = [1, 2, 3, 4, 10];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Empirical quantile of order τ</div><div class="fi-grand" data-q style="font-size:26px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var tau = curseur(c, 'Order τ', 0.05, 0.95, 0.75, 0.05);
    function rho(u, t) { return u * (t - (u < 0 ? 1 : 0)); }
    function update() {
      var t = tau.v(); tau.aff(fr(t, 2)); vider(z);
      var qs = [], Ls = [], mn = Infinity;
      for (var k = 0; k <= 1100; k++) { var q = k / 100, s = 0; obs.forEach(function (y) { s += rho(y - q, t); }); qs.push(q); Ls.push(s); mn = Math.min(mn, s); }
      var arg = qs.filter(function (q, k2) { return Ls[k2] < mn + 1e-9; }), a = arg[0], b = arg[arg.length - 1];
      var hi = Math.ceil(Math.max.apply(null, Ls) + 1);
      var R = repere(z, { h: 250, x: [0, 11], y: [0, hi], xt: [0, 2, 4, 6, 8, 10], yt: graduations(0, hi, 4), xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 0); }, xl: 'q', label: 'Empirical loss as a function of q' });
      R.svg.style.width = '100%';
      el('path', { d: chemin(qs.map(function (q, k2) { return [q, Ls[k2]]; }), R.X, R.Y), stroke: BLEU, 'stroke-width': 2.5, fill: 'none' }, R.g);
      obs.forEach(function (y) { el('circle', { cx: R.X(y), cy: R.Y(0) - 5, r: 4, fill: NOIR }, R.g); });
      el('path', { d: chemin([[a, mn], [b, mn]], R.X, R.Y), stroke: ROUGE, 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round' }, R.g);
      el('circle', { cx: R.X(a), cy: R.Y(mn), r: 5.5, fill: ROUGE }, R.g); el('circle', { cx: R.X(b), cy: R.Y(mn), r: 5.5, fill: ROUGE }, R.g);
      var R2 = repere(z, { h: 170, x: [-3, 3], y: [0, 3], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [0, 1, 2, 3], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'u', label: 'Quantile loss function' });
      R2.svg.style.width = '100%';
      el('path', { d: chemin([[-3, rho(-3, t)], [0, 0], [3, rho(3, t)]], R2.X, R2.Y), stroke: ORANGE, 'stroke-width': 2.5, fill: 'none' }, R2.g);
      c.querySelector('[data-q]').textContent = Math.abs(b - a) < 1e-9 ? fr(a, 0) : fr(a, 0) + ' to ' + fr(b, 0);
      c.querySelector('[data-st]').textContent = Math.abs(b - a) < 1e-9 ? 'The loss is minimal at a single point.' : 'The loss is minimal over a whole interval: the proportion τ falls exactly on an observation.';
    }
    lien([tau.inp], update);
    update();
    caption(fig, 'At the top, the empirical loss L(q), the sum of the ρτ(yi − q) over the five observations 1, 2, 3, 4 and 10 (black dots). It is piecewise linear between two observations, convex, and minimal at the empirical quantile of order τ (in red). At the bottom, the function ρτ: with slope τ for positive deviations and 1 − τ, in absolute value, for negative deviations. For τ = 0.5, the median, 3, is recovered, which does not depend on the extreme value 10.');
  };

  /* ---- Économétrie, chapitre 7 : tirages bootstrap ---- */
  F['bootstrap-tirages'] = function (fig) {
    var X = [12, 15, 17, 18, 21, 22, 24, 26, 29, 33, 41, 58], n = X.length, seed = 5, R0 = S.rng(seed), stats = [], dernier = null;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Statistic on the observed sample</div><div class="fi-grand" data-o style="font-size:22px"></div><div class="fi-petit">Number of bootstrap samples</div><div class="fi-grand" data-b style="font-size:22px"></div><div class="fi-petit">Bootstrap standard deviation · formula</div><div class="fi-grand" data-e style="font-size:22px"></div>');
    var st = choixListe(c, 'Statistic', ['mean', 'median']);
    var un = bouton(c, 'One draw →'), mille = bouton(c, '1,000 draws →');
    un.style.marginRight = '22px';
    function med(a) { var s = a.slice().sort(function (p, q) { return p - q; }), m = s.length; return m % 2 ? s[(m - 1) / 2] : (s[m / 2 - 1] + s[m / 2]) / 2; }
    function stat(a) { return +st.value === 0 ? moyenne(a) : med(a); }
    function tirer() { var cpt = new Array(n).fill(0), a = []; for (var i = 0; i < n; i++) { var j = Math.floor(R0.u() * n); cpt[j]++; a.push(X[j]); } stats.push(stat(a)); dernier = cpt; }
    function update() {
      vider(z);
      var R = repere(z, { h: 130, x: [8, 62], y: [0, 1], xt: [10, 20, 30, 40, 50, 60], yt: [], xf: function (v) { return String(v); }, xl: 'observations (last draw)', label: 'Observations and last bootstrap sample' });
      R.svg.style.width = '100%';
      X.forEach(function (x, j) {
        var k = dernier ? dernier[j] : 1;
        el('circle', { cx: R.X(x), cy: R.Y(0.35), r: 6, fill: k ? BLEU : '#fff', stroke: BLEU, 'stroke-width': 1.5, opacity: k ? 0.35 + 0.65 * Math.min(1, k / 3) : 1 }, R.g);
        if (dernier) txt(R.svg, R.X(x), R.Y(0.35) - 12, '×' + k, 'middle', { fill: k ? NOIR : GRIS, 'font-size': 11 });
      });
      var o = stat(X);
      var R2 = repere(z, { h: 220, x: [10, 42], y: [0, 0.3], xt: [10, 15, 20, 25, 30, 35, 40], yt: [0, 0.1, 0.2, 0.3], xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 1); }, xl: 'bootstrap statistic', label: 'Histogram of the bootstrap statistics' });
      R2.svg.style.width = '100%';
      if (stats.length) histogramme(R2.g, R2.X, R2.Y, stats, 10, 42, 1, BLEU);
      el('line', { x1: R2.X(o), x2: R2.X(o), y1: R2.Y(0), y2: R2.Y(0.3), stroke: ROUGE, 'stroke-width': 2 }, R2.g);
      var sd = stats.length > 1 ? Math.sqrt(varEmp(stats)) : NaN, sig = Math.sqrt(varEmp(X) / n);
      c.querySelector('[data-o]').textContent = fr(o, 2);
      c.querySelector('[data-b]').textContent = stats.length;
      c.querySelector('[data-e]').textContent = (isFinite(sd) ? fr(sd, 2) : '—') + ' · ' + (+st.value === 0 ? fr(sig, 2) : '—');
    }
    st.addEventListener('change', function () { stats = []; tirer(); update(); });
    un.addEventListener('click', function () { tirer(); update(); });
    mille.addEventListener('click', function () { for (var i = 0; i < 1000; i++) tirer(); update(); });
    tirer(); update();
    caption(fig, 'Twelve annual incomes, in thousands of euros, form the observed sample. Each draw forms a bootstrap sample of twelve observations drawn with replacement: the number above each point indicates how many times the observation was drawn, and some were not drawn at all. The histogram gathers the statistics computed on the bootstrap samples; the red line marks the statistic of the observed sample. For the mean, the bootstrap standard deviation gets close to the formula σ/√n; for the median, there is no simple formula, and the bootstrap takes its place.');
  };

  /* ---- Économétrie appliquée : hétérogénéité inobservée dans un panel ---- */
  function donneesPanel(seed, lienAX, sigE, sdX) {
    var R0 = S.rng(seed), N = 6, T = 7, out = [];
    for (var i = 0; i < N; i++) {
      var mu = 0.5 + 0.5 * i, a = 1 + lienAX * mu + 0.15 * R0.normal();
      for (var t = 0; t < T; t++) { var x = mu + (sdX || 0.35) * R0.normal(); out.push({ i: i, x: x, y: a - x + (sigE || 0.15) * R0.normal() }); }
    }
    return out;
  }
  function moyennesInd(D, N) {
    var mx = new Array(N).fill(0), my = new Array(N).fill(0), k = new Array(N).fill(0);
    D.forEach(function (o) { mx[o.i] += o.x; my[o.i] += o.y; k[o.i]++; });
    return { x: mx.map(function (v, i) { return v / k[i]; }), y: my.map(function (v, i) { return v / k[i]; }) };
  }
  F['panel-heterogeneite'] = function (fig) {
    var seed = 31;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Pooled least squares slope</div><div class="fi-grand" data-m style="font-size:24px"></div><div class="fi-petit">Fixed effects slope</div><div class="fi-grand" data-f style="font-size:24px"></div><div class="fi-petit">True slope: −1</div>');
    var lienAX = curseur(c, 'Link between the individual effect and the regressor', -2, 2, 1.6, 0.1);
    var vue = choixListe(c, 'Lines shown', ['both', 'pooled least squares', 'fixed effects']);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var k = lienAX.v(), v = +vue.value; lienAX.aff(fr(k, 1)); vider(z);
      var D = donneesPanel(seed, k), M = moyennesInd(D, 6);
      var m = droiteMCO(D.map(function (o) { return o.x; }), D.map(function (o) { return o.y; }));
      var sxy = 0, sxx = 0; D.forEach(function (o) { var dx = o.x - M.x[o.i]; sxy += dx * (o.y - M.y[o.i]); sxx += dx * dx; });
      var bf = sxy / sxx;
      var ys = D.map(function (o) { return o.y; }), b = bornes(ys, 0.15);
      var R = repere(z, { x: [-0.5, 4.5], y: b, xt: [0, 1, 2, 3, 4], yt: graduations(b[0], b[1], 5), xf: function (x) { return fr(x, 0); }, yf: function (y) { return fr(y, Math.abs(y - Math.round(y)) < 1e-9 ? 0 : 1); }, xl: 'regressor x', label: 'Six individuals observed seven times' });
      R.svg.style.width = '100%';
      D.forEach(function (o) { el('circle', { cx: R.X(o.x), cy: R.Y(o.y), r: 3.4, fill: PALETTE[o.i], opacity: 0.8 }, R.g); });
      if (v !== 1) M.x.forEach(function (mx, i) { var a = M.y[i] - bf * mx; el('path', { d: chemin([[mx - 0.8, a + bf * (mx - 0.8)], [mx + 0.8, a + bf * (mx + 0.8)]], R.X, R.Y), stroke: PALETTE[i], 'stroke-width': 2.2, fill: 'none' }, R.g); });
      if (v !== 2) el('path', { d: chemin([[-0.5, m.a - 0.5 * m.b], [4.5, m.a + 4.5 * m.b]], R.X, R.Y), stroke: NOIR, 'stroke-width': 2.5, 'stroke-dasharray': '6 4', fill: 'none' }, R.g);
      c.querySelector('[data-m]').textContent = fr(m.b, 2);
      c.querySelector('[data-f]').textContent = fr(bf, 2);
    }
    lien([lienAX.inp, vue], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'Six individuals, in different colours, are observed at seven dates. Within each individual, the dependent variable falls by one unit when the regressor increases by one unit; but the individual effect, constant over time, is linked to the mean level of the regressor. The pooled least squares line (black dashes) mixes the two sources of variation, and its slope is biased by the amount Cov(x, α)/Var(x). The fixed effects lines (in colour) have a common slope, estimated on the deviations from the individual means alone: it recovers the true slope, whatever the link between the individual effect and the regressor.');
  };

  /* ---- Économétrie appliquée : quasi-centrage et effets aléatoires ---- */
  F['panel-quasi-centrage'] = function (fig) {
    var seed = 31, lienAX = 1.6;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Slope estimated on the quasi-demeaned data</div><div class="fi-grand" data-b style="font-size:26px"></div><div class="fi-petit">θ of random effects</div><div class="fi-grand" data-t style="font-size:22px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var th = curseur(c, 'Share θ of the individual mean removed', 0, 1, 0, 0.01);
    var bruit = curseur(c, 'Standard deviation of the idiosyncratic disturbance', 0.1, 0.8, 0.4, 0.05);
    var ea = bouton(c, 'Set θ of random effects →');
    var thEA = 0;
    function update() {
      var t = th.v(); th.aff(fr(t, 2)); bruit.aff(fr(bruit.v(), 2)); vider(z);
      var D = donneesPanel(seed, lienAX, bruit.v(), 0.15), M = moyennesInd(D, 6);
      var X = D.map(function (o) { return o.x - t * M.x[o.i]; }), Y = D.map(function (o) { return o.y - t * M.y[o.i]; });
      var m = droiteMCO(X, Y);
      // variances des composantes, estimées sur les résidus intra et inter
      var sxy = 0, sxx = 0; D.forEach(function (o) { var dx = o.x - M.x[o.i]; sxy += dx * (o.y - M.y[o.i]); sxx += dx * dx; });
      var bf = sxy / sxx, se2 = 0; D.forEach(function (o) { var r = (o.y - M.y[o.i]) - bf * (o.x - M.x[o.i]); se2 += r * r; }); se2 /= (D.length - 6 - 1);
      var al = M.x.map(function (mx, i) { return M.y[i] - bf * mx; }), sa2 = Math.max(0, varEmp(al) - se2 / 7);
      thEA = 1 - Math.sqrt(se2 / (se2 + 7 * sa2));
      var R = repere(z, { x: [-1.5, 4.5], y: [-1.5, 4.5], xt: [-1, 0, 1, 2, 3, 4], yt: [-1, 0, 1, 2, 3, 4], xf: function (x) { return fr(x, 0); }, yf: function (y) { return fr(y, 0); }, xl: 'x − θ 𝐱̄ᵢ', label: 'Quasi-demeaned data' });
      R.svg.style.width = '100%';
      D.forEach(function (o, k) { el('circle', { cx: R.X(X[k]), cy: R.Y(Y[k]), r: 3.4, fill: PALETTE[o.i], opacity: 0.8 }, R.g); });
      el('path', { d: chemin([[-1.5, m.a - 1.5 * m.b], [4.5, m.a + 4.5 * m.b]], R.X, R.Y), stroke: NOIR, 'stroke-width': 2.5, fill: 'none' }, R.g);
      c.querySelector('[data-b]').textContent = fr(m.b, 2);
      c.querySelector('[data-t]').textContent = fr(thEA, 2);
      c.querySelector('[data-st]').textContent = t < 0.005 ? 'θ = 0: pooled least squares.' : t > 0.995 ? 'θ = 1: fixed effects.' : 'Between pooled least squares and fixed effects.';
    }
    lien([th.inp, bruit.inp], update);
    ea.addEventListener('click', function () { th.inp.value = Math.round(thEA * 100) / 100; update(); });
    update();
    caption(fig, 'Six individuals are observed at seven dates, as in the previous figure, but the regressor varies little over time for each of them. The data are quasi-demeaned: the fraction θ of the mean of its individual is removed from each observation. For θ = 0, pooled least squares are recovered, biased by the link between individual effect and regressor; for θ = 1, the clouds of the individuals are brought back around the origin and the slope is that of fixed effects. The random effects estimator corresponds to an intermediate value of θ, all the closer to 1 as the variance of the individual effects is large relative to that of the idiosyncratic disturbance. As it wrongly assumes these effects to be independent of the regressor, it keeps part of the bias of pooled least squares, all the larger as θ is far from 1.');
  };

  /* ---- Économétrie appliquée : lire une étude d'événement ---- */
  F['etude-evenement'] = function (fig) {
    var seed = 17;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit" data-st style="font-size:15px;line-height:1.6;color:#16181d"></div>');
    var sc = choixListe(c, 'Situation', ['immediate and stable effect', 'gradual effect', 'anticipation of the reform', 'diverging trends, no effect']);
    var nouveau = bouton(c, 'New sample →');
    var L = [-4, -3, -2, -1, 0, 1, 2, 3];
    var MSG = ['The prior coefficients are zero: the trends are parallel, and the effect appears as soon as the reform takes place.',
      'The prior coefficients are zero, and the effect builds up gradually after the reform.',
      'The prior coefficients are negative: the outcome started to move before the reform, which individuals anticipated, and the subsequent coefficients underestimate the effect.',
      'The prior coefficients already follow a slope, which continues after the reform: the gap does not measure an effect of the policy.'];
    function vrai(l, s) {
      if (s === 0) return l >= 0 ? 1.5 : 0;
      if (s === 1) return l >= 0 ? 0.5 * (l + 1) : 0;
      if (s === 2) return l === -1 ? 0 : l < -1 ? -0.8 : 0.7;
      return 0.3 * (l + 1);
    }
    function update() {
      var s = +sc.value; vider(z);
      var R0 = S.rng(seed + 100 * s);
      var R = repere(z, { x: [-4.6, 3.6], y: [-1.6, 2.8], xt: L, yt: [-1, 0, 1, 2], xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 0); }, xl: 'date relative to the reform', label: 'Coefficients of an event study' });
      R.svg.style.width = '100%';
      el('line', { x1: R.X(-4.6), x2: R.X(3.6), y1: R.Y(0), y2: R.Y(0), stroke: NOIR }, R.g);
      el('line', { x1: R.X(-0.5), x2: R.X(-0.5), y1: R.Y(-1.6), y2: R.Y(2.8), stroke: GRIS, 'stroke-dasharray': '4 4' }, R.g);
      L.forEach(function (l) {
        var v = vrai(l, s), e = l === -1 ? 0 : v + 0.15 * R0.normal(), h = l === -1 ? 0 : 0.4;
        if (h) el('line', { x1: R.X(l), x2: R.X(l), y1: R.Y(e - h), y2: R.Y(e + h), stroke: l < 0 ? ORANGE : BLEU, 'stroke-width': 2 }, R.g);
        el('circle', { cx: R.X(l), cy: R.Y(e), r: 5, fill: l === -1 ? '#fff' : l < 0 ? ORANGE : BLEU, stroke: l < 0 ? ORANGE : BLEU, 'stroke-width': 2 }, R.g);
      });
      c.querySelector('[data-st]').textContent = MSG[s];
    }
    lien([sc], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'Each point is a coefficient δℓ, with its 95% confidence interval, for a date ℓ relative to the reform; date −1 serves as the reference and its coefficient equals 0 by construction. The prior coefficients (in orange) test parallel trends, the subsequent coefficients (in blue) describe the dynamics of the effect. The four situations are simulated.');
  };

  /* ---- Économétrie appliquée : complieurs et estimateur de Wald ---- */
  F['complieurs'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Wald estimator</div><div class="fi-grand" data-w style="font-size:24px"></div><div class="fi-petit">Average effect on the treated</div><div class="fi-grand" data-t style="font-size:24px"></div><div class="fi-petit">Naive comparison of treated and non-treated</div><div class="fi-grand" data-n style="font-size:24px"></div>');
    var pa = curseur(c, 'Share of always-takers', 0, 0.4, 0.1, 0.05);
    var pn = curseur(c, 'Share of never-takers', 0, 0.6, 0.4, 0.05);
    var tc = curseur(c, 'Effect on the compliers', 0, 4, 2, 0.25);
    var ta = curseur(c, 'Effect on the always-takers', 0, 4, 1, 0.25);
    function update() {
      var a = pa.v(), nv = pn.v(), ec = tc.v(), eA = ta.v();
      if (a + nv > 0.9) { nv = Math.round((0.9 - a) * 100) / 100; pn.inp.value = nv; }
      var p = 1 - a - nv; pa.aff(fr(a, 2)); pn.aff(fr(nv, 2)); tc.aff(fr(ec, 2)); ta.aff(fr(eA, 2)); vider(z);
      var y0 = { a: 3, c: 2, n: 1 };
      var W = 480, H = 220, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Types of individuals according to the instrument' }, z);
      svg.style.width = '100%';
      var x0 = 70, larg = 390;
      [[0, 'Z = 0'], [1, 'Z = 1']].forEach(function (g) {
        var y = 40 + g[0] * 90, x = x0;
        txt(svg, x0 - 10, y + 28, g[1], 'end', { fill: NOIR, 'font-size': 14, 'font-weight': 700 });
        [['a', a, 'always', true], ['c', p, 'complieurs', g[0] === 1], ['n', nv, 'never', false]].forEach(function (s) {
          var w = larg * s[1]; if (w <= 0) return;
          el('rect', { x: x, y: y, width: w, height: 46, fill: s[3] ? (s[0] === 'c' ? BLEU : '#1b3591') : '#eef0f4', stroke: s[0] === 'c' ? BLEU : '#9aa0ad', 'stroke-width': 1.5 }, svg);
          if (w > 50) txt(svg, x + w / 2, y + 28, s[2], 'middle', { fill: s[3] ? '#fff' : NOIR, 'font-size': 12 });
          x += w;
        });
      });
      txt(svg, x0, 210, 'Dark rectangles: treated; light rectangles: untreated.', 'start', { fill: GRIS, 'font-size': 12 });
      var wald = p > 0 ? ec : NaN;
      var att = (a * eA + 0.5 * p * ec) / (a + 0.5 * p);
      var m1 = (a * (y0.a + eA) + 0.5 * p * (y0.c + ec)) / (a + 0.5 * p), m0 = (nv * y0.n + 0.5 * p * y0.c) / (nv + 0.5 * p);
      c.querySelector('[data-w]').textContent = fr(wald, 2);
      c.querySelector('[data-t]').textContent = fr(att, 2);
      c.querySelector('[data-n]').textContent = fr(m1 - m0, 2);
    }
    lien([pa.inp, pn.inp, tc.inp, ta.inp], update);
    update();
    caption(fig, 'The instrument Z is assigned at random to half of the population. The always-takers receive the treatment in both groups, the never-takers in neither; only the compliers change treatment with the instrument. Without treatment, the always-takers would have the highest outcome (3), the compliers an intermediate outcome (2) and the never-takers the lowest (1). The Wald estimator relates the difference in mean outcomes between Z = 1 and Z = 0 to the difference in the shares of treated: it exactly recovers the effect on the compliers, whatever the effect on the always-takers. The average effect on the treated, which mixes the two groups, and the naive comparison, biased by selection, differ from it.');
  };

  /* ---- Économétrie appliquée : support commun et appariement sur le score de propension ---- */
  F['score-propension'] = function (fig) {
    var seed = 8, n = 800;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Standardised difference of the characteristic</div><div class="fi-grand" data-d style="font-size:22px"></div><div class="fi-petit">Distinct controls used · maximum reuse</div><div class="fi-grand" data-u style="font-size:22px"></div>');
    var sel = curseur(c, 'Strength of selection on the characteristic', 0.5, 3, 1.5, 0.1);
    var vue = choixListe(c, 'Controls shown', ['before matching', 'after matching']);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var g = sel.v(), apres = +vue.value === 1; sel.aff(fr(g, 1)); vider(z);
      var R0 = S.rng(seed), x = [], d = [], Xr = [];
      for (var i = 0; i < n; i++) { var v = R0.normal(); x.push(v); d.push(R0.u() < 1 / (1 + Math.exp(-(-1.2 + g * v))) ? 1 : 0); Xr.push([1, v]); }
      var b = binaire(Xr, d, 'logit'), p = x.map(function (v) { return 1 / (1 + Math.exp(-(b[0] + b[1] * v))); });
      var T = [], C = [];
      p.forEach(function (s, i2) { (d[i2] ? T : C).push(i2); });
      var poids = new Array(n).fill(0);
      T.forEach(function (t) { var best = C[0]; C.forEach(function (j) { if (Math.abs(p[j] - p[t]) < Math.abs(p[best] - p[t])) best = j; }); poids[best]++; });
      var xT = T.map(function (t) { return x[t]; }), xC = C.map(function (j) { return x[j]; }), echelle = Math.sqrt((varEmp(xT) + varEmp(xC)) / 2);
      function ds(ws) {
        var s0 = 0, w0 = 0;
        C.forEach(function (j) { s0 += ws(j) * x[j]; w0 += ws(j); });
        return (moyenne(xT) - s0 / w0) / echelle;
      }
      var avant = ds(function () { return 1; }), apresD = ds(function (j) { return poids[j]; });
      var W = 480, H = 330, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Distributions of the propensity score' }, z);
      svg.style.width = '100%';
      var ml = 44, mr = 14, y0 = 145, nb = 20, X = function (s) { return ml + s * (W - ml - mr); };
      function hist(liste, poidsF) { var h = new Array(nb).fill(0), tot = 0; liste.forEach(function (i2) { var k = Math.min(nb - 1, Math.floor(p[i2] * nb)); h[k] += poidsF(i2); tot += poidsF(i2); }); return h.map(function (v) { return tot ? v / tot : 0; }); }
      var hT = hist(T, function () { return 1; }), hC = apres ? hist(C, function (j) { return poids[j]; }) : hist(C, function () { return 1; });
      var mx = Math.max.apply(null, hT.concat(hC)) || 1, ech = 125 / mx;
      for (var k = 0; k < nb; k++) {
        el('rect', { x: X(k / nb) + 1, y: y0 - hT[k] * ech, width: (W - ml - mr) / nb - 2, height: hT[k] * ech, fill: ROUGE, 'fill-opacity': 0.6 }, svg);
        el('rect', { x: X(k / nb) + 1, y: y0, width: (W - ml - mr) / nb - 2, height: hC[k] * ech, fill: BLEU, 'fill-opacity': 0.6 }, svg);
      }
      el('line', { x1: ml, x2: W - mr, y1: y0, y2: y0, stroke: NOIR }, svg);
      [0, 0.25, 0.5, 0.75, 1].forEach(function (s) { txt(svg, X(s), y0 + 145, fr(s, 2)); });
      txt(svg, ml, H - 6, apres ? 'In red: treated; in blue: matched controls, with repetitions.' : 'In red: treated; in blue: non-treated.', 'start', { fill: GRIS, 'font-size': 12 });
      var util = poids.filter(function (w) { return w > 0; }).length, maxi = Math.max.apply(null, poids);
      c.querySelector('[data-d]').textContent = fr(apres ? apresD : avant, 2);
      c.querySelector('[data-u]').textContent = util + ' · ' + maxi;
    }
    lien([sel.inp, vue], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'The probability of being treated increases with an observed characteristic, all the faster as selection is strong. The propensity score is estimated by a logistic regression; its distributions are shown for the treated (in red, above the axis) and for the controls (in blue, below). Before matching, the controls are concentrated on low scores and the standardised difference of the characteristic is large. After nearest-neighbour matching, with replacement, the two distributions overlap and the standardised difference becomes small; but when selection is strong, the treated with high scores have only a few comparable controls, reused many times.');
  };

  /* ---- Économétrie appliquée : contrôle synthétique et placebos ---- */
  F['controle-synthetique'] = function (fig) {
    var seed = 3, J = 12, T = 20, T0 = 14;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Estimated effect (mean of the gaps after the policy)</div><div class="fi-grand" data-e style="font-size:24px"></div><div class="fi-petit">Root mean squared gap before the policy</div><div class="fi-grand" data-a style="font-size:22px"></div><div class="fi-petit">Rank of the treated region among the placebos</div><div class="fi-grand" data-r style="font-size:22px"></div>');
    var ef = curseur(c, 'Simulated effect of the policy', -3, 1, -1.5, 0.25);
    var vue = choixListe(c, 'Display', ['trajectories', 'gaps and placebos']);
    var nouveau = bouton(c, 'New sample →');
    var cache = null;
    function simuler() {
      var R0 = S.rng(seed), mu = [], Y = [], t, j;
      for (j = 0; j <= J; j++) mu.push(j === 0 ? 1.5 : 2 * R0.u());
      for (t = 0; t < T; t++) {
        var lam = 0.5 + 2.5 * t / (T - 1), del = 10 + 0.2 * t, row = [];
        for (j = 0; j <= J; j++) row.push(del + lam * mu[j] + 0.2 * R0.normal());
        Y.push(row);
      }
      var gaps = [];
      for (j = 0; j <= J; j++) {
        var autres = [], y1 = [], Y0 = [];
        for (var l = 0; l <= J; l++) if (l !== j) autres.push(l);
        for (t = 0; t < T0; t++) { y1.push(Y[t][j]); Y0.push(autres.map(function (l2) { return Y[t][l2]; })); }
        var w = poidsSynth(y1, Y0);
        gaps.push(Y.map(function (row2) { var s = 0; autres.forEach(function (l2, k) { s += w[k] * row2[l2]; }); return row2[j] - s; }));
      }
      cache = { Y: Y, gaps: gaps };
    }
    function update() {
      var e = ef.v(), v = +vue.value; ef.aff(fr(e, 2)); vider(z);
      if (!cache) simuler();
      var Y = cache.Y, t;
      var tr = Y.map(function (row, t2) { return row[0] + (t2 >= T0 ? e : 0); });
      var gap0 = cache.gaps[0].map(function (g, t2) { return g + (t2 >= T0 ? e : 0); });
      var synth = tr.map(function (y, t2) { return y - gap0[t2]; });
      var moyT = Y.map(function (row) { var s = 0; for (var j = 1; j <= J; j++) s += row[j]; return s / J; });
      function rmse(g, a, b) { var s = 0; for (var k = a; k < b; k++) s += g[k] * g[k]; return Math.sqrt(s / (b - a)); }
      var ratios = cache.gaps.map(function (g, j) { var gg = j === 0 ? gap0 : g; return rmse(gg, T0, T) / rmse(gg, 0, T0); });
      var rang = 1 + ratios.filter(function (r, j) { return j > 0 && r > ratios[0]; }).length;
      if (v === 0) {
        var all = tr.concat(synth, moyT), b = bornes(all, 0.1);
        var R = repere(z, { x: [0.5, T + 0.5], y: b, xt: [1, 5, 10, 15, 20], yt: graduations(b[0], b[1], 5), xf: function (x) { return String(x); }, yf: function (y) { return fr(y, 0); }, xl: 'year', label: 'Treated region, synthetic region and mean of the controls' });
        R.svg.style.width = '100%';
        el('line', { x1: R.X(T0 + 0.5), x2: R.X(T0 + 0.5), y1: R.Y(b[0]), y2: R.Y(b[1]), stroke: GRIS, 'stroke-dasharray': '4 4' }, R.g);
        [[moyT, GRIS, '5 4'], [synth, BLEU, ''], [tr, ROUGE, '']].forEach(function (s) {
          el('path', { d: chemin(s[0].map(function (y, t2) { return [t2 + 1, y]; }), R.X, R.Y), stroke: s[1], 'stroke-width': 2.5, 'stroke-dasharray': s[2], fill: 'none' }, R.g);
        });
      } else {
        var R2 = repere(z, { x: [0.5, T + 0.5], y: [-4, 3], xt: [1, 5, 10, 15, 20], yt: [-4, -2, 0, 2], xf: function (x) { return String(x); }, yf: function (y) { return fr(y, 0); }, xl: 'year', label: 'Gaps from the synthetic region' });
        R2.svg.style.width = '100%';
        el('line', { x1: R2.X(0.5), x2: R2.X(T + 0.5), y1: R2.Y(0), y2: R2.Y(0), stroke: NOIR }, R2.g);
        el('line', { x1: R2.X(T0 + 0.5), x2: R2.X(T0 + 0.5), y1: R2.Y(-4), y2: R2.Y(3), stroke: GRIS, 'stroke-dasharray': '4 4' }, R2.g);
        cache.gaps.forEach(function (g, j) { if (j) el('path', { d: chemin(g.map(function (y, t2) { return [t2 + 1, y]; }), R2.X, R2.Y), stroke: '#b9bdc7', 'stroke-width': 1.2, fill: 'none' }, R2.g); });
        el('path', { d: chemin(gap0.map(function (y, t2) { return [t2 + 1, y]; }), R2.X, R2.Y), stroke: ROUGE, 'stroke-width': 2.8, fill: 'none' }, R2.g);
      }
      var eff = 0; for (t = T0; t < T; t++) eff += gap0[t]; eff /= (T - T0);
      c.querySelector('[data-e]').textContent = fr(eff, 2);
      c.querySelector('[data-a]').textContent = fr(rmse(gap0, 0, T0), 2);
      c.querySelector('[data-r]').textContent = rang + ' / ' + (J + 1);
    }
    lien([ef.inp, vue], update);
    nouveau.addEventListener('click', function () { seed = graine(); cache = null; update(); });
    update();
    caption(fig, 'Thirteen regions are simulated over twenty years according to a factor model whose effect grows over time; the treated region (in red), highly exposed to the factor, adopts a policy from year 15. The synthetic region (in blue), a weighted average of the twelve control regions, reproduces its trajectory before the policy, whereas the simple mean of the controls (grey dashes) grows more slowly. The second display shows the gap between each region and its synthetic region: in red for the treated region, in grey for the placebos, which fictitiously treat each control region. The treated region stands out from the placebos all the more clearly as the effect is large.');
  };

  /* ---- Économétrie : test CUSUM sur les résidus récursifs ---- */
  F['cusum'] = function (fig) {
    var seed = 6, n = 60, K = 2;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">First exit from the 5% band</div><div class="fi-grand" data-s style="font-size:24px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var delta = curseur(c, 'Change in the slope at the break', -1, 1, 0.5, 0.05);
    var date = curseur(c, 'Date of the break', 10, 55, 30, 1);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var d = delta.v(), tau = date.v(); delta.aff(fr(d, 2)); date.aff(String(tau)); vider(z);
      var R0 = S.rng(seed), x = [], y = [], t, w = [];
      for (t = 1; t <= n; t++) { var xx = 10 * R0.u(); x.push(xx); y.push(2 + (t > tau ? 1 + d : 1) * xx + R0.normal()); }
      for (t = K; t < n; t++) {
        var s0 = t, s1 = 0, s2 = 0, sy = 0, sxy = 0;
        for (var i = 0; i < t; i++) { s1 += x[i]; s2 += x[i] * x[i]; sy += y[i]; sxy += x[i] * y[i]; }
        var det = s0 * s2 - s1 * s1, b1 = (s0 * sxy - s1 * sy) / det, b0 = (sy - b1 * s1) / s0;
        var q = (s2 - 2 * s1 * x[t] + s0 * x[t] * x[t]) / det;
        w.push((y[t] - b0 - b1 * x[t]) / Math.sqrt(1 + q));
      }
      var sig = Math.sqrt(varEmp(w) * w.length / (w.length - 1)), W = [], cum = 0;
      w.forEach(function (v) { cum += v / sig; W.push(cum); });
      var a = 0.948, rac = Math.sqrt(n - K), borne = function (tt) { return a * (rac + 2 * (tt - K) / rac); };
      var hi = Math.max(borne(n) + 2, Math.max.apply(null, W.map(Math.abs)) + 2), sortie = null;
      W.forEach(function (v, k) { var tt = k + K + 1; if (sortie === null && Math.abs(v) > borne(tt)) sortie = tt; });
      var R = repere(z, { x: [K, n], y: [-hi, hi], xt: [10, 20, 30, 40, 50, 60], yt: graduations(-hi, hi, 5), xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 0); }, xl: 'date t', label: 'Cumulative sum of the recursive residuals' });
      R.svg.style.width = '100%';
      el('path', { d: chemin([[K, borne(K)], [n, borne(n)], [n, -borne(n)], [K, -borne(K)]], R.X, R.Y) + 'Z', fill: 'rgba(36,72,199,.07)', stroke: 'none' }, R.g);
      [1, -1].forEach(function (sg) { el('path', { d: chemin([[K, sg * borne(K)], [n, sg * borne(n)]], R.X, R.Y), stroke: BLEU, 'stroke-width': 1.5, 'stroke-dasharray': '5 4', fill: 'none' }, R.g); });
      el('line', { x1: R.X(K), x2: R.X(n), y1: R.Y(0), y2: R.Y(0), stroke: '#c9ccd4' }, R.g);
      el('line', { x1: R.X(tau + 0.5), x2: R.X(tau + 0.5), y1: R.Y(-hi), y2: R.Y(hi), stroke: GRIS, 'stroke-dasharray': '3 4' }, R.g);
      el('path', { d: chemin(W.map(function (v, k) { return [k + K + 1, v]; }), R.X, R.Y), stroke: ROUGE, 'stroke-width': 2.5, fill: 'none' }, R.g);
      if (sortie !== null) el('circle', { cx: R.X(sortie), cy: R.Y(W[sortie - K - 1]), r: 5, fill: ROUGE }, R.g);
      c.querySelector('[data-s]').textContent = sortie === null ? 'none' : 't = ' + sortie;
      c.querySelector('[data-st]').textContent = sortie === null ? 'The path stays within the band: stability is not rejected.' : 'The path leaves the band: stability is rejected at the 5% level.';
    }
    lien([delta.inp, date.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'We simulate sixty observations of Y = 2 + b x + u, where the slope b equals 1 up to the break date (grey vertical line), then changes by the chosen amount. The red curve is the cumulative sum of the normalised recursive residuals; the blue lines delimit the Brown, Durbin and Evans band at the 5% level. Without a break, the curve wanders around zero; after a break, the forecasts based on the old slope are always wrong in the same direction and the curve drifts. A small or late break may stay within the band.');
  };

  /* ---- Data mining : dépendance partielle et courbes individuelles ---- */
  F['dependance-partielle'] = function (fig) {
    var seed = 14, n = 30;
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Slope of the partial dependence</div><div class="fi-grand" data-d style="font-size:24px"></div><div class="fi-petit">Slopes of the individual curves of the two groups</div><div class="fi-grand" data-g style="font-size:22px"></div><div class="fi-petit" data-st style="margin-top:6px"></div>');
    var moy = curseur(c, 'Common effect of the variable', -0.4, 0.4, 0, 0.05);
    var inter = curseur(c, 'Interaction with the group', 0, 0.6, 0.4, 0.05);
    var nouveau = bouton(c, 'New sample →');
    function update() {
      var b = moy.v(), k = inter.v(); moy.aff(fr(b, 2)); inter.aff(fr(k, 2)); vider(z);
      var R0 = S.rng(seed), ind = [];
      for (var i = 0; i < n; i++) ind.push({ g: R0.u() < 0.5 ? -1 : 1, c: 5 + 1.2 * R0.normal() });
      var R = repere(z, { x: [0, 10], y: [-4, 14], xt: [0, 2, 4, 6, 8, 10], yt: [-4, 0, 4, 8, 12], xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 0); }, xl: 'value z of the variable', label: 'Individual curves and partial dependence' });
      R.svg.style.width = '100%';
      ind.forEach(function (o) {
        var pente = b + k * o.g;
        el('path', { d: chemin([[0, o.c - 5 * pente], [10, o.c + 5 * pente]], R.X, R.Y), stroke: o.g > 0 ? BLEU : ROUGE, 'stroke-width': 1.2, opacity: 0.45, fill: 'none' }, R.g);
      });
      var cm = moyenne(ind.map(function (o) { return o.c; })), pm = b + k * moyenne(ind.map(function (o) { return o.g; }));
      el('path', { d: chemin([[0, cm - 5 * pm], [10, cm + 5 * pm]], R.X, R.Y), stroke: NOIR, 'stroke-width': 3.5, fill: 'none' }, R.g);
      c.querySelector('[data-d]').textContent = fr(pm, 2);
      c.querySelector('[data-g]').textContent = fr(b - k, 2) + ' · ' + fr(b + k, 2);
      c.querySelector('[data-st]').textContent = k < 0.025 ? 'Without interaction, the individual curves are parallel: the partial dependence summarises the effect well.' : Math.abs(pm) < 0.1 ? 'The partial dependence is almost flat, whereas the variable has a strong effect, of opposite sign in the two groups.' : 'The individual curves are not parallel: the partial dependence gives only their mean.';
    }
    lien([moy.inp, inter.inp], update);
    nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'For each individual, the simulated model predicts a value that varies linearly with the variable studied, with a slope equal to the common effect, increased by the interaction for the individuals of the first group (in blue) and decreased by as much for those of the second (in red); a constant specific to each individual sums up their other variables. The thin curves are the individual curves of thirty individuals, the black curve their mean, the partial dependence. With an interaction and a zero common effect, the partial dependence is almost flat, whereas the variable matters a great deal for each individual.');
  };

  /* ---- Chapitre 3 : le plan de régression en trois dimensions ---- */
  F['plan-regression'] = function (fig) {
    var gr = grille(fig);
    var svg = el('svg', { viewBox: '0 0 480 330', class: 'fi-graphe', role: 'img', 'aria-label': 'Scatter plot and regression plane in three dimensions' }, gr);
    var c = cotes(gr, '<div class="fi-petit">Estimated plane</div><div class="fi-grand" data-eq style="font-size:17px;line-height:1.35"></div><div class="fi-petit">R²</div><div class="fi-grand" data-r2 style="font-size:24px"></div>');
    var cb1 = curseur(c, 'True value of b₁', -2, 2, 1, 0.1), cb2 = curseur(c, 'True value of b₂', -2, 2, -1, 0.1), cs = curseur(c, 'Standard deviation of the disturbances', 0.2, 3, 1, 0.1);
    var etat = { theta: -0.62, phi: 0.42 };
    var n = 40, R0 = S.rng(23), X1 = [], X2 = [], E = [], i;
    for (i = 0; i < n; i++) { X1.push(-2 + 4 * R0.u()); X2.push(-2 + 4 * R0.u()); E.push(R0.normal()); }
    var g = el('g', {}, svg);
    function signe(v, d) { return (v < 0 ? ' − ' : ' + ') + fr(Math.abs(v), d); }
    function dessine() {
      vider(g);
      var b1 = cb1.v(), b2 = cb2.v(), s = cs.v();
      var Y = X1.map(function (x, k) { return 2 + b1 * x + b2 * X2[k] + s * E[k]; });
      var m = mco(X1.map(function (x, k) { return [1, x, X2[k]]; }), Y), b = m.b;
      var P = projection3d(etat.theta, etat.phi, 46, 240, 182);
      var W = function (x1, x2, y) { return P([x1, Math.max(-11, Math.min(15, y - 2)) / 3.4, x2]); };
      var bas = -8;
      /* sol, axes */
      el('path', { d: pts2d([W(-2, -2, bas), W(2, -2, bas), W(2, 2, bas), W(-2, 2, bas)]) + 'Z', fill: '#f6f7f9', stroke: '#e7e9ee' }, g);
      var o = W(-2, -2, bas), a1 = W(2.5, -2, bas), a2 = W(-2, 2.5, bas), a3 = W(-2, -2, 13);
      el('line', { x1: o[0], y1: o[1], x2: a1[0], y2: a1[1], stroke: GRIS }, g); txt(g, a1[0] + 4, a1[1] + 4, 'X₁', 'start', { fill: NOIR });
      el('line', { x1: o[0], y1: o[1], x2: a2[0], y2: a2[1], stroke: GRIS }, g); txt(g, a2[0] + 4, a2[1] + 4, 'X₂', 'start', { fill: NOIR });
      el('line', { x1: o[0], y1: o[1], x2: a3[0], y2: a3[1], stroke: GRIS }, g); txt(g, a3[0], a3[1] - 6, 'Y', 'middle', { fill: NOIR });
      function f(x1, x2) { return b[0] + b[1] * x1 + b[2] * x2; }
      /* éléments à dessiner, du plus lointain au plus proche */
      var objets = [];
      for (var t = -2; t <= 2.001; t += 1) {
        objets.push({ z: (W(t, 0, f(t, 0))[2]), d: pts2d([W(t, -2, f(t, -2)), W(t, 2, f(t, 2))]), plan: true });
        objets.push({ z: (W(0, t, f(0, t))[2]), d: pts2d([W(-2, t, f(-2, t)), W(2, t, f(2, t))]), plan: true });
      }
      X1.forEach(function (x, k) {
        var p = W(x, X2[k], Y[k]), q = W(x, X2[k], f(x, X2[k])), dessus = Y[k] >= f(x, X2[k]);
        objets.push({ z: p[2], p: p, q: q, c: dessus ? BLEU : ROUGE });
      });
      var coins = [W(-2, -2, f(-2, -2)), W(2, -2, f(2, -2)), W(2, 2, f(2, 2)), W(-2, 2, f(-2, 2))];
      el('path', { d: pts2d(coins) + 'Z', fill: 'rgba(31,122,77,.10)', stroke: VERT, 'stroke-width': 1.5 }, g);
      objets.sort(function (u, v) { return u.z - v.z; }).forEach(function (ob) {
        if (ob.plan) { el('path', { d: ob.d, stroke: VERT, 'stroke-width': 0.8, 'stroke-opacity': 0.6, fill: 'none' }, g); return; }
        el('line', { x1: ob.p[0], y1: ob.p[1], x2: ob.q[0], y2: ob.q[1], stroke: ob.c, 'stroke-width': 1.2, 'stroke-opacity': 0.8 }, g);
        el('circle', { cx: ob.p[0], cy: ob.p[1], r: 3, fill: ob.c }, g);
      });
      c.querySelector('[data-eq]').textContent = 'Ŷ = ' + fr(b[0], 2) + signe(b[1], 2) + ' X₁' + signe(b[2], 2) + ' X₂';
      c.querySelector('[data-r2]').textContent = fr(1 - m.scr / m.sct, 3);
      cb1.aff(fr(b1, 1)); cb2.aff(fr(b2, 1)); cs.aff(fr(s, 1));
    }
    glisser(svg, etat, dessine);
    lien([cb1.inp, cb2.inp, cs.inp], dessine); dessine();
    caption(fig, 'Forty observations drawn from the model Y = 2 + b₁X₁ + b₂X₂ + u. With two regressors, least squares fit a plane, in green: b₁ is its slope in the direction of X₁, with X₂ held fixed, and b₂ its slope in the direction of X₂. Each segment joins an observation to the estimated plane: it is its residual, in blue above the plane and in red below; the plane minimises the sum of the squares of these segments. Drag the chart to rotate it.');
  };

  /* ---- Chapitre 3 : levier et distance de Mahalanobis ---- */
  F['levier-mahalanobis'] = function (fig) {
    var n = 30, seed = 5, pt = [1.4, -1.2], Z1 = [], Z2 = [], drag = false, i;
    var gr = grille(fig);
    var R = repere(gr, { w: 360, h: 340, x: [-3.5, 3.5], y: [-3.5, 3.5], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [-3, -2, -1, 0, 1, 2, 3], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'X₁', yl: 'X₂', label: 'Cloud of regressors and curves of equal leverage' });
    var c = cotes(gr, '<div class="fi-petit">Leverage of the red point</div><div class="fi-grand" data-h style="color:#b3261e;font-size:26px"></div><div class="fi-petit">Threshold 2(k + 1)/n</div><div class="fi-grand" data-s style="font-size:22px"></div><div class="fi-petit">Euclidean distance to the centre of the cloud</div><div class="fi-grand" data-d style="font-size:22px"></div><div class="fi-petit" data-cas style="margin-top:6px"></div>');
    var rr = curseur(c, 'Correlation between X₁ and X₂', 0, 0.95, 0.8, 0.05), nouveau = bouton(c, 'New sample →');
    var e1 = el('path', { fill: 'rgba(36,72,199,.06)', stroke: BLEU, 'stroke-width': 1.6, 'stroke-dasharray': '6 4' }, R.g);
    var e0 = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 1, 'stroke-opacity': 0.55 }, R.g);
    var nuage = []; for (i = 0; i < n; i++) nuage.push(el('circle', { r: 3, fill: NOIR, 'fill-opacity': 0.55 }, R.g));
    var rouge = el('circle', { r: 7, fill: ROUGE, stroke: '#fff', 'stroke-width': 2 }, R.svg);
    function tirer() { var R2 = S.rng(seed); Z1 = []; Z2 = []; for (var k = 0; k < n; k++) { Z1.push(R2.normal()); Z2.push(R2.normal()); } }
    function ellipse(m1, m2, L, cc) {
      if (cc <= 0) return '';
      var r = Math.sqrt(cc), pts = [];
      for (var a = 0; a <= 64; a++) {
        var u = Math.cos(2 * Math.PI * a / 64), v = Math.sin(2 * Math.PI * a / 64);
        pts.push([m1 + r * L[0][0] * u, m2 + r * (L[1][0] * u + L[1][1] * v)]);
      }
      return chemin(pts, R.X, R.Y) + 'Z';
    }
    function update() {
      var r = rr.v(), x1 = Z1, x2 = Z2.map(function (z, k) { return r * Z1[k] + Math.sqrt(1 - r * r) * z; });
      var m1 = moyenne(x1), m2 = moyenne(x2), s11 = 0, s12 = 0, s22 = 0;
      x1.forEach(function (v, k) { var d1 = v - m1, d2 = x2[k] - m2; s11 += d1 * d1; s12 += d1 * d2; s22 += d2 * d2; nuage[k].setAttribute('cx', R.X(v)); nuage[k].setAttribute('cy', R.Y(x2[k])); });
      var det = s11 * s22 - s12 * s12, i11 = s22 / det, i12 = -s12 / det, i22 = s11 / det;
      var L = [[Math.sqrt(s11), 0], [s12 / Math.sqrt(s11), Math.sqrt(s22 - s12 * s12 / s11)]];
      var d1 = pt[0] - m1, d2 = pt[1] - m2, q = 1 / n + d1 * d1 * i11 + 2 * d1 * d2 * i12 + d2 * d2 * i22, h = q / (1 + q);
      var N = n + 1, seuil = 2 * 3 / N, hm = 3 / N;
      e1.setAttribute('d', ellipse(m1, m2, L, seuil / (1 - seuil) - 1 / n));
      e0.setAttribute('d', ellipse(m1, m2, L, hm / (1 - hm) - 1 / n));
      rouge.setAttribute('cx', R.X(pt[0])); rouge.setAttribute('cy', R.Y(pt[1]));
      c.querySelector('[data-h]').textContent = fr(h, 3);
      c.querySelector('[data-s]').textContent = fr(seuil, 3);
      c.querySelector('[data-d]').textContent = fr(Math.sqrt(d1 * d1 + d2 * d2), 2);
      c.querySelector('[data-cas]').textContent = h > seuil ? 'The red point has high leverage: it lies outside the dashed ellipse.' : 'The red point does not have high leverage according to the 2(k + 1)/n rule.';
      rr.aff(fr(r, 2));
    }
    function versDonnees(e) {
      var p = R.svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY;
      var q = p.matrixTransform(R.svg.getScreenCTM().inverse());
      return [Math.max(-3.4, Math.min(3.4, -3.5 + (q.x - R.ml) / (R.w - R.ml - R.mr) * 7)), Math.max(-3.4, Math.min(3.4, -3.5 + (R.h - R.mb - q.y) / (R.h - R.mt - R.mb) * 7))];
    }
    R.svg.style.touchAction = 'pan-y'; R.svg.style.cursor = 'crosshair';
    R.svg.addEventListener('pointerdown', function (e) { drag = true; R.svg.setPointerCapture(e.pointerId); pt = versDonnees(e); update(); });
    R.svg.addEventListener('pointermove', function (e) { if (drag) { pt = versDonnees(e); update(); } });
    R.svg.addEventListener('pointerup', function () { drag = false; }); R.svg.addEventListener('pointercancel', function () { drag = false; });
    lien([rr.inp], update); nouveau.addEventListener('click', function () { seed = graine(); tirer(); update(); });
    tirer(); update();
    caption(fig, 'Thirty observations of two correlated regressors, in black, and one additional observation, in red, which can be moved by clicking or dragging it. Its leverage depends only on the position of its regressors: it increases with its distance to the centre of the cloud, measured by the Mahalanobis metric, which takes the correlations into account. Curves of equal leverage are therefore ellipses stretched along the direction of the cloud: in a thin line, the mean leverage (k + 1)/n; dashed, the threshold 2(k + 1)/n. A point close to the centre that breaks the correlation between X₁ and X₂ can have a much higher leverage than a more distant point lying along the axis of the cloud.');
  };

  /* ---- Chapitre 3 : théorème de Frisch-Waugh-Lovell et raisonnement « toutes choses égales par ailleurs » ---- */
  F['frisch-waugh'] = function (fig) {
    var n = 120, R0 = S.rng(41), Z1 = [], Z2 = [], E = [], partiel = true, i;
    for (i = 0; i < n; i++) { Z1.push(R0.normal()); Z2.push(R0.normal()); E.push(R0.normal()); }
    var gr = grille(fig);
    var R = repere(gr, { x: [-3.5, 3.5], y: [-9, 9], xt: [-3, -2, -1, 0, 1, 2, 3], yt: [-8, -4, 0, 4, 8], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'X₁', yl: 'Y', label: 'Raw and partial scatter plots of Y against X₁' });
    var pts = []; for (i = 0; i < n; i++) pts.push(el('circle', { r: 3, 'fill-opacity': 0.55 }, R.g));
    var ligne = el('line', { 'stroke-width': 2.5 }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Slope of the simple regression of Y on X₁</div><div class="fi-grand" data-s style="color:#b3261e;font-size:24px"></div><div class="fi-petit">Slope of the partial scatter plot</div><div class="fi-grand" data-p style="color:#2448c7;font-size:24px"></div><div class="fi-petit">Coefficient of X₁ in the multiple model</div><div class="fi-grand" data-m style="color:#1f7a4d;font-size:24px"></div><div class="fi-petit">True value: 1</div>');
    var cb2 = curseur(c, 'Effect b₂ of X₂', -2, 2, 1.5, 0.1), rho = curseur(c, 'Correlation between X₁ and X₂', -0.9, 0.9, 0.7, 0.05);
    var bascule = bouton(c, 'Show the raw scatter plot');
    function update() {
      var r = rho.v(), bb = cb2.v();
      var X2 = Z1.map(function (z, k) { return r * z + Math.sqrt(1 - r * r) * Z2[k]; });
      var Y = Z1.map(function (z, k) { return z + bb * X2[k] + E[k]; });
      var d = droiteMCO(Z1, Y), m = mco(Z1.map(function (z, k) { return [1, z, X2[k]]; }), Y);
      var dx = droiteMCO(X2, Z1), dy = droiteMCO(X2, Y);
      var rx = Z1.map(function (z, k) { return z - dx.a - dx.b * X2[k]; }), ry = Y.map(function (y, k) { return y - dy.a - dy.b * X2[k]; });
      var dp = droiteMCO(rx, ry), xs = partiel ? rx : Z1, ys = partiel ? ry : Y, dd = partiel ? dp : d, col = partiel ? BLEU : ROUGE;
      xs.forEach(function (v, k) { pts[k].setAttribute('cx', R.X(v)); pts[k].setAttribute('cy', R.Y(ys[k])); pts[k].setAttribute('fill', col); });
      ligne.setAttribute('stroke', col);
      ligne.setAttribute('x1', R.X(-3.5)); ligne.setAttribute('x2', R.X(3.5)); ligne.setAttribute('y1', R.Y(dd.a - 3.5 * dd.b)); ligne.setAttribute('y2', R.Y(dd.a + 3.5 * dd.b));
      c.querySelector('[data-s]').textContent = fr(d.b, 3); c.querySelector('[data-p]').textContent = fr(dp.b, 3); c.querySelector('[data-m]').textContent = fr(m.b[1], 3);
      cb2.aff(fr(bb, 1)); rho.aff(fr(r, 2));
    }
    bascule.addEventListener('click', function () { partiel = !partiel; bascule.textContent = partiel ? 'Show the raw scatter plot' : 'Show the partial scatter plot'; update(); });
    lien([cb2.inp, rho.inp], update); update();
    caption(fig, 'One hundred and twenty observations of the model Y = X₁ + b₂X₂ + u. The raw scatter plot, in red, shows Y against X₁: its slope mixes the effect of X₁ with that of X₂ as soon as the two regressors are correlated. The partial scatter plot, in blue, shows the residual of the regression of Y on X₂ against the residual of the regression of X₁ on X₂: what X₂ explains has been removed from both variables. Its slope is exactly the coefficient of X₁ in the multiple model, whatever the values chosen (Frisch-Waugh-Lovell theorem): this is the precise sense in which this coefficient measures the effect of X₁ all else being equal.');
  };

  /* ---- Chapitre 3 : critères d'information ---- */
  F['criteres-information'] = function (fig) {
    var KMAX = 10, NMAX = 400, seed = 3, X = [], E = [], i;
    var gr = grille(fig);
    var R = repere(gr, { x: [0.5, KMAX + 0.5], y: [0, 30], xt: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], yt: [0, 10, 20, 30], xf: function (v) { return String(v); }, yf: function (v) { return fr(v, 0); }, xl: 'number k of regressors', yl: 'gap to the minimum', label: 'AIC and BIC against the number of regressors retained' });
    var cA = el('path', { fill: 'none', stroke: ORANGE, 'stroke-width': 2.5 }, R.g), cB = el('path', { fill: 'none', stroke: BLEU, 'stroke-width': 2.5 }, R.g);
    var pA = el('circle', { r: 7, fill: ORANGE }, R.svg), pB = el('circle', { r: 5, fill: BLEU }, R.svg);
    var c = cotes(gr, '<div class="fi-petit">Number of regressors retained by the AIC</div><div class="fi-grand" data-a style="color:#d98e04;font-size:26px"></div><div class="fi-petit">by the BIC</div><div class="fi-grand" data-b style="color:#2448c7;font-size:26px"></div><div class="fi-petit">by the adjusted R²</div><div class="fi-grand" data-r style="font-size:26px"></div><div class="fi-petit">Regressors with an effect: X₁, X₂ and X₃</div>');
    var cn = curseur(c, 'Number of observations n', 20, NMAX, 60, 10), cb3 = curseur(c, 'Effect b₃ of X₃', 0, 1, 0.25, 0.05), nouveau = bouton(c, 'New data →');
    function tirer() {
      var R2 = S.rng(seed); X = []; E = [];
      for (var k = 0; k < NMAX; k++) { var row = []; for (var j = 0; j < KMAX; j++) row.push(R2.normal()); X.push(row); E.push(R2.normal()); }
    }
    function argmin(a) { var b = 0; a.forEach(function (v, k) { if (v < a[b]) b = k; }); return b; }
    function update() {
      var n = cn.v(), b3 = cb3.v(), Y = [], aic = [], bic = [], ra = [], k;
      for (i = 0; i < n; i++) Y.push(1 + X[i][0] + 0.5 * X[i][1] + b3 * X[i][2] + E[i]);
      for (k = 1; k <= KMAX; k++) {
        var m = mco(X.slice(0, n).map(function (row) { return [1].concat(row.slice(0, k)); }), Y), K = k + 1;
        aic.push(n * Math.log(m.scr / n) + 2 * K); bic.push(n * Math.log(m.scr / n) + K * Math.log(n));
        ra.push(1 - (m.scr / (n - K)) / (m.sct / (n - 1)));
      }
      var ia = argmin(aic), ib = argmin(bic), ir = argmin(ra.map(function (v) { return -v; }));
      cA.setAttribute('d', chemin(aic.map(function (v, k2) { return [k2 + 1, v - aic[ia]]; }), R.X, R.Y));
      cB.setAttribute('d', chemin(bic.map(function (v, k2) { return [k2 + 1, v - bic[ib]]; }), R.X, R.Y));
      pA.setAttribute('cx', R.X(ia + 1)); pA.setAttribute('cy', R.Y(0)); pB.setAttribute('cx', R.X(ib + 1)); pB.setAttribute('cy', R.Y(0));
      c.querySelector('[data-a]').textContent = ia + 1; c.querySelector('[data-b]').textContent = ib + 1; c.querySelector('[data-r]').textContent = ir + 1;
      cn.aff(n); cb3.aff(fr(b3, 2));
    }
    lien([cn.inp, cb3.inp], update); nouveau.addEventListener('click', function () { seed = graine(); tirer(); update(); });
    tirer(); update();
    caption(fig, 'Data simulated from Y = 1 + X₁ + 0.5 X₂ + b₃X₃ + u; regressors X₄ to X₁₀ have no effect. Nested models retaining the first k regressors are compared, and the gap of each criterion to its minimum value is plotted: AIC in orange, BIC in blue. Each criterion retains the model that minimises it, marked by a disc. The BIC, which penalises each coefficient by ln(n) instead of 2, chooses more parsimonious models: it more often discards useless regressors, but also, when n is small, a real but weak effect such as that of X₃.');
  };

  /* =====================================================================
     Décembre 2026 : IA responsable et analyse factorielle
     ===================================================================== */
  /* valeurs propres d'une matrice symétrique (méthode de Jacobi), par ordre décroissant */
  function valeursPropres(M) {
    var n = M.length, A = M.map(function (r) { return r.slice(); }), it, p, q, i;
    for (it = 0; it < 100; it++) {
      var off = 0;
      for (p = 0; p < n; p++) for (q = p + 1; q < n; q++) off += A[p][q] * A[p][q];
      if (off < 1e-20) break;
      for (p = 0; p < n; p++) for (q = p + 1; q < n; q++) {
        if (Math.abs(A[p][q]) < 1e-15) continue;
        var th = (A[q][q] - A[p][p]) / (2 * A[p][q]);
        var t = (th >= 0 ? 1 : -1) / (Math.abs(th) + Math.sqrt(th * th + 1)), c = 1 / Math.sqrt(t * t + 1), s = t * c;
        for (i = 0; i < n; i++) { var aip = A[i][p], aiq = A[i][q]; A[i][p] = c * aip - s * aiq; A[i][q] = s * aip + c * aiq; }
        for (i = 0; i < n; i++) { var api = A[p][i], aqi = A[q][i]; A[p][i] = c * api - s * aqi; A[q][i] = s * api + c * aqi; }
      }
    }
    return A.map(function (r, k) { return r[k]; }).sort(function (a, b) { return b - a; });
  }

  /* ---- IA responsable : seuils de décision et critères d'équité ---- */
  F['equite-seuils'] = function (fig) {
    var P = [0.5, 0.3], NOMS = ['Group A', 'Group B'];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div data-tab></div><div class="fi-petit" style="margin-top:8px">Disparate impact ratio</div><div class="fi-grand" data-r style="font-size:24px"></div><div class="fi-petit" data-m style="margin-top:6px"></div>');
    var sA = curseur(c, 'Threshold of group A', -2, 2, 0, 0.05), sB = curseur(c, 'Threshold of group B', -2, 2, 0, 0.05);
    var b1 = bouton(c, 'Same threshold for both groups →'), b2 = bouton(c, 'Same positive predictive value →'), b3 = bouton(c, 'Same selection rate →');
    function m(t, p) { var tvp = 1 - Phi(t - 1), tfp = 1 - Phi(t + 1), sel = p * tvp + (1 - p) * tfp; return { tvp: tvp, tfp: tfp, sel: sel, vpp: sel > 0 ? p * tvp / sel : 0 }; }
    function cherche(f, cible) { var lo = -4, hi = 4; for (var k = 0; k < 60; k++) { var mid = (lo + hi) / 2; if ((f(mid) - cible) * (f(lo) - cible) > 0) lo = mid; else hi = mid; } return (lo + hi) / 2; }
    function update() {
      var T = [sA.v(), sB.v()], Mq = [m(T[0], P[0]), m(T[1], P[1])];
      sA.aff(fr(T[0], 2)); sB.aff(fr(T[1], 2));
      vider(z);
      var W = 460, H = 340, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Score distributions of the two groups and decision thresholds' }, z);
      svg.style.width = '100%';
      var X = function (x) { return 30 + (x + 4) / 8 * (W - 50); };
      [0, 1].forEach(function (g) {
        var y0 = 150 + 170 * g, hh = 120, Y = function (v) { return y0 - v / 0.45 * hh; };
        el('line', { x1: 30, x2: W - 20, y1: y0, y2: y0, stroke: '#c9ccd4' }, svg);
        txt(svg, 30, y0 - hh - 6, NOMS[g] + ' (' + fr(100 * P[g], 0) + '% positives)', 'start', { fill: NOIR, 'font-size': 13 });
        var pp = [], pn = [];
        for (var x = -4; x <= 4.001; x += 0.1) { pp.push([x, P[g] * phi(x - 1)]); pn.push([x, (1 - P[g]) * phi(x + 1)]); }
        el('path', { d: chemin(pn, X, Y), fill: 'none', stroke: ORANGE, 'stroke-width': 2.2 }, svg);
        el('path', { d: chemin(pp, X, Y), fill: 'none', stroke: BLEU, 'stroke-width': 2.2 }, svg);
        el('line', { x1: X(T[g]), x2: X(T[g]), y1: y0, y2: y0 - hh, stroke: ROUGE, 'stroke-width': 2 }, svg);
        txt(svg, X(T[g]) + 4, y0 - hh + 12, 'selected →', 'start', { fill: ROUGE });
      });
      txt(svg, 30, H - 4, 'score', 'start');
      el('rect', { x: 150, y: H - 14, width: 12, height: 3, fill: BLEU }, svg); txt(svg, 166, H - 9, 'deserve the decision', 'start');
      el('rect', { x: 300, y: H - 14, width: 12, height: 3, fill: ORANGE }, svg); txt(svg, 316, H - 9, 'do not deserve it', 'start');
      var lig = function (lab, k, d) { return '<tr><td>' + lab + '</td><td>' + fr(Mq[0][k], d) + '</td><td>' + fr(Mq[1][k], d) + '</td></tr>'; };
      c.querySelector('[data-tab]').innerHTML = '<table class="fi-table"><tr><th></th><th>A</th><th>B</th></tr>' +
        lig('Selection rate', 'sel', 3) + lig('True positive rate', 'tvp', 3) + lig('False positive rate', 'tfp', 3) + lig('Positive predictive value', 'vpp', 3) + '</table>';
      var r = Math.min(Mq[0].sel, Mq[1].sel) / Math.max(Mq[0].sel, Mq[1].sel);
      c.querySelector('[data-r]').textContent = fr(r, 2);
      var ok1 = Math.abs(Mq[0].tvp - Mq[1].tvp) < 0.02, ok2 = Math.abs(Mq[0].vpp - Mq[1].vpp) < 0.02;
      c.querySelector('[data-m]').textContent = (ok1 ? 'Equal opportunity: yes.' : 'Equal opportunity: no.') + ' ' + (ok2 ? 'Predictive parity: yes.' : 'Predictive parity: no.') + ' ' + (r >= 0.8 ? 'Four-fifths rule: met.' : 'Four-fifths rule: not met.');
    }
    b1.addEventListener('click', function () { sB.inp.value = sA.v(); update(); });
    b2.addEventListener('click', function () { var cible = m(sA.v(), P[0]).vpp; sB.inp.value = Math.round(cherche(function (t) { return m(t, P[1]).vpp; }, cible) * 20) / 20; update(); });
    b3.addEventListener('click', function () { var cible = m(sA.v(), P[0]).sel; sB.inp.value = Math.round(cherche(function (t) { return m(t, P[1]).sel; }, cible) * 20) / 20; update(); });
    lien([sA.inp, sB.inp], update);
    update();
    caption(fig, 'Two groups receive the scores of the same classifier, of the same quality for everyone: among the individuals who deserve the favourable decision (blue), the score follows a normal distribution with mean 1, among the others (orange) a normal distribution with mean −1. Only the proportion of positives differs, 50% in group A and 30% in group B. The buttons adjust the threshold of group B: a common threshold equalises the true and false positive rates, but not the predictive values; equalising the predictive values or the selection rates breaks the equality of error rates. No setting satisfies all the criteria at once.');
  };

  /* ---- IA responsable : calendrier d'application du règlement sur l'IA ---- */
  F['calendrier-ai-act'] = function (fig) {
    var MOIS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    var J = [[2024, 8, 'Entry into force of the regulation'], [2025, 2, 'Prohibited practices, AI literacy'], [2025, 8, 'General-purpose AI models, governance, penalties'],
      [2026, 8, 'Transparency (Article 50), AI Office penalties'], [2026, 12, 'Marking of content from existing systems, ban on nudify apps'],
      [2027, 8, 'General-purpose models placed before August 2025, national sandboxes'], [2027, 12, 'Annex III high risk'], [2028, 8, 'Annex I high risk']];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Date</div><div class="fi-grand" data-d style="font-size:24px"></div><div data-l style="margin-top:6px;font-size:14px;line-height:1.5"></div>');
    var s = curseur(c, 'Month', 0, 52, 28, 1);
    function idx(a, mo) { return (a - 2024) * 12 + mo - 8; }
    function update() {
      var k = s.v(), a = 2024 + Math.floor((k + 7) / 12), mo = (k + 7) % 12 + 1;
      s.aff(MOIS[mo - 1] + ' ' + a);
      c.querySelector('[data-d]').textContent = MOIS[mo - 1] + ' ' + a;
      vider(z);
      var W = 460, H = 330, svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'fi-graphe', role: 'img', 'aria-label': 'Timeline of the application of the AI regulation' }, z);
      svg.style.width = '100%';
      var X = function (i) { return 30 + i / 52 * (W - 60); };
      var largeur = function (t, lab) { var L = 0; try { L = t.getComputedTextLength(); } catch (e) { L = 0; } return L || 5.8 * lab.length; };
      // étiquette placée à côté de son repère, décalée ou coupée en deux lignes si elle déborde du cadre
      var etiquette = function (xi, y, lab, att) {
        var t = txt(svg, xi + 4, y, lab, 'start', att), L = largeur(t, lab);
        if (xi + 4 + L <= W - 4) return;
        if (xi - 4 - L >= 4) { t.setAttribute('x', xi - 4); t.setAttribute('text-anchor', 'end'); return; }
        if (L <= W - 8) { t.setAttribute('x', Math.max(4, Math.min(xi - L / 2, W - 4 - L))); return; }
        svg.removeChild(t);
        var m = lab.length / 2, cut = -1;
        for (var q = 0; q < lab.length; q++) if ((lab[q] === ',' || lab[q] === ' ') && (cut < 0 || Math.abs(q - m) < Math.abs(cut - m) || (lab[q] === ',' && lab[cut] !== ',' && Math.abs(q - m) < lab.length / 4))) cut = q;
        var l1 = lab.slice(0, lab[cut] === ',' ? cut + 1 : cut), l2 = lab.slice(cut + 1).trim();
        var t1 = txt(svg, 0, y, l1, 'start', att), t2 = txt(svg, 0, y + 13, l2, 'start', att);
        var LL = Math.max(largeur(t1, l1), largeur(t2, l2)), x0 = Math.max(4, Math.min(xi - LL / 2, W - 4 - LL));
        t1.setAttribute('x', x0); t2.setAttribute('x', x0);
      };
      el('line', { x1: X(0), x2: X(52), y1: 40, y2: 40, stroke: '#c9ccd4', 'stroke-width': 3 }, svg);
      el('line', { x1: X(0), x2: X(k), y1: 40, y2: 40, stroke: BLEU, 'stroke-width': 3 }, svg);
      [2025, 2026, 2027, 2028].forEach(function (an) { var x = X(idx(an, 1)); el('line', { x1: x, x2: x, y1: 34, y2: 46, stroke: GRIS }, svg); txt(svg, x, 24, String(an)); });
      J.forEach(function (j, n) {
        var i = idx(j[0], j[1]), actif = i <= k, y = 74 + 31 * n;
        el('circle', { cx: X(i), cy: 40, r: 6, fill: actif ? BLEU : '#fff', stroke: actif ? BLEU : GRIS, 'stroke-width': 2 }, svg);
        el('line', { x1: X(i), x2: X(i), y1: 46, y2: y - 12, stroke: actif ? BLEU : '#e3e5ea' }, svg);
        etiquette(X(i), y, (actif ? '✓ ' : '') + j[2], { fill: actif ? NOIR : GRIS, 'font-size': 11, stroke: '#fff', 'stroke-width': 3, 'paint-order': 'stroke' });
      });
      el('line', { x1: X(k), x2: X(k), y1: 26, y2: 54, stroke: ROUGE, 'stroke-width': 2.5 }, svg);
      var n = J.filter(function (j) { return idx(j[0], j[1]) <= k; }).length;
      c.querySelector('[data-l]').textContent = n + ' of 8 milestones have been reached. ' + (n < 8 ? 'Next milestone: ' + J[n][2].charAt(0).toLowerCase() + J[n][2].slice(1) + ', ' + MOIS[J[n][1] - 1] + ' ' + J[n][0] + '.' : 'All provisions apply.');
    }
    lien([s.inp], update);
    update();
    caption(fig, 'The slider chooses a month between August 2024 and December 2028. Milestones already reached are in blue: each one adds obligations to those that already applied. The dates are those of Regulation (EU) 2024/1689 as amended by the digital omnibus of July 2026, which postponed high risk to December 2027 and August 2028.');
  };

  /* ---- IA responsable : calcul d'entraînement et seuil du risque systémique ---- */
  F['seuil-calcul'] = function (fig) {
    var exposant = function (e) { return String(e).replace(/\d/g, function (d) { return '⁰¹²³⁴⁵⁶⁷⁸⁹'[+d]; }).replace('-', '⁻'); };
    var gr = grille(fig), z = zone(gr);
    var R = repere(z, { x: [9, 12.5], y: [11, 14.5], xt: [9, 10, 11, 12], yt: [11, 12, 13, 14], xf: function (v) { return '10' + exposant(v); }, yf: function (v) { return '10' + exposant(v); },
      xl: 'parameters N', yl: 'training tokens D', label: 'Plane of parameters and tokens, with the 10²⁵ operations boundary', h: 330 });
    var lim = function (x) { return 25 - Math.log10(6) - x; };
    el('path', { d: chemin([[9, lim(9)], [12.5, lim(12.5)], [12.5, 14.5], [9, 14.5]], R.X, R.Y), fill: 'rgba(179,38,30,.10)' }, R.g);
    el('path', { d: chemin([[9, lim(9)], [12.5, lim(12.5)]], R.X, R.Y), stroke: ROUGE, 'stroke-width': 2, fill: 'none' }, R.g);
    txt(R.svg, R.X(12.4), R.Y(14.3), 'presumed systemic risk', 'end', { fill: ROUGE });
    var pt = el('circle', { r: 7, fill: BLEU }, R.g);
    var c = cotes(gr, '<div class="fi-petit">Training compute C ≈ 6ND, in operations</div><div class="fi-grand" data-c style="font-size:24px"></div><div class="fi-petit" data-v style="margin-top:6px"></div>');
    var sN = curseur(c, 'Parameters (billions)', 0, 70, 37, 1), sD = curseur(c, 'Tokens (trillions)', 0, 70, 46, 1);
    function vN() { return Math.pow(10, 9 + sN.v() / 20); }
    function vD() { return Math.pow(10, 11 + sD.v() / 20); }
    function sci(x) { var e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e); return fr(m, 1) + ' × 10' + exposant(e); }
    function update() {
      var N = vN(), D = vD(), C = 6 * N * D;
      sN.aff(fr(N / 1e9, N < 1e10 ? 1 : 0)); sD.aff(fr(D / 1e12, D < 1e12 ? 2 : 1));
      pt.setAttribute('cx', R.X(Math.log10(N))); pt.setAttribute('cy', R.Y(Math.log10(D)));
      c.querySelector('[data-c]').textContent = sci(C);
      c.querySelector('[data-v]').textContent = C > 1e25 ? 'Above 10²⁵ operations: the model presents a presumed systemic risk (Article 51).' : 'Below 10²⁵ operations: no presumption of systemic risk, unless designated by the Commission.';
    }
    lien([sN.inp, sD.inp], update);
    update();
    caption(fig, 'The sliders set the number of parameters N and the number of training tokens D, on logarithmic scales. The training compute of a Transformer is about 6ND operations; the red line separates models that stay below the threshold of 10²⁵ operations from those that cross it. Doubling N or doubling D doubles the compute: the boundary is a line of slope −1 in this plane.');
  };

  /* ---- Data mining : ANOVA à deux facteurs et interaction ---- */
  F['anova-interaction'] = function (fig) {
    var gr = grille(fig), z = zone(gr), seed = 11;
    var c = cotes(gr, '<div data-tab></div>');
    var sa = curseur(c, 'Effect of factor A', 0, 2, 1, 0.1), sb = curseur(c, 'Effect of factor B', 0, 2, 1, 0.1), sg = curseur(c, 'Interaction', 0, 2, 0, 0.1);
    var nouveau = bouton(c, 'New sample →');
    var I = 2, J = 3, n = 6, ALPHA = [-0.5, 0.5], BETA = [-1, 0, 1];
    function update() {
      var a = sa.v(), b = sb.v(), g = sg.v(); sa.aff(fr(a, 1)); sb.aff(fr(b, 1)); sg.aff(fr(g, 1));
      var R2 = S.rng(seed), y = [], i, j, k, tot = 0;
      for (i = 0; i < I; i++) { y.push([]); for (j = 0; j < J; j++) { y[i].push([]); for (k = 0; k < n; k++) { var v = 10 + a * ALPHA[i] + b * BETA[j] + 2 * g * ALPHA[i] * BETA[j] + R2.normal(); y[i][j].push(v); tot += v; } } }
      var N = I * J * n, mg = tot / N, mi = [], mj = [], mij = [];
      for (i = 0; i < I; i++) { mij.push([]); for (j = 0; j < J; j++) mij[i].push(moyenne(y[i][j])); mi.push(moyenne(mij[i])); }
      for (j = 0; j < J; j++) mj.push((mij[0][j] + mij[1][j]) / 2);
      var sca = 0, scb = 0, scab = 0, scr = 0;
      for (i = 0; i < I; i++) sca += J * n * Math.pow(mi[i] - mg, 2);
      for (j = 0; j < J; j++) scb += I * n * Math.pow(mj[j] - mg, 2);
      for (i = 0; i < I; i++) for (j = 0; j < J; j++) { scab += n * Math.pow(mij[i][j] - mi[i] - mj[j] + mg, 2); y[i][j].forEach(function (v) { scr += Math.pow(v - mij[i][j], 2); }); }
      var dr = N - I * J, cmr = scr / dr, L = [['A', sca, I - 1], ['B', scb, J - 1], ['A × B', scab, (I - 1) * (J - 1)]];
      vider(z);
      var R = repere(z, { x: [0.6, 3.4], y: [6, 14], xt: [1, 2, 3], yt: [6, 8, 10, 12, 14], xf: function (v) { return 'B' + v; }, yf: function (v) { return fr(v, 0); }, label: 'Cell means by levels of the two factors', h: 320 });
      [BLEU, ORANGE].forEach(function (col, i2) {
        el('path', { d: chemin(mij[i2].map(function (v, j2) { return [j2 + 1, v]; }), R.X, R.Y), stroke: col, 'stroke-width': 2.5, fill: 'none' }, R.g);
        mij[i2].forEach(function (v, j2) { el('circle', { cx: R.X(j2 + 1), cy: R.Y(v), r: 5, fill: col }, R.g); });
        txt(R.svg, R.X(3.3), R.Y(mij[i2][2]) + 4, 'A' + (i2 + 1), 'end', { fill: col, 'font-size': 13 });
      });
      c.querySelector('[data-tab]').innerHTML = '<table class="fi-table"><tr><th>Source</th><th>SS</th><th>df</th><th>F</th><th>F 5%</th></tr>' +
        L.map(function (l) { var F0 = (l[1] / l[2]) / cmr, q = S.fisherQ(0.95, l[2], dr); return '<tr><td>' + l[0] + '</td><td>' + fr(l[1], 1) + '</td><td>' + l[2] + '</td><td' + (F0 > q ? ' style="color:#b3261e;font-weight:600"' : '') + '>' + fr(F0, 2) + '</td><td>' + fr(q, 2) + '</td></tr>'; }).join('') +
        '<tr><td>Residuals</td><td>' + fr(scr, 1) + '</td><td>' + dr + '</td><td></td><td></td></tr></table>';
    }
    lien([sa.inp, sb.inp, sg.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'A balanced design crosses a factor A with two levels and a factor B with three levels, with six observations per cell and normal disturbances with standard deviation 1. The graph connects the cell means: without interaction, the two profiles are roughly parallel; with an interaction, the effect of B depends on the level of A and the profiles cross. The table gives the Fisher statistic of each source, in red when it exceeds the 95% quantile.');
  };

  /* ---- Data mining : l'éboulis des valeurs propres de l'ACP ---- */
  F['acp-eboulis'] = function (fig) {
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Axes retained by the Kaiser rule</div><div class="fi-grand" data-k style="font-size:24px"></div><div class="fi-petit">Axes needed for 80% of the inertia</div><div class="fi-grand" data-q style="font-size:24px"></div>');
    var s1 = curseur(c, 'Strength of the first factor', 0, 3, 1.5, 0.1), s2 = curseur(c, 'Strength of the second factor', 0, 3, 1, 0.1), sr = curseur(c, 'Correlation between the factors', 0, 0.9, 0, 0.05);
    function update() {
      var f1 = s1.v(), f2 = s2.v(), rho = sr.v(); s1.aff(fr(f1, 1)); s2.aff(fr(f2, 1)); sr.aff(fr(rho, 2));
      var L = [[f1, 0], [f1, 0], [f1, 0], [0, f2], [0, f2], [0, f2]], Rm = [], j, k;
      for (j = 0; j < 6; j++) { Rm.push([]); for (k = 0; k < 6; k++) {
        if (j === k) { Rm[j].push(1); continue; }
        var cjk = L[j][0] * L[k][0] + L[j][1] * L[k][1] + rho * (L[j][0] * L[k][1] + L[j][1] * L[k][0]);
        var vj = L[j][0] * L[j][0] + L[j][1] * L[j][1] + 2 * rho * L[j][0] * L[j][1] + 1, vk = L[k][0] * L[k][0] + L[k][1] * L[k][1] + 2 * rho * L[k][0] * L[k][1] + 1;
        Rm[j].push(cjk / Math.sqrt(vj * vk)); } }
      var vp = valeursPropres(Rm), cum = 0, q80 = 0;
      vp.forEach(function (v, i) { cum += v; if (!q80 && cum / 6 >= 0.8 - 1e-9) q80 = i + 1; });
      vider(z);
      var R = repere(z, { x: [0.4, 6.6], y: [0, 4], xt: [1, 2, 3, 4, 5, 6], yt: [0, 1, 2, 3, 4], xf: function (v) { return fr(v, 0); }, yf: function (v) { return fr(v, 0); }, xl: 'axis', yl: 'eigenvalue', label: 'Scree plot of the eigenvalues of the correlation matrix', h: 320 });
      barres(R.g, R, vp, BLEU, 0, 0.55);
      el('line', { x1: R.X(0.4), x2: R.X(6.6), y1: R.Y(1), y2: R.Y(1), stroke: ROUGE, 'stroke-dasharray': '6 4', 'stroke-width': 1.5 }, R.g);
      txt(R.svg, R.X(6.5), R.Y(1) - 6, 'Kaiser threshold: 1', 'end', { fill: ROUGE });
      cum = 0;
      vp.forEach(function (v, i) { cum += v; txt(R.svg, R.X(i + 1), R.Y(Math.min(v, 3.8)) - 6, fr(100 * cum / 6, 0) + '%', 'middle', { fill: NOIR, 'font-size': 11 }); });
      c.querySelector('[data-k]').textContent = vp.filter(function (v) { return v > 1; }).length;
      c.querySelector('[data-q]').textContent = q80;
    }
    lien([s1.inp, s2.inp, sr.inp], update);
    update();
    caption(fig, 'Six standardised variables depend on two latent factors: the first three on the first, the last three on the second, with the chosen strength, plus a noise specific to each variable. The bars give the eigenvalues of the correlation matrix, and the labels the cumulative share of the inertia. Two clear factors produce two eigenvalues above 1, and an elbow after the second axis; when the factors are correlated, the first axis absorbs part of the second, and the Kaiser rule may retain only one.');
  };

  /* ---- Data mining : profils-lignes dans le triangle des profils ---- */
  F['afc-triangle'] = function (fig) {
    var LIG = ['Students', 'Workers', 'Retirees', 'Others'], COL = ['Press', 'Television', 'Internet'];
    var FIX = [[0, 0, 0], [60, 90, 90], [70, 110, 20], [50, 15, 25]];
    var gr = grille(fig), z = zone(gr);
    var c = cotes(gr, '<div class="fi-petit">Chi-squared distance from students to the mean profile</div><div class="fi-grand" data-d style="font-size:24px"></div><div class="fi-petit">Total inertia Φ²</div><div class="fi-grand" data-i style="font-size:24px"></div><div class="fi-petit" data-p></div>');
    var s = [curseur(c, 'Students, press', 0, 120, 10, 5), curseur(c, 'Students, television', 0, 120, 20, 5), curseur(c, 'Students, internet', 0, 120, 90, 5)];
    var V = [[80, 296], [380, 296], [230, 36]];
    function pos(pr) { return [pr[0] * V[0][0] + pr[1] * V[1][0] + pr[2] * V[2][0], pr[0] * V[0][1] + pr[1] * V[1][1] + pr[2] * V[2][1]]; }
    function update() {
      var N = FIX.map(function (r) { return r.slice(); }); N[0] = s.map(function (q) { q.aff(q.v()); return q.v(); });
      if (N[0][0] + N[0][1] + N[0][2] === 0) N[0] = [1, 1, 1];
      var n = 0, li = [], co = [0, 0, 0];
      N.forEach(function (r) { var t = r[0] + r[1] + r[2]; li.push(t); n += t; r.forEach(function (v, j) { co[j] += v; }); });
      var G = co.map(function (v) { return v / n; }), Pr = N.map(function (r, i) { return r.map(function (v) { return v / li[i]; }); });
      var d2 = Pr.map(function (p) { return p.reduce(function (a, v, j) { return a + Math.pow(v - G[j], 2) / G[j]; }, 0); });
      var phi2 = d2.reduce(function (a, d, i) { return a + li[i] / n * d; }, 0);
      vider(z);
      var svg = el('svg', { viewBox: '0 0 460 340', class: 'fi-graphe', role: 'img', 'aria-label': 'Row profiles placed in the triangle of possible profiles' }, z);
      svg.style.width = '100%';
      el('path', { d: pts2d([V[0], V[1], V[2], V[0]]), fill: '#f7f8fa', stroke: '#c9ccd4' }, svg);
      COL.forEach(function (m, j) { txt(svg, V[j][0], V[j][1] + (j === 2 ? -12 : 24), m, 'middle', { fill: NOIR, 'font-size': 13 }); });
      var g = pos(G);
      Pr.forEach(function (p, i) {
        var q = pos(p);
        el('line', { x1: g[0], y1: g[1], x2: q[0], y2: q[1], stroke: i === 0 ? ROUGE : '#d5d8de', 'stroke-dasharray': '4 3' }, svg);
        el('circle', { cx: q[0], cy: q[1], r: 4 + 10 * Math.sqrt(li[i] / n), fill: i === 0 ? ROUGE : BLEU, 'fill-opacity': 0.75 }, svg);
        txt(svg, q[0] + 10, q[1] - 8, LIG[i], 'start', { fill: NOIR });
      });
      el('rect', { x: g[0] - 5, y: g[1] - 5, width: 10, height: 10, fill: NOIR }, svg);
      txt(svg, g[0] - 8, g[1] + 17, 'G', 'end', { fill: NOIR, 'font-size': 13, stroke: '#fff', 'stroke-width': 3, 'paint-order': 'stroke' });
      c.querySelector('[data-d]').textContent = fr(d2[0], 3);
      c.querySelector('[data-i]').textContent = fr(phi2, 3);
      c.querySelector('[data-p]').textContent = 'Share of students in the inertia: ' + fr(100 * li[0] / n * d2[0] / phi2, 1) + '%';
    }
    lien(s.map(function (q) { return q.inp; }), update);
    update();
    caption(fig, 'A contingency table crosses four categories of people and their main source of information; the sliders modify the row of students. Each row profile, which sums to 1, is a point of the triangle whose vertices are the three categories; the black square G is the mean profile, and the size of the discs is proportional to the weight of the rows. A profile far from G in the sense of the chi-squared distance, which weights each gap by the inverse of the column frequency, contributes all the more to the total inertia as its row weighs heavily.');
  };

  /* ---- Data mining : valeurs propres de l'ACM et correction de Benzécri ---- */
  F['acm-valeurs-propres'] = function (fig) {
    var gr = grille(fig), z = zone(gr), seed = 5;
    var c = cotes(gr, '<div class="fi-petit">Raw share of the first axis</div><div class="fi-grand" data-a style="font-size:24px"></div><div class="fi-petit">Corrected share of the first axis</div><div class="fi-grand" data-b style="font-size:24px"></div><div class="fi-petit" data-s></div>');
    var sp = curseur(c, 'Number of variables s', 3, 6, 4, 1), sl = curseur(c, 'Link with the common factor', 0, 2, 1, 0.1), nouveau = bouton(c, 'New survey →');
    function update() {
      var p = sp.v(), lam = sl.v(); sp.aff(p); sl.aff(fr(lam, 1));
      var R2 = S.rng(seed), n = 400, K = 3 * p, cnt = [], Z = [], i, j, k;
      for (k = 0; k < K; k++) cnt.push(0);
      for (i = 0; i < n; i++) {
        var f = R2.normal(), row = [];
        for (j = 0; j < p; j++) { var x = lam * f + R2.normal(), m = x < -0.6 ? 0 : x < 0.6 ? 1 : 2; row.push(3 * j + m); cnt[3 * j + m]++; }
        Z.push(row);
      }
      var M = [], a, b2;
      for (a = 0; a < K; a++) { M.push([]); for (b2 = 0; b2 < K; b2++) M[a].push(0); }
      Z.forEach(function (row) { row.forEach(function (ka) { row.forEach(function (kb) { M[ka][kb] += 1; }); }); });
      for (a = 0; a < K; a++) for (b2 = 0; b2 < K; b2++) {
        var ca = cnt[a] / (n * p), cb = cnt[b2] / (n * p);
        M[a][b2] = ca > 0 && cb > 0 ? (M[a][b2] / (n * p * p) - ca * cb) / Math.sqrt(ca * cb) : 0;
      }
      var vp = valeursPropres(M).slice(0, 2 * p).map(function (v) { return Math.max(v, 0); });
      var tot = vp.reduce(function (s2, v) { return s2 + v; }, 0) || 1;
      var cor = vp.map(function (v) { return v > 1 / p ? Math.pow(p / (p - 1) * (v - 1 / p), 2) : 0; }), totc = cor.reduce(function (s2, v) { return s2 + v; }, 0) || 1;
      vider(z);
      var nb = Math.min(6, vp.length), ymax = 100;
      var R = repere(z, { x: [0.4, nb + 0.6], y: [0, ymax], xt: vp.slice(0, nb).map(function (v, i2) { return i2 + 1; }), yt: [0, 25, 50, 75, 100], xf: function (v) { return fr(v, 0); }, yf: function (v) { return v + '%'; }, xl: 'axis', yl: 'share of inertia', label: 'Raw and corrected shares of inertia of the first MCA axes', h: 320 });
      barres(R.g, R, vp.slice(0, nb).map(function (v) { return 100 * v / tot; }), GRIS, -9, 0.32);
      barres(R.g, R, cor.slice(0, nb).map(function (v) { return 100 * v / totc; }), BLEU, 9, 0.32);
      el('rect', { x: R.X(nb + 0.5) - 150, y: 18, width: 12, height: 12, fill: GRIS }, R.svg); txt(R.svg, R.X(nb + 0.5) - 134, 28, 'raw', 'start');
      el('rect', { x: R.X(nb + 0.5) - 80, y: 18, width: 12, height: 12, fill: BLEU }, R.svg); txt(R.svg, R.X(nb + 0.5) - 64, 28, 'corrected', 'start');
      c.querySelector('[data-a]').textContent = fr(100 * vp[0] / tot, 1) + '%';
      c.querySelector('[data-b]').textContent = fr(100 * cor[0] / totc, 1) + '%';
      c.querySelector('[data-s]').textContent = 'Eigenvalues above 1/s = ' + fr(1 / p, 3) + ' : ' + vp.filter(function (v) { return v > 1 / p; }).length + ' out of ' + vp.length + '.';
    }
    lien([sp.inp, sl.inp], update); nouveau.addEventListener('click', function () { seed = graine(); update(); });
    update();
    caption(fig, 'Four hundred people answer s questions with three categories each, all linked to the same latent factor. The MCA of the complete disjunctive table produces 2s non-zero eigenvalues, with mean 1/s: their raw shares (grey) are small and decrease slowly, even when the structure is strong. The Benzécri correction keeps only the eigenvalues above 1/s and transforms them into (s/(s − 1))²(λ − 1/s)²: the corrected shares (blue) reveal that the first axis sums up most of the link between the questions.');
  };

  document.querySelectorAll('.figure-int[data-figure]').forEach(function (div) {
    var fig = document.createElement('figure');
    fig.style.margin = '0'; fig.style.textAlign = 'left';
    div.appendChild(fig);
    var f = F[div.getAttribute('data-figure')];
    if (f) f(fig);
  });
})();
