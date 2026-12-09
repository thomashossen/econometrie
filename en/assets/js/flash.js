/* ==========================================================================
   Exercices d'entraînement à graine (« exercices flash »)
   Chaque type renvoie { enonce, champs, corrige } ; les formules sont en \( \).
   Adresse d'une variante : page.html?flash=<id>&seed=<graine>#flash-<id>
   ========================================================================== */
(function () {
  'use strict';
  var ECO = window.ECO, S = ECO.stats;
  var fr = S.fr, tx = S.tx;
  function mat(rows) { return '\\begin{pmatrix}' + rows.map(function (r) { return r.map(function (v) { return tx(v); }).join('&'); }).join('\\\\') + '\\end{pmatrix}'; }
  function num(v, label, tol) { return { type: 'num', v: v, label: label, tol: tol }; }
  function choix(v, label, options) { return { type: 'choix', v: v, label: label, options: options }; }
  function p(s) { return '<p>' + s + '</p>'; }
  function sgn(v) { return v < 0 ? '-' + tx(-v) : '+' + tx(v); }
  function lin(c, v, first) { if (c === 0) return ''; var s = (c < 0 ? '-' : (first ? '' : '+')); var a = Math.abs(c); return s + (a === 1 && v ? '' : tx(a)) + v; }
  var DEC_REJ = ['Reject (H₀)', 'Do not reject (H₀)'];

  var T = {};

  /* ---------------- Chapitre 1 : calcul matriciel ---------------- */
  T['produit-matrices'] = { titre: 'Product of two matrices', gen: function (R) {
    var A = [[R.int(-3, 4), R.int(-3, 4), R.int(-3, 4)], [R.int(-3, 4), R.int(-3, 4), R.int(-3, 4)]];
    var B = [[R.int(-3, 4), R.int(-3, 4)], [R.int(-3, 4), R.int(-3, 4)], [R.int(-3, 4), R.int(-3, 4)]];
    var C = [[0, 0], [0, 0]];
    for (var i = 0; i < 2; i++) for (var j = 0; j < 2; j++) for (var k = 0; k < 3; k++) C[i][j] += A[i][k] * B[k][j];
    var det = function (i, j) { return A[i].map(function (a, k) { return par(a) + '\\times' + par(B[k][j]); }).join('+'); };
    return {
      enonce: p('Consider the matrices \\(\\textbf{A}=' + mat(A) + '\\) and \\(\\textbf{B}=' + mat(B) + '\\). Compute the entries of \\(\\textbf{C}=\\textbf{AB}\\).'),
      champs: [num(C[0][0], 'c_{1,1}'), num(C[0][1], 'c_{1,2}'), num(C[1][0], 'c_{2,1}'), num(C[1][1], 'c_{2,2}')],
      corrige: p('The entry \\(c_{i,j}\\) is the product of row \\(i\\) of \\(\\textbf{A}\\) by column \\(j\\) of \\(\\textbf{B}\\). For example, \\(c_{1,1}=' + det(0, 0) + '=' + tx(C[0][0]) + '\\).') +
        p('We obtain:') + '\\[\\textbf{AB}=' + mat(C) + '\\]'
    };
  } };

  T['inverse-2x2'] = { titre: 'Inverse of a 2 × 2 matrix', gen: function (R) {
    var a, b, c, d, D;
    do { a = R.int(-4, 6); b = R.int(-4, 5); c = R.int(-4, 5); d = R.int(-4, 6); D = a * d - b * c; } while ([1, -1, 2, -2, 4, -4, 5, -5].indexOf(D) < 0);
    return {
      enonce: p('Let \\(\\textbf{A}=' + mat([[a, b], [c, d]]) + '\\). Compute its determinant, then the entries of \\(\\textbf{A}^{-1}\\) (fractions accepted, for example 3/4).'),
      champs: [num(D, '\\det(\\textbf{A})'), num(d / D, '(\\textbf{A}^{-1})_{1,1}'), num(-b / D, '(\\textbf{A}^{-1})_{1,2}'), num(-c / D, '(\\textbf{A}^{-1})_{2,1}'), num(a / D, '(\\textbf{A}^{-1})_{2,2}')],
      corrige: p('We have \\(\\det(\\textbf{A})=ad-bc=' + tx(a) + '\\times' + (d < 0 ? '(' + tx(d) + ')' : tx(d)) + '-' + (b < 0 ? '(' + tx(b) + ')' : tx(b)) + '\\times' + (c < 0 ? '(' + tx(c) + ')' : tx(c)) + '=' + tx(D) + '\\neq 0\\), so \\(\\textbf{A}\\) is invertible and:') +
        '\\[\\textbf{A}^{-1}=\\frac{1}{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}=\\frac{1}{' + tx(D) + '}' + mat([[d, -b], [-c, a]]) + '=' + mat([[d / D, -b / D], [-c / D, a / D]]) + '\\]'
    };
  } };

  T['determinant-3x3'] = { titre: 'Determinant of a 3 × 3 matrix', gen: function (R) {
    var A = [0, 1, 2].map(function () { return [R.int(-3, 3), R.int(-3, 3), R.int(-3, 3)]; });
    var a = A;
    var D = a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0]) + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]);
    var m1 = a[1][1] * a[2][2] - a[1][2] * a[2][1], m2 = a[1][0] * a[2][2] - a[1][2] * a[2][0], m3 = a[1][0] * a[2][1] - a[1][1] * a[2][0];
    return {
      enonce: p('Compute the determinant of \\(\\textbf{A}=' + mat(A) + '\\).'),
      champs: [num(D, '\\det(\\textbf{A})')],
      corrige: p('Expanding along the first row:') +
        '\\[\\det(\\textbf{A})=' + tx(a[0][0]) + '\\times(' + tx(m1) + ')-(' + tx(a[0][1]) + ')\\times(' + tx(m2) + ')+(' + tx(a[0][2]) + ')\\times(' + tx(m3) + ')=' + tx(D) + '\\]' +
        p(D === 0 ? 'The determinant is zero: the matrix is not invertible.' : 'The determinant is non-zero: the matrix is invertible.')
    };
  } };

  function symMatrix(R) {
    // A = l1 v1 v1ᵀ/|v1|² + l2 v2 v2ᵀ/|v2|² avec v1 ⟂ v2, coefficients entiers
    var fam = R.pick([[1, 1], [1, 2], [2, 1], [1, -1]]);
    var v1 = fam, v2 = [-fam[1], fam[0]], n2 = v1[0] * v1[0] + v1[1] * v1[1];
    var l1, l2, A;
    do {
      l1 = R.int(-3, 9); l2 = R.int(-4, 6);
      A = [[(l1 * v1[0] * v1[0] + l2 * v2[0] * v2[0]) / n2, (l1 * v1[0] * v1[1] + l2 * v2[0] * v2[1]) / n2],
           [(l1 * v1[1] * v1[0] + l2 * v2[1] * v2[0]) / n2, (l1 * v1[1] * v1[1] + l2 * v2[1] * v2[1]) / n2]];
    } while (l1 === l2 || A.some(function (r) { return r.some(function (x) { return Math.abs(x - Math.round(x)) > 1e-9; }); }));
    return { A: A, l1: l1, l2: l2, v1: v1, v2: v2 };
  }
  T['valeurs-propres-sym'] = { titre: 'Eigenvalues of a symmetric matrix', gen: function (R) {
    var M = symMatrix(R), A = M.A, tr = A[0][0] + A[1][1], dt = A[0][0] * A[1][1] - A[0][1] * A[1][0];
    var hi = Math.max(M.l1, M.l2), lo = Math.min(M.l1, M.l2);
    return {
      enonce: p('Let \\(\\textbf{A}=' + mat(A) + '\\). Find its two eigenvalues \\(\\lambda_1>\\lambda_2\\).'),
      champs: [num(hi, '\\lambda_1'), num(lo, '\\lambda_2')],
      corrige: p('The eigenvalues are the roots of the characteristic polynomial \\(\\det(\\textbf{A}-\\lambda\\textbf{I})=\\lambda^2-\\operatorname{tr}(\\textbf{A})\\lambda+\\det(\\textbf{A})\\), with \\(\\operatorname{tr}(\\textbf{A})=' + tx(tr) + '\\) and \\(\\det(\\textbf{A})=' + tx(dt) + '\\) :') +
        '\\[\\lambda^2' + sgn(-tr) + '\\lambda' + sgn(dt) + '=(\\lambda' + sgn(-hi) + ')(\\lambda' + sgn(-lo) + ')\\]' +
        p('So \\(\\lambda_1=' + tx(hi) + '\\) and \\(\\lambda_2=' + tx(lo) + '\\). Since the matrix is real and symmetric, it is diagonalizable in an orthonormal basis.')
    };
  } };

  T['vecteur-propre-sym'] = { titre: 'Eigenvector of a symmetric matrix', gen: function (R) {
    var M = symMatrix(R), A = M.A;
    var useFirst = R.u() < 0.5, l = useFirst ? M.l1 : M.l2, v = useFirst ? M.v1 : M.v2;
    if (v[0] === 0) { v = useFirst ? M.v2 : M.v1; l = useFirst ? M.l2 : M.l1; }
    var y = v[1] / v[0];
    return {
      enonce: p('Let \\(\\textbf{A}=' + mat(A) + '\\), which has \\(\\lambda=' + tx(l) + '\\) as an eigenvalue. Find the real number \\(y\\) such that \\(\\textbf{u}=(1,y)^T\\) is an associated eigenvector.'),
      champs: [num(y, 'y')],
      corrige: p('We solve \\((\\textbf{A}-\\lambda\\textbf{I})\\textbf{u}=\\textbf{0}\\). The first row gives \\((' + tx(A[0][0]) + '-' + (l < 0 ? '(' + tx(l) + ')' : tx(l)) + ')\\times 1+' + (A[0][1] < 0 ? '(' + tx(A[0][1]) + ')' : tx(A[0][1])) + 'y=0\\), that is, \\(y=' + tx(y) + '\\).') +
        p('The vector \\((1,' + tx(y) + ')^T\\) spans the eigenspace; it is normalized if an orthonormal basis is wanted.')
    };
  } };

  /* ---------------- Chapitre 1 : analyse ---------------- */
  function quad(a, b, c, d, e) {
    return 'f(x,y)=' + [lin(a, 'x^2', true), lin(b, 'xy'), lin(c, 'y^2'), lin(d, 'x'), lin(e, 'y')].join('').replace(/^\+/, '');
  }
  T['derivees-partielles'] = { titre: 'Partial derivatives at a point', gen: function (R) {
    var a = R.nz(-3, 4), b = R.nz(-4, 4), c = R.nz(-3, 4), d = R.int(-6, 6), e = R.int(-6, 6), x0 = R.int(-2, 3), y0 = R.int(-2, 3);
    var fx = 2 * a * x0 + b * y0 + d, fy = b * x0 + 2 * c * y0 + e;
    return {
      enonce: p('Let \\(' + quad(a, b, c, d, e) + '\\). Compute \\(\\frac{\\partial f}{\\partial x}(' + x0 + ',' + y0 + ')\\), \\(\\frac{\\partial f}{\\partial y}(' + x0 + ',' + y0 + ')\\) and \\(\\frac{\\partial^2 f}{\\partial x\\,\\partial y}\\).'),
      champs: [num(fx, '\\partial f/\\partial x'), num(fy, '\\partial f/\\partial y'), num(b, '\\partial^2 f/\\partial x\\partial y')],
      corrige: '\\[\\frac{\\partial f}{\\partial x}(x,y)=' + [lin(2 * a, 'x', true), lin(b, 'y'), d ? sgn(d) : ''].join('') + '\\qquad\\frac{\\partial f}{\\partial y}(x,y)=' + [lin(b, 'x', true), lin(2 * c, 'y'), e ? sgn(e) : ''].join('') + '\\]' +
        p('At the point \\((' + x0 + ',' + y0 + ')\\), we find \\(' + tx(fx) + '\\) and \\(' + tx(fy) + '\\). The cross derivative equals \\(' + tx(b) + '\\) at every point.')
    };
  } };

  T['optimum-quadratique'] = { titre: 'Critical point and nature of the extremum', gen: function (R) {
    var a, b, c, H;
    do { a = R.nz(-4, 4); b = R.int(-4, 4); c = R.nz(-4, 4); H = 4 * a * c - b * b; } while (H === 0);
    var xs = R.int(-3, 3), ys = R.int(-3, 3);
    var d = -(2 * a * xs + b * ys), e = -(b * xs + 2 * c * ys);
    var nat = H < 0 ? 2 : (a > 0 ? 0 : 1);
    var NAT = ['A minimum', 'A maximum', 'A saddle point'];
    return {
      enonce: p('Let \\(' + quad(a, b, c, d, e) + '\\). Find its unique critical point \\((x^*,y^*)\\) and its nature.'),
      champs: [num(xs, 'x^*'), num(ys, 'y^*'), choix(nat, 'Nature', NAT)],
      corrige: p('The first-order conditions give the system:') +
        '\\[\\begin{cases}' + [lin(2 * a, 'x', true), lin(b, 'y'), d ? sgn(d) : ''].join('') + '=0\\\\' + [lin(b, 'x', true), lin(2 * c, 'y'), e ? sgn(e) : ''].join('') + '=0\\end{cases}\\]' +
        p('whose solution is \\((' + xs + ',' + ys + ')\\). The Hessian determinant equals \\(\\det\\begin{pmatrix}' + tx(2 * a) + '&' + tx(b) + '\\\\' + tx(b) + '&' + tx(2 * c) + '\\end{pmatrix}=' + tx(H) + '\\)' +
          (H < 0 ? ': it is negative, so this is a saddle point.' : ': it is positive, so this is an extremum, and \\(\\frac{\\partial^2 f}{\\partial x^2}=' + tx(2 * a) + (a > 0 ? '>0\\): it is a minimum.' : '<0\\): it is a maximum.')))
    };
  } };

  /* ---------------- Chapitre 1 : probabilités ---------------- */
  T['esperance-variance-lineaire'] = { titre: 'Expectation and variance of a linear combination', gen: function (R) {
    var m1 = R.int(-3, 6), m2 = R.int(-3, 6), v1 = R.int(1, 9), v2 = R.int(1, 9);
    var cmax = Math.floor(Math.sqrt(v1 * v2)), c = R.int(-cmax, cmax);
    var a = R.nz(-3, 3), b = R.nz(-3, 3), k = R.int(-5, 5);
    var E = a * m1 + b * m2 + k, V = a * a * v1 + b * b * v2 + 2 * a * b * c;
    return {
      enonce: p('We have \\(\\mathbb E[X]=' + tx(m1) + '\\), \\(\\mathbb E[Y]=' + tx(m2) + '\\), \\(\\textbf{Var}(X)=' + v1 + '\\), \\(\\textbf{Var}(Y)=' + v2 + '\\) and \\(\\textbf{Cov}(X,Y)=' + tx(c) + '\\). Let \\(Z=' + [lin(a, 'X', true), lin(b, 'Y'), k ? sgn(k) : ''].join('') + '\\). Compute \\(\\mathbb E[Z]\\) and \\(\\textbf{Var}(Z)\\).'),
      champs: [num(E, '\\mathbb E[Z]'), num(V, '\\textbf{Var}(Z)')],
      corrige: p('By linearity of expectation, \\(\\mathbb E[Z]=' + tx(a) + '\\times' + (m1 < 0 ? '(' + tx(m1) + ')' : tx(m1)) + (b < 0 ? '-' : '+') + tx(Math.abs(b)) + '\\times' + (m2 < 0 ? '(' + tx(m2) + ')' : tx(m2)) + (k ? sgn(k) : '') + '=' + tx(E) + '\\). The constant does not change the variance:') +
        '\\[\\textbf{Var}(Z)=a^2\\textbf{Var}(X)+b^2\\textbf{Var}(Y)+2ab\\,\\textbf{Cov}(X,Y)=' + (a * a * v1) + '+' + (b * b * v2) + (2 * a * b * c < 0 ? '' : '+') + tx(2 * a * b * c) + '=' + tx(V) + '\\]'
    };
  } };

  T['koenig-huygens'] = { titre: 'Variance by the König-Huygens formula', gen: function (R) {
    var xs = [R.int(-2, 1), R.int(2, 4), R.int(5, 8)];
    var p1 = R.int(1, 5), p2 = R.int(1, 8 - p1), p3 = 10 - p1 - p2;
    var P = [p1 / 10, p2 / 10, p3 / 10];
    var E = xs[0] * P[0] + xs[1] * P[1] + xs[2] * P[2], E2 = xs[0] * xs[0] * P[0] + xs[1] * xs[1] * P[1] + xs[2] * xs[2] * P[2];
    return {
      enonce: p('The variable \\(X\\) takes the values \\(' + xs.join(',\\ ') + '\\) with probabilities \\(' + P.map(function (v) { return tx(v); }).join(',\\ ') + '\\). Compute \\(\\mathbb E[X]\\), \\(\\mathbb E[X^2]\\), then \\(\\textbf{Var}(X)\\).'),
      champs: [num(E, '\\mathbb E[X]'), num(E2, '\\mathbb E[X^2]'), num(E2 - E * E, '\\textbf{Var}(X)')],
      corrige: '\\[\\mathbb E[X]=' + xs.map(function (x, i) { return tx(x) + '\\times' + tx(P[i]); }).join('+') + '=' + tx(E) + '\\]' +
        '\\[\\mathbb E[X^2]=' + xs.map(function (x, i) { return tx(x * x) + '\\times' + tx(P[i]); }).join('+') + '=' + tx(E2) + '\\]' +
        p('By the König-Huygens formula, \\(\\textbf{Var}(X)=\\mathbb E[X^2]-\\mathbb E[X]^2=' + tx(E2) + '-' + tx(E * E) + '=' + tx(E2 - E * E) + '\\).')
    };
  } };

  /* ---------------- Chapitre 2 ---------------- */
  function dataset(R, n) {
    var X = [], Y = [], b = R.real(-2, 3, 1), a = R.int(-5, 10);
    for (var i = 0; i < n; i++) { var x = R.int(0, 12); X.push(x); Y.push(Math.round(a + b * x + R.int(-3, 3))); }
    if (X.every(function (v) { return v === X[0]; })) X[0] += 1;
    return { X: X, Y: Y };
  }
  function moments(X, Y) {
    var n = X.length, mx = 0, my = 0;
    X.forEach(function (v, i) { mx += v / n; my += Y[i] / n; });
    var vx = 0, vy = 0, c = 0;
    X.forEach(function (v, i) { vx += (v - mx) * (v - mx) / n; vy += (Y[i] - my) * (Y[i] - my) / n; c += (v - mx) * (Y[i] - my) / n; });
    return { n: n, mx: mx, my: my, vx: vx, vy: vy, c: c };
  }
  T['moments-empiriques'] = { titre: 'Sample means, variance and covariance', gen: function (R) {
    var D = dataset(R, 5), M = moments(D.X, D.Y);
    return {
      enonce: p('We observe \\(\\textbf{X}=(' + D.X.join(',') + ')\\) and \\(\\textbf{Y}=(' + D.Y.join(',') + ')\\). Compute \\(\\overline{\\textbf{X}}\\), \\(\\overline{\\textbf{Y}}\\), \\(\\widetilde{\\textbf{Var}}(\\textbf{X})\\) and \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})\\) (\\(1/n\\) convention).'),
      champs: [num(M.mx, '\\overline{\\textbf{X}}'), num(M.my, '\\overline{\\textbf{Y}}'), num(M.vx, '\\widetilde{\\textbf{Var}}(\\textbf{X})'), num(M.c, '\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})')],
      corrige: p('We have \\(\\overline{\\textbf{X}}=' + tx(M.mx) + '\\) and \\(\\overline{\\textbf{Y}}=' + tx(M.my) + '\\). By König-Huygens:') +
        '\\[\\widetilde{\\textbf{Var}}(\\textbf{X})=\\overline{\\textbf{X}^2}-\\overline{\\textbf{X}}^2=' + tx(M.vx + M.mx * M.mx) + '-' + tx(M.mx * M.mx) + '=' + tx(M.vx) + '\\]' +
        '\\[\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=\\overline{\\textbf{XY}}-\\overline{\\textbf{X}}\\,\\overline{\\textbf{Y}}=' + tx(M.c + M.mx * M.my) + '-' + par(M.mx * M.my) + '=' + tx(M.c) + '\\]'
    };
  } };

  T['mco-moments'] = { titre: 'OLS estimators from the moments', gen: function (R) {
    var mx = R.int(1, 9), my = R.int(2, 20), vx = R.pick([1, 1.2, 1.5, 2, 2.5, 4, 5]), b = R.pick([-1.5, -0.8, -0.6, -0.4, 0.3, 0.5, 0.75, 1.2, 1.6, 2, 2.4, 3]);
    var c = S.round(b * vx, 4), a = my - b * mx;
    return {
      enonce: p('On a sample, we obtained \\(\\overline{\\textbf{X}}=' + mx + '\\), \\(\\overline{\\textbf{Y}}=' + my + '\\), \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=' + tx(c) + '\\) and \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=' + tx(vx) + '\\). Compute \\(\\widehat{b}\\), then \\(\\widehat{a}\\).'),
      champs: [num(b, '\\widehat{b}'), num(a, '\\widehat{a}')],
      corrige: '\\[\\widehat{b}=\\frac{\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})}{\\widetilde{\\textbf{Var}}(\\textbf{X})}=\\frac{' + tx(c) + '}{' + tx(vx) + '}=' + tx(b) + '\\qquad \\widehat{a}=\\overline{\\textbf{Y}}-\\widehat{b}\\,\\overline{\\textbf{X}}=' + my + '-' + (b < 0 ? '(' + tx(b) + ')' : tx(b)) + '\\times' + mx + '=' + tx(a) + '\\]' +
        p('The OLS line passes through the mean point: this is what gives \\(\\widehat{a}\\).')
    };
  } };

  T['mco-sommes'] = { titre: 'OLS estimators from the sums', gen: function (R) {
    var n = R.int(6, 10), D = dataset(R, n);
    var sx = 0, sy = 0, sxx = 0, sxy = 0;
    D.X.forEach(function (x, i) { sx += x; sy += D.Y[i]; sxx += x * x; sxy += x * D.Y[i]; });
    var b = (n * sxy - sx * sy) / (n * sxx - sx * sx), a = sy / n - b * sx / n;
    return {
      enonce: p('On \\(n=' + n + '\\) observations, we have \\(\\sum X_i=' + sx + '\\), \\(\\sum Y_i=' + sy + '\\), \\(\\sum X_i^2=' + sxx + '\\) and \\(\\sum X_iY_i=' + sxy + '\\). Compute \\(\\widehat{b}\\) and \\(\\widehat{a}\\) (to within 0.01).'),
      champs: [num(b, '\\widehat{b}', 0.01), num(a, '\\widehat{a}', 0.02)],
      corrige: p('The normal equations give:') +
        '\\[\\widehat{b}=\\frac{n\\sum X_iY_i-\\sum X_i\\sum Y_i}{n\\sum X_i^2-\\left(\\sum X_i\\right)^2}=\\frac{' + n + '\\times' + par(sxy) + '-' + par(sx) + '\\times' + par(sy) + '}{' + n + '\\times' + sxx + '-' + par(sx) + '^2}=' + tx(b, 4) + '\\]' +
        '\\[\\widehat{a}=\\overline{\\textbf{Y}}-\\widehat{b}\\,\\overline{\\textbf{X}}=' + tx(sy / n) + '-' + par(b, 4) + '\\times' + par(sx / n) + '=' + tx(a, 4) + '\\]'
    };
  } };

  T['r2-sce-sct'] = { titre: 'Coefficient of determination and analysis of variance', gen: function (R) {
    var sct = R.int(80, 900), r2 = R.real(0.3, 0.95, 2), sce = S.round(sct * r2, 2), scr = S.round(sct - sce, 2);
    return {
      enonce: p('In a model with a constant estimated by OLS, \\(\\text{TSS}=' + sct + '\\) and \\(\\text{RSS}=' + tx(scr) + '\\). Compute \\(\\text{ESS}\\), then \\(R^2\\).'),
      champs: [num(sce, '\\text{ESS}'), num(sce / sct, 'R^2', 0.005)],
      corrige: p('The analysis of variance equation gives \\(\\text{ESS}=\\text{TSS}-\\text{RSS}=' + sct + '-' + tx(scr) + '=' + tx(sce) + '\\), then:') +
        '\\[R^2=\\frac{\\text{ESS}}{\\text{TSS}}=\\frac{' + tx(sce) + '}{' + sct + '}=' + tx(sce / sct, 4) + '\\]' +
        p('The model explains about ' + fr(100 * sce / sct, 1) + '% of the dispersion of \\(Y\\).')
    };
  } };

  T['r2-correlation'] = { titre: 'R² and correlation coefficient', gen: function (R) {
    var vx = R.pick([2, 4, 5, 8, 9, 16]), vy = R.pick([3, 6, 10, 12, 25]), r = R.real(-0.95, 0.95, 2);
    if (Math.abs(r) < 0.2) r = 0.62;
    var c = S.round(r * Math.sqrt(vx * vy), 3), rr = c / Math.sqrt(vx * vy);
    return {
      enonce: p('In a simple linear model, \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=' + vx + '\\), \\(\\widetilde{\\textbf{Var}}(\\textbf{Y})=' + vy + '\\) and \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=' + tx(c) + '\\). Compute the linear correlation coefficient \\(r\\), then \\(R^2\\).'),
      champs: [num(rr, 'r', 0.005), num(rr * rr, 'R^2', 0.005)],
      corrige: '\\[r=\\frac{\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})}{\\sqrt{\\widetilde{\\textbf{Var}}(\\textbf{X})\\,\\widetilde{\\textbf{Var}}(\\textbf{Y})}}=\\frac{' + tx(c) + '}{\\sqrt{' + vx + '\\times' + vy + '}}=' + tx(rr, 4) + '\\]' +
        p('In the simple model, and only in that case, \\(R^2=r^2=' + tx(rr * rr, 4) + '\\).')
    };
  } };

  T['sigma2-chapeau'] = { titre: 'Unbiased estimator of the disturbance variance', gen: function (R) {
    var n = R.int(12, 60), scr = R.real(20, 400, 1);
    return {
      enonce: p('A simple linear model is estimated on \\(n=' + n + '\\) observations and \\(\\text{RSS}=' + tx(scr) + '\\). Compute \\(\\widehat{\\sigma^2}\\), the usual unbiased estimator of \\(\\sigma^2\\).'),
      champs: [num(scr / (n - 2), '\\widehat{\\sigma^2}', 0.005)],
      corrige: '\\[\\widehat{\\sigma^2}=\\frac{\\text{RSS}}{n-2}=\\frac{' + tx(scr) + '}{' + (n - 2) + '}=' + tx(scr / (n - 2), 4) + '\\]' +
        p('We divide by \\(n-2\\) and not by \\(n\\): two parameters have been estimated, which makes the estimator unbiased.')
    };
  } };

  T['variance-b'] = { titre: 'Estimated variance and standard error of the slope', gen: function (R) {
    var n = R.int(15, 50), s2 = R.real(0.5, 9, 2), vx = R.real(1, 12, 1);
    var v = s2 / (n * vx);
    return {
      enonce: p('In a simple linear model, \\(n=' + n + '\\), \\(\\widehat{\\sigma^2}=' + tx(s2) + '\\) and \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=' + tx(vx) + '\\). Compute \\(\\widehat{\\textbf{Var}}(\\widehat{b})\\), then the standard error of \\(\\widehat{b}\\).'),
      champs: [num(v, '\\widehat{\\textbf{Var}}(\\widehat{b})', Math.max(1e-4, v * 0.01)), num(Math.sqrt(v), '\\widehat{\\sigma}_{\\widehat{b}}', 0.002)],
      corrige: '\\[\\widehat{\\textbf{Var}}(\\widehat{b})=\\frac{\\widehat{\\sigma^2}}{\\sum_{i=1}^{n}(X_i-\\overline{\\textbf{X}})^2}=\\frac{\\widehat{\\sigma^2}}{n\\,\\widetilde{\\textbf{Var}}(\\textbf{X})}=\\frac{' + tx(s2) + '}{' + n + '\\times' + tx(vx) + '}=' + tx(v, 5) + '\\]' +
        p('The standard error is its square root: \\(\\sqrt{' + tx(v, 5) + '}=' + tx(Math.sqrt(v), 4) + '\\).')
    };
  } };

  T['changement-unites'] = { titre: 'Effect of a change of units', gen: function (R) {
    var a = R.real(-20, 50, 1), b = R.real(0.2, 4, 2);
    var cas = R.pick([['X', 1000, 'X is now expressed in thousands of euros (instead of euros)'], ['Y', 100, 'Y is now expressed in cents (instead of euros)'], ['X', 0.01, 'X is now expressed in cents (instead of euros)']]);
    var na, nb;
    if (cas[0] === 'X') { na = a; nb = b * cas[1]; } else { na = a * cas[1]; nb = b * cas[1]; }
    return {
      enonce: p('The estimation gives \\(\\widehat{Y}=' + tx(a) + '+' + tx(b) + 'X\\). The unit is changed: ' + cas[2] + '. What happens to the estimated intercept and slope?'),
      champs: [num(na, "\\widehat{a}'"), num(nb, "\\widehat{b}'")],
      corrige: cas[0] === 'X'
        ? p('If \\(X\'=X/' + tx(cas[1]) + '\\), then \\(X=' + tx(cas[1]) + 'X\'\\) and \\(\\widehat{Y}=' + tx(a) + '+' + tx(b) + '\\times' + tx(cas[1]) + 'X\'\\): the slope is multiplied by ' + fr(cas[1]) + ', and the intercept does not change.')
        : p('If \\(Y\'=' + tx(cas[1]) + 'Y\\), both coefficients are multiplied by ' + fr(cas[1]) + ' : \\(\\widehat{Y}\'=' + tx(na) + '+' + tx(nb) + 'X\\).') +
          p('The \\(R^2\\) and the Student statistics do not change.')
    };
  } };

  T['elasticite-loglog'] = { titre: 'Elasticity in a log-log model', gen: function (R) {
    var b = R.real(-1.8, 1.6, 2), pc = R.pick([1, 2, 5, 10]);
    if (Math.abs(b) < 0.1) b = 0.45;
    return {
      enonce: p('We estimate \\(\\ln(Y_i)=\\widehat{a}' + sgn(b) + '\\ln(X_i)\\). By approximately what percentage does \\(Y\\) change when \\(X\\) increases by ' + pc + '%?'),
      champs: [num(b * pc, '\\text{change in }Y\\text{ (in \\%)}', 0.05)],
      corrige: p('In a log-log model, the coefficient is an elasticity: \\(\\frac{\\Delta Y/Y}{\\Delta X/X}\\approx ' + tx(b) + '\\). An increase of ' + pc + '% in \\(X\\) therefore leads to a change of about \\(' + tx(b) + '\\times ' + pc + '=' + tx(b * pc) + '\\) % in \\(Y\\).') +
        p('The exact calculation gives \\((1+' + tx(pc / 100) + ')^{' + tx(b) + '}-1\\approx ' + tx(100 * (Math.pow(1 + pc / 100, b) - 1), 2) + '\\) %.')
    };
  } };

  T['semi-elasticite'] = { titre: 'Semi-elasticity in a log-level model', gen: function (R) {
    var b = R.real(-0.12, 0.12, 3);
    if (Math.abs(b) < 0.01) b = 0.045;
    return {
      enonce: p('We estimate \\(\\ln(Y_i)=\\widehat{a}' + sgn(b) + 'X_i\\). By approximately what percentage does \\(Y\\) change when \\(X\\) increases by one unit?'),
      champs: [num(100 * b, '\\text{change in }Y\\text{ (in \\%)}', 0.05)],
      corrige: p('In a log-level model, \\(\\frac{\\Delta Y}{Y}\\approx \\widehat{b}\\,\\Delta X\\): one more unit changes \\(Y\\) by about \\(100\\times' + tx(b) + '=' + tx(100 * b) + '\\) %. The exact calculation gives \\(\\mathrm{e}^{' + tx(b) + '}-1\\approx ' + tx(100 * (Math.exp(b) - 1), 2) + '\\) %.')
    };
  } };

  /* ---------------- Chapitre 3 ---------------- */
  T['xtx-petit'] = { titre: 'Computing the matrix XᵀX', gen: function (R) {
    var n = 4, x1 = [], x2 = [];
    for (var i = 0; i < n; i++) { x1.push(R.int(-2, 4)); x2.push(R.int(0, 5)); }
    var s = function (a, b) { var t = 0; for (var i = 0; i < n; i++) t += a[i] * b[i]; return t; };
    var one = [1, 1, 1, 1];
    var M = [[n, s(one, x1), s(one, x2)], [s(x1, one), s(x1, x1), s(x1, x2)], [s(x2, one), s(x2, x1), s(x2, x2)]];
    var X = x1.map(function (v, i) { return [1, v, x2[i]]; });
    return {
      enonce: p('The model \\(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\\) is estimated on four observations; the matrix of regressors is \\(\\textbf{X}=' + mat(X) + '\\). Compute the entries of \\(\\textbf{X}^T\\textbf{X}\\).'),
      champs: [num(M[0][1], '\\sum X_{1,i}'), num(M[0][2], '\\sum X_{2,i}'), num(M[1][1], '\\sum X_{1,i}^2'), num(M[1][2], '\\sum X_{1,i}X_{2,i}'), num(M[2][2], '\\sum X_{2,i}^2')],
      corrige: p('The entry \\((j,\\ell)\\) of \\(\\textbf{X}^T\\textbf{X}\\) is the inner product of columns \\(j\\) and \\(\\ell\\) of \\(\\textbf{X}\\); the matrix is symmetric and its first entry equals \\(n\\):') +
        '\\[\\textbf{X}^T\\textbf{X}=' + mat(M) + '\\]'
    };
  } };

  T['effet-marginal-quadratique'] = { titre: 'Marginal effect in a quadratic model', gen: function (R) {
    var b1 = R.real(0.5, 6, 2), b2 = -R.real(0.02, 0.4, 3), x0 = R.int(1, 10);
    return {
      enonce: p('We estimate \\(\\widehat{Y}=\\widehat{b}_0+' + tx(b1) + 'X-' + tx(-b2) + 'X^2\\). Compute the marginal effect of \\(X\\) at \\(X=' + x0 + '\\), then the value \\(X^*\\) beyond which this effect becomes negative.'),
      champs: [num(b1 + 2 * b2 * x0, '\\partial \\widehat{Y}/\\partial X', 0.005), num(-b1 / (2 * b2), 'X^*', 0.05)],
      corrige: '\\[\\frac{\\partial \\widehat{Y}}{\\partial X}=' + tx(b1) + '-2\\times' + tx(-b2) + 'X\\quad\\text{so at }X=' + x0 + '\\text{: }' + tx(b1 + 2 * b2 * x0, 4) + '\\]' +
        p('The effect vanishes at \\(X^*=-\\widehat{b}_1/(2\\widehat{b}_2)=' + tx(-b1 / (2 * b2), 3) + '\\): this is the threshold effect determined a posteriori.')
    };
  } };

  T['r2-ajuste'] = { titre: 'Adjusted R²', gen: function (R) {
    var n = R.int(20, 120), k = R.int(2, 6), r2 = R.real(0.2, 0.9, 3);
    var ra = 1 - (1 - r2) * (n - 1) / (n - k - 1);
    return {
      enonce: p('A model with \\(k=' + k + '\\) explanatory variables and a constant is estimated on \\(n=' + n + '\\) observations; \\(R^2=' + tx(r2) + '\\). Compute the adjusted \\(R^2\\).'),
      champs: [num(ra, '\\overline{R}^2', 0.002)],
      corrige: '\\[\\overline{R}^2=1-(1-R^2)\\frac{n-1}{n-k-1}=1-' + tx(1 - r2) + '\\times\\frac{' + (n - 1) + '}{' + (n - k - 1) + '}=' + tx(ra, 4) + '\\]' +
        p('It is lower than the \\(R^2\\): it penalizes adding variables with little explanatory power.')
    };
  } };

  /* ---------------- Chapitre 4 ---------------- */
  T['student-decision'] = { titre: 'Student test on a coefficient', gen: function (R) {
    var n = R.int(20, 80), k = R.int(1, 4), df = n - k - 1, se = R.real(0.05, 0.8, 3), b0 = R.pick([0, 0, 0, 1, -1]);
    var t = R.real(-4, 4, 2); if (Math.abs(t) < 0.3) t = 2.4;
    var b = S.round(b0 + t * se, 3), tt = (b - b0) / se;
    var q = S.studentQ(0.975, df), rej = Math.abs(tt) > q ? 0 : 1;
    return {
      enonce: p('In a model with \\(k=' + k + '\\) regressors and a constant estimated on \\(n=' + n + '\\) observations, \\(\\widehat{b}_1=' + tx(b) + '\\) with a standard error of \\(' + tx(se) + '\\). We test \\((H_0):b_1=' + b0 + '\\) against \\((H_1):b_1\\neq ' + b0 + '\\) at the 5% level. We are given \\(t_{0.975}(' + df + ')=' + tx(q, 3) + '\\).'),
      champs: [num(tt, '\\widehat{t}', 0.01), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[\\widehat{t}=\\frac{\\widehat{b}_1-' + (b0 < 0 ? '(' + b0 + ')' : b0) + '}{\\widehat{\\sigma}_{\\widehat{b}_1}}=\\frac{' + tx(b) + (b0 ? (b0 > 0 ? '-' + b0 : '+' + (-b0)) : '') + '}{' + tx(se) + '}=' + tx(tt, 3) + '\\]' +
        p('Under \\((H_0)\\), \\(\\widehat{t}\\) follows a Student distribution with \\(n-k-1=' + df + '\\) degrees of freedom. Since \\(|\\widehat{t}|=' + tx(Math.abs(tt), 3) + (rej === 0 ? '>' : '\\leq ') + tx(q, 3) + '\\), ' + (rej === 0 ? 'we reject \\((H_0)\\) at the 5% level.' : 'we do not reject \\((H_0)\\) at the 5% level.'))
    };
  } };

  T['intervalle-confiance'] = { titre: 'Confidence interval for a coefficient', gen: function (R) {
    var df = R.int(15, 90), b = R.real(-3, 3, 3), se = R.real(0.05, 0.9, 3), lv = R.pick([0.9, 0.95, 0.99]);
    var q = S.studentQ(1 - (1 - lv) / 2, df);
    return {
      enonce: p('We have \\(\\widehat{b}_2=' + tx(b) + '\\), with standard error \\(' + tx(se) + '\\), with ' + df + ' degrees of freedom. We are given \\(t_{' + tx(1 - (1 - lv) / 2, 3) + '}(' + df + ')=' + tx(q, 3) + '\\). Give the ' + fr(100 * lv) + '% confidence interval for \\(b_2\\).'),
      champs: [num(b - q * se, '\\text{lower bound}', 0.005), num(b + q * se, '\\text{upper bound}', 0.005)],
      corrige: '\\[\\left[\\widehat{b}_2-t\\,\\widehat{\\sigma}_{\\widehat{b}_2}\\,;\\,\\widehat{b}_2+t\\,\\widehat{\\sigma}_{\\widehat{b}_2}\\right]=\\left[' + tx(b) + '-' + tx(q, 3) + '\\times' + tx(se) + '\\,;\\,' + tx(b) + '+' + tx(q, 3) + '\\times' + tx(se) + '\\right]=\\left[' + tx(b - q * se, 3) + '\\,;\\,' + tx(b + q * se, 3) + '\\right]\\]' +
        p((b - q * se) * (b + q * se) > 0 ? 'The interval does not contain 0: the coefficient is significant at this level.' : 'The interval contains 0: the coefficient is not significant at this level.')
    };
  } };

  T['fisher-r2'] = { titre: 'Test of overall significance from the R²', gen: function (R) {
    var n = R.int(25, 150), k = R.int(2, 5), r2 = R.real(0.03, 0.6, 3);
    var F = (r2 / k) / ((1 - r2) / (n - k - 1)), q = S.fisherQ(0.95, k, n - k - 1), rej = F > q ? 0 : 1;
    return {
      enonce: p('A model with \\(k=' + k + '\\) regressors and a constant, estimated on \\(n=' + n + '\\) observations, has an \\(R^2\\) of \\(' + tx(r2) + '\\). Test overall significance at the 5% level; we are given \\(f_{0.95}(' + k + ',' + (n - k - 1) + ')=' + tx(q, 3) + '\\).'),
      champs: [num(F, 'F', 0.02), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[F=\\frac{R^2/k}{(1-R^2)/(n-k-1)}=\\frac{' + tx(r2) + '/' + k + '}{' + tx(1 - r2) + '/' + (n - k - 1) + '}=' + tx(F, 3) + '\\]' +
        p('Under \\((H_0):b_1=\\cdots=b_k=0\\), \\(F\\) follows a Fisher distribution with \\((' + k + ',' + (n - k - 1) + ')\\) degrees of freedom. ' + (rej === 0 ? 'Since \\(F>' + tx(q, 3) + '\\), we reject \\((H_0)\\): the model is significant overall.' : 'Since \\(F\\leq ' + tx(q, 3) + '\\), we do not reject \\((H_0)\\).'))
    };
  } };

  T['fisher-scr'] = { titre: 'Fisher test of linear constraints', gen: function (R) {
    var n = R.int(30, 120), k = R.int(3, 6), qn = R.int(1, Math.min(3, k)), scr = R.real(50, 500, 1), inc = R.real(0.01, 0.25, 3);
    var scrc = S.round(scr * (1 + inc), 1), df = n - k - 1;
    var F = ((scrc - scr) / qn) / (scr / df), q = S.fisherQ(0.95, qn, df), rej = F > q ? 0 : 1;
    return {
      enonce: p('Unrestricted model: \\(k=' + k + '\\) regressors and a constant, \\(n=' + n + '\\), \\(\\text{RSS}=' + tx(scr) + '\\). Model restricted by \\(q=' + qn + '\\) constraint' + (qn > 1 ? 's' : '') + ': \\(\\text{RSS}_r=' + tx(scrc) + '\\). Test the constraints at the 5% level; we are given \\(f_{0.95}(' + qn + ',' + df + ')=' + tx(q, 3) + '\\).'),
      champs: [num(F, 'F', 0.02), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[F=\\frac{(\\text{RSS}_r-\\text{RSS})/q}{\\text{RSS}/(n-k-1)}=\\frac{(' + tx(scrc) + '-' + tx(scr) + ')/' + qn + '}{' + tx(scr) + '/' + df + '}=' + tx(F, 3) + '\\]' +
        p(rej === 0 ? 'Since \\(F>' + tx(q, 3) + '\\), we reject the constraints at the 5% level.' : 'Since \\(F\\leq ' + tx(q, 3) + '\\), we do not reject the constraints: the restricted model is acceptable.')
    };
  } };

  T['durbin-watson'] = { titre: 'Durbin-Watson statistic', gen: function (R) {
    var rho = R.real(-0.8, 0.9, 2);
    var dw = 2 * (1 - rho);
    var sens = R.u() < 0.5;
    return sens ? {
      enonce: p('The first-order autocorrelation coefficient of the residuals is \\(\\widehat{\\rho}=' + tx(rho) + '\\). Give the approximate value of the Durbin-Watson statistic.'),
      champs: [num(dw, 'DW', 0.01)],
      corrige: p('We have \\(DW\\approx 2(1-\\widehat{\\rho})=2\\times(1-' + (rho < 0 ? '(' + tx(rho) + ')' : tx(rho)) + ')=' + tx(dw) + '\\). ' + (dw < 1.5 ? 'A value well below 2 signals positive autocorrelation.' : dw > 2.5 ? 'A value well above 2 signals negative autocorrelation.' : 'A value close to 2 is consistent with no autocorrelation.'))
    } : {
      enonce: p('The Durbin-Watson statistic is \\(DW=' + tx(dw) + '\\). Deduce an approximate value of \\(\\widehat{\\rho}\\).'),
      champs: [num(rho, '\\widehat{\\rho}', 0.01)],
      corrige: p('From \\(DW\\approx 2(1-\\widehat{\\rho})\\), we get \\(\\widehat{\\rho}\\approx 1-DW/2=' + tx(rho) + '\\).')
    };
  } };

  /* ---------------- Data mining ---------------- */
  T['centrer-reduire'] = { titre: 'Standardizing a variable', gen: function (R) {
    var x = [R.int(2, 9), R.int(5, 14), R.int(8, 20), R.int(1, 12)];
    var n = 4, m = (x[0] + x[1] + x[2] + x[3]) / n, v = x.reduce(function (s, a) { return s + (a - m) * (a - m); }, 0) / n, sd = Math.sqrt(v);
    var i = R.int(0, 3);
    return {
      enonce: p('A variable takes the values \\(' + x.join(',\\ ') + '\\) for four individuals. Compute its mean, its standard deviation (\\(1/n\\) convention), then the standardized value of individual ' + (i + 1) + '.'),
      champs: [num(m, '\\overline{\\textbf{x}}'), num(sd, 's', 0.005), num((x[i] - m) / sd, 'z_' + (i + 1), 0.005)],
      corrige: p('We have \\(\\overline{\\textbf{x}}=' + tx(m) + '\\), \\(s^2=\\frac{1}{4}\\sum(x_j-\\overline{\\textbf{x}})^2=' + tx(v) + '\\), so \\(s=' + tx(sd, 4) + '\\).') +
        '\\[z_' + (i + 1) + '=\\frac{x_' + (i + 1) + '-\\overline{\\textbf{x}}}{s}=\\frac{' + x[i] + '-' + tx(m) + '}{' + tx(sd, 4) + '}=' + tx((x[i] - m) / sd, 4) + '\\]'
    };
  } };

  T['chi2-independance'] = { titre: 'Expected count and contribution to the chi-squared', gen: function (R) {
    var N = [[R.int(5, 40), R.int(5, 40), R.int(5, 40)], [R.int(5, 40), R.int(5, 40), R.int(5, 40)]];
    var li = N.map(function (r) { return r[0] + r[1] + r[2]; }), co = [0, 1, 2].map(function (j) { return N[0][j] + N[1][j]; }), n = li[0] + li[1];
    var i = R.int(0, 1), j = R.int(0, 2), e = li[i] * co[j] / n, ctr = Math.pow(N[i][j] - e, 2) / e;
    return {
      enonce: p('Contingency table:') + '\\[\\begin{array}{c|ccc}&b_1&b_2&b_3\\\\\\hline a_1&' + N[0].join('&') + '\\\\a_2&' + N[1].join('&') + '\\end{array}\\]' +
        p('Compute the expected count under independence of cell \\((a_' + (i + 1) + ',b_' + (j + 1) + ')\\), then its contribution to the \\(\\chi^2\\) statistic.'),
      champs: [num(e, 'n^{\\star}_{' + (i + 1) + ',' + (j + 1) + '}', 0.01), num(ctr, '\\text{contribution}', 0.005)],
      corrige: '\\[n^{\\star}_{' + (i + 1) + ',' + (j + 1) + '}=\\frac{n_{' + (i + 1) + ',\\bullet}\\,n_{\\bullet,' + (j + 1) + '}}{n}=\\frac{' + li[i] + '\\times' + co[j] + '}{' + n + '}=' + tx(e, 3) + '\\]' +
        '\\[\\frac{(n_{' + (i + 1) + ',' + (j + 1) + '}-n^{\\star})^2}{n^{\\star}}=\\frac{(' + N[i][j] + '-' + tx(e, 3) + ')^2}{' + tx(e, 3) + '}=' + tx(ctr, 4) + '\\]'
    };
  } };

  T['distance-ward'] = { titre: 'Ward distance between two classes', gen: function (R) {
    var N = R.pick([5, 6, 8, 10]), n1 = R.int(1, 3), n2 = R.int(1, 3);
    var g1 = [R.int(0, 8), R.int(0, 8)], g2 = [R.int(0, 8), R.int(0, 8)];
    if (g1[0] === g2[0] && g1[1] === g2[1]) g2[0] += 2;
    var p1 = n1 / N, p2 = n2 / N, d2 = Math.pow(g1[0] - g2[0], 2) + Math.pow(g1[1] - g2[1], 2), w = p1 * p2 / (p1 + p2) * d2;
    return {
      enonce: p('Out of ' + N + ' equally weighted individuals, class \\(C_1\\) contains ' + n1 + ' individual' + (n1 > 1 ? 's' : '') + ' with centre of gravity \\(g_1=(' + g1.join(',') + ')\\), and class \\(C_2\\) contains ' + n2 + ' with centre \\(g_2=(' + g2.join(',') + ')\\). Compute the Ward distance between the two classes.'),
      champs: [num(w, '\\Delta(C_1,C_2)', 0.005)],
      corrige: p('The weights of the classes are \\(p_1=' + n1 + '/' + N + '\\) and \\(p_2=' + n2 + '/' + N + '\\), and \\(\\lVert g_1-g_2\\rVert^2=' + d2 + '\\) :') +
        '\\[\\Delta(C_1,C_2)=\\frac{p_1p_2}{p_1+p_2}\\lVert g_1-g_2\\rVert^2=\\frac{' + tx(p1, 4) + '\\times' + tx(p2, 4) + '}{' + tx(p1 + p2, 4) + '}\\times' + d2 + '=' + tx(w, 4) + '\\]' +
        p('It is the loss of between-class inertia caused by merging \\(C_1\\) and \\(C_2\\).')
    };
  } };

  /* ---------------- Chapitre 6 : séries temporelles ---------------- */
  var CHI2_95 = [0, 3.841, 5.991, 7.815, 9.488, 11.070, 12.592, 14.067, 15.507, 16.919, 18.307, 19.675, 21.026];
  function par(v, d) { return v < 0 ? '(' + tx(v, d) + ')' : tx(v, d); }
  function coefs(R, a, b) { var x; do { x = R.pick([-1, 1]) * R.int(a, b) / 10; } while (x === 0); return x; }

  T['ljung-box'] = { titre: 'Ljung-Box test', gen: function (R) {
    var n = R.pick([60, 80, 100, 120, 150, 200]), r = [R.real(-0.3, 0.3, 2), R.real(-0.25, 0.25, 2), R.real(-0.2, 0.2, 2)];
    var termes = r.map(function (x, h) { return x * x / (n - h - 1); });
    var Q = n * (n + 2) * (termes[0] + termes[1] + termes[2]), q = CHI2_95[3], rej = Q > q ? 0 : 1;
    return {
      enonce: p('For a series of \\(n=' + n + '\\) observations, the first three sample autocorrelations are \\(\\widehat{\\rho}(1)=' + tx(r[0]) + '\\), \\(\\widehat{\\rho}(2)=' + tx(r[1]) + '\\) and \\(\\widehat{\\rho}(3)=' + tx(r[2]) + '\\). Compute the Ljung-Box statistic with \\(H=3\\) lags and conclude at the 5% level, given that the 0.95 quantile of the \\(\\chi^2\\) distribution with 3 degrees of freedom is \\(' + tx(q, 3) + '\\).'),
      champs: [num(Q, 'Q_{\\text{LB}}', 0.05), choix(rej, 'Decision', ['Reject the white noise hypothesis', 'Do not reject the white noise hypothesis'])],
      corrige: '\\[Q_{\\text{LB}}=n(n+2)\\sum_{h=1}^{3}\\frac{\\widehat{\\rho}(h)^2}{n-h}=' + n + '\\times' + (n + 2) + '\\times\\left(\\frac{' + par(r[0]) + '^2}{' + (n - 1) + '}+\\frac{' + par(r[1]) + '^2}{' + (n - 2) + '}+\\frac{' + par(r[2]) + '^2}{' + (n - 3) + '}\\right)=' + tx(Q, 3) + '\\]' +
        p('Under the white noise hypothesis, \\(Q_{\\text{LB}}\\) asymptotically follows a \\(\\chi^2\\) distribution with 3 degrees of freedom. Since \\(' + tx(Q, 3) + (rej === 0 ? '>' : '\\leq ') + tx(q, 3) + '\\), ' + (rej === 0 ? 'the white noise hypothesis is rejected at the 5% level: the series has a memory that can be exploited.' : 'the white noise hypothesis is not rejected at the 5% level.'))
    };
  } };

  T['ma1-acf'] = { titre: 'Autocorrelations of an MA(1) process', gen: function (R) {
    var mu = R.int(-5, 10), th = coefs(R, 1, 9), s2 = R.pick([1, 2, 4, 9]);
    var g0 = s2 * (1 + th * th), g1 = s2 * th, r1 = th / (1 + th * th);
    return {
      enonce: p('Consider the process \\(X_t=' + mu + '+v_t' + sgn(th) + '\\,v_{t-1}\\), where \\((v_t)\\) is a white noise with variance \\(\\sigma^2=' + s2 + '\\). Compute its variance, its autocovariance of order 1 and its autocorrelations of orders 1 and 2.'),
      champs: [num(g0, '\\gamma(0)', 0.005), num(g1, '\\gamma(1)', 0.005), num(r1, '\\rho(1)', 0.002), num(0, '\\rho(2)', 0.002)],
      corrige: '\\[\\gamma(0)=\\sigma^2(1+\\theta^2)=' + s2 + '\\times(1+' + par(th) + '^2)=' + tx(g0) + '\\qquad\\gamma(1)=\\sigma^2\\theta=' + tx(g1) + '\\]' +
        '\\[\\rho(1)=\\frac{\\theta}{1+\\theta^2}=\\frac{' + tx(th) + '}{' + tx(1 + th * th) + '}=' + tx(r1) + '\\]' +
        p('For \\(h\\geq 2\\), \\(X_t\\) and \\(X_{t+h}\\) involve no common shock: \\(\\rho(2)=0\\). One checks that \\(|\\rho(1)|\\leq 1/2\\), as for any MA(1).')
    };
  } };

  T['ar1-moments'] = { titre: 'Moments of an AR(1) process', gen: function (R) {
    var c = R.nz(-4, 6), phi = coefs(R, 2, 9), s2 = R.pick([1, 2, 4, 9]), h = R.int(2, 4);
    var mu = c / (1 - phi), g0 = s2 / (1 - phi * phi), rh = Math.pow(phi, h);
    return {
      enonce: p('Consider the stationary process \\(X_t=' + c + sgn(phi) + '\\,X_{t-1}+v_t\\), where \\((v_t)\\) is a white noise with variance \\(\\sigma^2=' + s2 + '\\). Compute its expectation, its variance and its autocorrelation of order ' + h + '.'),
      champs: [num(mu, '\\mu', 0.005), num(g0, '\\gamma(0)', 0.005), num(rh, '\\rho(' + h + ')', 0.002)],
      corrige: p('Comme \\(|\\phi|=' + tx(Math.abs(phi)) + '<1\\), the process has a stationary solution, and:') +
        '\\[\\mu=\\frac{c}{1-\\phi}=\\frac{' + c + '}{' + tx(1 - phi) + '}=' + tx(mu) + '\\qquad\\gamma(0)=\\frac{\\sigma^2}{1-\\phi^2}=\\frac{' + s2 + '}{' + tx(1 - phi * phi) + '}=' + tx(g0) + '\\qquad\\rho(' + h + ')=\\phi^{' + h + '}=' + tx(rh) + '\\]' +
        p(phi < 0 ? 'Since the coefficient is negative, the autocorrelation changes sign at each lag.' : 'The autocorrelation decays geometrically, without changing sign.')
    };
  } };

  T['yule-walker-ar2'] = { titre: 'Yule-Walker equations of an AR(2)', gen: function (R) {
    var f1, f2;
    do { f1 = coefs(R, 1, 12); f2 = coefs(R, 1, 8); } while (!(f1 + f2 < 0.95 && f2 - f1 < 0.95 && Math.abs(f2) < 0.95));
    var r1 = f1 / (1 - f2), r2 = f1 * r1 + f2, cplx = f1 * f1 + 4 * f2 < 0;
    return {
      enonce: p('Consider the process \\(X_t=' + tx(f1) + '\\,X_{t-1}' + sgn(f2) + '\\,X_{t-2}+v_t\\), where \\((v_t)\\) is a white noise. Check that it is stationary, then compute its autocorrelations of orders 1 and 2.'),
      champs: [num(r1, '\\rho(1)', 0.002), num(r2, '\\rho(2)', 0.002)],
      corrige: p('The three conditions are satisfied: \\(\\phi_1+\\phi_2=' + tx(f1 + f2) + '<1\\), \\(\\phi_2-\\phi_1=' + tx(f2 - f1) + '<1\\) and \\(|\\phi_2|=' + tx(Math.abs(f2)) + '<1\\). The Yule-Walker equations for \\(h=1\\) and \\(h=2\\), with \\(\\rho(0)=1\\) and \\(\\rho(-1)=\\rho(1)\\), give:') +
        '\\[\\rho(1)=\\phi_1+\\phi_2\\rho(1)\\quad\\text{so}\\quad\\rho(1)=\\frac{\\phi_1}{1-\\phi_2}=\\frac{' + tx(f1) + '}{' + tx(1 - f2) + '}=' + tx(r1) + '\\]' +
        '\\[\\rho(2)=\\phi_1\\rho(1)+\\phi_2=' + par(f1) + '\\times' + par(r1) + '+' + par(f2) + '=' + tx(r2) + '\\]' +
        p(cplx ? 'Since \\(\\phi_1^2+4\\phi_2<0\\), the roots of the autoregressive polynomial are complex: the autocorrelation decays while oscillating.' : 'Since \\(\\phi_1^2+4\\phi_2\\geq 0\\), the roots of the autoregressive polynomial are real: the autocorrelation decays without a pseudo-periodic cycle.')
    };
  } };

  T['arma11-moments'] = { titre: 'Representation and autocorrelations of an ARMA(1,1)', gen: function (R) {
    var phi, th;
    do { phi = coefs(R, 2, 8); th = coefs(R, 2, 8); } while (Math.abs(phi + th) < 0.05);
    var psi1 = phi + th, psi2 = psi1 * phi, r1 = (phi + th) * (1 + phi * th) / (1 + 2 * phi * th + th * th), r2 = phi * r1;
    return {
      enonce: p('Consider the process \\(X_t=' + tx(phi) + '\\,X_{t-1}+v_t' + sgn(th) + '\\,v_{t-1}\\), where \\((v_t)\\) is a white noise. Compute the coefficients \\(\\psi_1\\) and \\(\\psi_2\\) of its infinite moving average representation, then its autocorrelations of orders 1 and 2.'),
      champs: [num(psi1, '\\psi_1', 0.002), num(psi2, '\\psi_2', 0.002), num(r1, '\\rho(1)', 0.002), num(r2, '\\rho(2)', 0.002)],
      corrige: '\\[\\psi_1=\\phi+\\theta=' + tx(psi1) + '\\qquad\\psi_2=(\\phi+\\theta)\\phi=' + tx(psi2) + '\\]' +
        '\\[\\rho(1)=\\frac{(\\phi+\\theta)(1+\\phi\\theta)}{1+2\\phi\\theta+\\theta^2}=\\frac{' + tx(psi1) + '\\times' + tx(1 + phi * th) + '}{' + tx(1 + 2 * phi * th + th * th) + '}=' + tx(r1) + '\\qquad\\rho(2)=\\phi\\,\\rho(1)=' + tx(r2) + '\\]' +
        p('Beyond the first lag, the autocorrelation decays geometrically at rate \\(\\phi\\), like that of an AR(1), but from a value \\(\\rho(1)\\) that also depends on \\(\\theta\\).')
    };
  } };

  T['prevision-ar1'] = { titre: 'Forecasting an AR(1) and forecast interval', gen: function (R) {
    var mu = R.int(-5, 20), phi = R.pick([1, -1, 1]) * R.int(3, 9) / 10, s = R.pick([0.5, 1, 1.5, 2]), h = R.int(2, 4);
    var c = mu * (1 - phi), xT = mu + R.pick([-1, 1]) * R.int(2, 8) * s;
    var f = mu + Math.pow(phi, h) * (xT - mu), v = s * s * (1 - Math.pow(phi, 2 * h)) / (1 - phi * phi), e = 1.96 * Math.sqrt(v);
    return {
      enonce: p('The model \\(X_t=' + tx(c) + sgn(phi) + '\\,X_{t-1}+v_t\\) has been estimated, with \\(\\sigma=' + tx(s) + '\\), and the last observation is \\(X_T=' + tx(xT) + '\\). Compute the forecast at horizon \\(h=' + h + '\\) and the 95% forecast interval, under the normality assumption.'),
      champs: [num(f, '\\widehat{X}_T(' + h + ')', 0.01), num(f - e, '\\text{lower bound}', 0.02), num(f + e, '\\text{upper bound}', 0.02)],
      corrige: p('The expectation of the process is \\(\\mu=c/(1-\\phi)=' + tx(mu) + '\\). The forecast reverts to the mean at rate \\(\\phi^h\\):') +
        '\\[\\widehat{X}_T(' + h + ')=\\mu+\\phi^{' + h + '}(X_T-\\mu)=' + tx(mu) + '+' + par(Math.pow(phi, h)) + '\\times' + par(xT - mu) + '=' + tx(f, 3) + '\\]' +
        '\\[\\text{\\textbf{Var}}\\left(X_{T+' + h + '}-\\widehat{X}_T(' + h + ')\\right)=\\sigma^2\\,\\frac{1-\\phi^{' + (2 * h) + '}}{1-\\phi^2}=' + tx(v, 4) + '\\]' +
        p('The 95% forecast interval is therefore \\(' + tx(f, 3) + '\\pm 1{,}96\\times\\sqrt{' + tx(v, 4) + '}\\), that is \\([' + tx(f - e, 3) + '\\,;\\,' + tx(f + e, 3) + ']\\).')
    };
  } };

  T['dickey-fuller'] = { titre: 'Augmented Dickey-Fuller test', gen: function (R) {
    var sp = R.int(0, 2), cv = [-1.94, -2.86, -3.41][sp];
    var se = R.real(0.02, 0.07, 3), t = R.real(-5, -0.5, 2), g = S.round(t * se, 4), tt = g / se, rej = tt < cv ? 0 : 1;
    var reg = ['\\Delta X_t=\\gamma X_{t-1}+\\delta_1\\Delta X_{t-1}+v_t', '\\Delta X_t=\\alpha+\\gamma X_{t-1}+\\delta_1\\Delta X_{t-1}+v_t', '\\Delta X_t=\\alpha+\\beta t+\\gamma X_{t-1}+\\delta_1\\Delta X_{t-1}+v_t'][sp];
    var nom = ['without constant', 'with constant', 'with constant and trend'][sp];
    return {
      enonce: p('The regression \\(' + reg + '\\) is estimated by least squares on 200 observations, giving \\(\\widehat{\\gamma}=' + tx(g) + '\\) with a standard error of \\(' + tx(se) + '\\). Compute the test statistic and conclude at the 5% level. The asymptotic 5% critical values are \\(-1.94\\) without constant, \\(-2.86\\) with constant, \\(-3.41\\) with constant and trend.'),
      champs: [num(tt, 't_{\\widehat{\\gamma}}', 0.01), choix(rej, 'Decision', ['Reject the unit root', 'Do not reject the unit root'])],
      corrige: '\\[t_{\\widehat{\\gamma}}=\\frac{\\widehat{\\gamma}}{\\widehat{\\sigma}_{\\widehat{\\gamma}}}=\\frac{' + tx(g) + '}{' + tx(se) + '}=' + tx(tt, 3) + '\\]' +
        p('The regression is ' + nom + ': the critical value is \\(' + tx(cv) + '\\), not the quantile of the normal distribution. The test is left-tailed. Since \\(' + tx(tt, 3) + (rej === 0 ? '<' : '\\geq ') + tx(cv) + '\\), ' + (rej === 0 ? 'the unit-root hypothesis is rejected at the 5% level: the series is stationary, around a constant or a trend depending on the specification.' : 'the unit-root hypothesis is not rejected at the 5% level, which does not prove that it exists: the test has low power.'))
    };
  } };

  T['prevision-marche'] = { titre: 'Forecasting a random walk with drift', gen: function (R) {
    var b = R.pick([-1, 1, 1]) * R.int(1, 8) / 10, s = R.pick([0.5, 1, 1.5, 2, 3]), xT = R.int(50, 150), h = R.pick([4, 9, 16, 25]);
    var f = xT + h * b, e = 1.96 * s * Math.sqrt(h);
    return {
      enonce: p('A series follows the model \\(X_t=' + tx(b) + '+X_{t-1}+v_t\\), where \\((v_t)\\) is a Gaussian white noise with standard deviation \\(\\sigma=' + tx(s) + '\\). The last observation is \\(X_T=' + xT + '\\). Compute the forecast at horizon \\(h=' + h + '\\) and the bounds of the 95% forecast interval.'),
      champs: [num(f, '\\widehat{X}_T(' + h + ')', 0.01), num(f - e, '\\text{lower bound}', 0.02), num(f + e, '\\text{upper bound}', 0.02)],
      corrige: '\\[\\widehat{X}_T(' + h + ')=X_T+hb=' + xT + '+' + h + '\\times' + par(b) + '=' + tx(f) + '\\qquad\\text{\\textbf{Var}}\\left(X_{T+' + h + '}-\\widehat{X}_T(' + h + ')\\right)=h\\sigma^2=' + tx(h * s * s) + '\\]' +
        p('The 95% forecast interval is \\(' + tx(f) + '\\pm 1{,}96\\times ' + tx(s) + '\\times\\sqrt{' + h + '}\\), that is \\([' + tx(f - e, 3) + '\\,;\\,' + tx(f + e, 3) + ']\\). Its width grows like \\(\\sqrt{h}\\), without limit: there is no restoring force.')
    };
  } };

  T['demi-vie-mce'] = { titre: 'Speed of adjustment in an error correction model', gen: function (R) {
    var lam = -R.int(5, 60) / 100, k = R.int(2, 6), d0 = R.int(2, 10);
    var hl = Math.log(0.5) / Math.log(1 + lam), rest = d0 * Math.pow(1 + lam, k);
    return {
      enonce: p('In an error correction model estimated on quarterly data, the coefficient of the restoring force is \\(\\widehat{\\lambda}=' + tx(lam) + '\\). A shock puts the series \\(' + d0 + '\\) points above its equilibrium level. In the absence of new shocks, compute the deviation remaining after ' + k + ' quarters, then the half-life of the deviation, in quarters.'),
      champs: [num(rest, 'z_{' + k + '}', 0.005), num(hl, '\\text{half-life}', 0.02)],
      corrige: p('The deviation satisfies \\(z_t=(1+\\lambda)z_{t-1}\\), so \\(z_t=(1+\\lambda)^tz_0\\):') +
        '\\[z_{' + k + '}=' + d0 + '\\times' + tx(1 + lam) + '^{' + k + '}=' + tx(rest) + '\\qquad\\text{demi-vie}=\\frac{\\ln(1/2)}{\\ln(1+\\lambda)}=\\frac{\\ln(0{,}5)}{\\ln(' + tx(1 + lam) + ')}=' + tx(hl, 3) + '\\]' +
        p('The closer \\(\\lambda\\) is to 0, the slower the return to equilibrium.')
    };
  } };

  T['arch1-kurtosis'] = { titre: 'Variance and kurtosis of an ARCH(1) process', gen: function (R) {
    var w = R.pick([0.1, 0.2, 0.4, 0.5, 1]), a = R.int(1, 5) / 10;
    var v = w / (1 - a), k = 3 * (1 - a * a) / (1 - 3 * a * a);
    return {
      enonce: p('The daily returns of an asset, in percent, follow the model \\(v_t=\\sigma_t\\eta_t\\), with \\(\\sigma_t^2=' + tx(w) + '+' + tx(a) + '\\,v_{t-1}^2\\) and \\((\\eta_t)\\) independent with distribution \\(\\mathcal N(0,1)\\). Compute the unconditional variance of the returns and their kurtosis coefficient.'),
      champs: [num(v, '\\text{\\textbf{Var}}(v_t)', 0.005), num(k, '\\text{kurtosis}', 0.01)],
      corrige: '\\[\\text{\\textbf{Var}}(v_t)=\\frac{\\omega}{1-\\alpha}=\\frac{' + tx(w) + '}{' + tx(1 - a) + '}=' + tx(v) + '\\]' +
        p('Comme \\(3\\alpha^2=' + tx(3 * a * a) + '<1\\), the fourth moment is finite and:') +
        '\\[\\frac{\\mathbb{E}[v_t^4]}{\\mathbb{E}[v_t^2]^2}=3\\,\\frac{1-\\alpha^2}{1-3\\alpha^2}=3\\times\\frac{' + tx(1 - a * a) + '}{' + tx(1 - 3 * a * a) + '}=' + tx(k, 3) + '\\]' +
        p('The coefficient exceeds 3: the unconditional distribution of the returns has heavier tails than the normal distribution, although their conditional distribution is normal.')
    };
  } };

  T['garch-variance'] = { titre: 'Volatility forecast and value at risk with a GARCH(1,1)', gen: function (R) {
    var w = R.pick([0.02, 0.03, 0.05, 0.08]), a = R.int(5, 12) / 100, b = R.int(80, 92) / 100;
    if (a + b > 0.98) b = S.round(0.97 - a, 2);
    var s2T = R.real(0.5, 3, 2), eT = R.pick([-1, 1]) * R.real(0.5, 4, 1), h = R.int(5, 20);
    var sbar = w / (1 - a - b), s21 = w + a * eT * eT + b * s2T, fh = sbar + Math.pow(a + b, h - 1) * (s21 - sbar), VaR = 2.33 * Math.sqrt(s21) / 100 * 1e6;
    return {
      enonce: p('The daily returns of a portfolio, in percent, follow a GARCH(1,1): \\(\\sigma_t^2=' + tx(w) + '+' + tx(a) + '\\,v_{t-1}^2+' + tx(b) + '\\,\\sigma_{t-1}^2\\). On day \\(T\\), \\(v_T=' + tx(eT) + '\\) was observed and \\(\\sigma_T^2=' + tx(s2T) + '\\) is known. Compute the unconditional variance, tomorrow’s conditional variance, its forecast at horizon \\(h=' + h + '\\), then the one-day 99% value at risk, in euros, of a position of 1 million euros.'),
      champs: [num(sbar, '\\overline{\\sigma}^2', 0.005), num(s21, '\\sigma_{T+1}^2', 0.005), num(fh, '\\mathbb{E}[\\sigma_{T+' + h + '}^2|\\mathcal F_T]', 0.005), num(VaR, '\\text{VaR}', 50)],
      corrige: '\\[\\overline{\\sigma}^2=\\frac{\\omega}{1-\\alpha-\\beta}=\\frac{' + tx(w) + '}{' + tx(1 - a - b) + '}=' + tx(sbar) + '\\qquad\\sigma_{T+1}^2=' + tx(w) + '+' + tx(a) + '\\times' + par(eT) + '^2+' + tx(b) + '\\times' + tx(s2T) + '=' + tx(s21) + '\\]' +
        '\\[\\mathbb{E}[\\sigma_{T+' + h + '}^2|\\mathcal F_T]=\\overline{\\sigma}^2+(\\alpha+\\beta)^{' + (h - 1) + '}\\left(\\sigma_{T+1}^2-\\overline{\\sigma}^2\\right)=' + tx(fh) + '\\]' +
        p('Tomorrow’s volatility is \\(\\sigma_{T+1}=\\sqrt{' + tx(s21) + '}=' + tx(Math.sqrt(s21)) + '\\)%, and the 99% value at risk is \\(2.33\\times' + tx(Math.sqrt(s21)) + '\\,\\%\\times 1\\,000\\,000=' + tx(VaR, 0) + '\\) euros. The persistence \\(\\alpha+\\beta=' + tx(a + b) + '\\) measures the speed at which the forecast reverts to \\(\\overline{\\sigma}^2\\).')
    };
  } };

  ECO.FLASH = T;

  /* ---------------- Data mining : apprentissage supervisé et règles d'association ---------------- */
  T['imputation-tukey'] = { titre: 'Mean imputation and Tukey’s rule', gen: function (R) {
    var n = R.pick([50, 80, 100, 120, 200]), n1 = n - R.int(2, 8) * 5, s1 = R.int(20, 90), q1 = R.int(10, 30), q3 = q1 + R.int(4, 16);
    var s2 = n1 / n * s1, ei = q3 - q1;
    return {
      enonce: p('A variable is observed for ' + n1 + ' of the ' + n + ' individuals of a training set; the empirical variance of the observed values is ' + s1 + '. Missing values are replaced by the mean of the observed values. Compute the empirical variance of the completed series.') +
        p('The quartiles of the observed values are \\(Q_1=' + q1 + '\\) and \\(Q_3=' + q3 + '\\). Compute the bounds of Tukey’s rule.'),
      champs: [num(s2, 's^2', 0.01), num(q1 - 1.5 * ei, '\\text{lower bound}'), num(q3 + 1.5 * ei, '\\text{upper bound}')],
      corrige: '\\[s^2=\\frac{n_1}{n}\\,s_1^2=\\frac{' + n1 + '}{' + n + '}\\times' + s1 + '=' + tx(s2, 3) + '\\]' +
        p('The interquartile range is \\(' + q3 + '-' + q1 + '=' + ei + '\\), hence the bounds \\(' + q1 + '-1{,}5\\times' + ei + '=' + tx(q1 - 1.5 * ei) + '\\) and \\(' + q3 + '+1{,}5\\times' + ei + '=' + tx(q3 + 1.5 * ei) + '\\).')
    };
  } };

  T['matrice-confusion'] = { titre: 'Measures derived from a confusion matrix', gen: function (R) {
    var t1 = R.int(20, 80), f0 = R.int(3, 25), f1 = R.int(3, 25), t0 = R.int(40, 150), n = t1 + t0 + f1 + f0;
    return {
      enonce: p('On a test set, a classifier correctly predicts ' + t1 + ' individuals of class 1 and ' + t0 + ' of class 0; it wrongly predicts 1 for ' + f1 + ' individuals and wrongly predicts 0 for ' + f0 + '. Compute the accuracy, the precision, the recall and the specificity.'),
      champs: [num((t1 + t0) / n, '\\text{accuracy}', 0.002), num(t1 / (t1 + f1), '\\text{precision}', 0.002), num(t1 / (t1 + f0), '\\text{recall}', 0.002), num(t0 / (t0 + f1), '\\text{specificity}', 0.002)],
      corrige: '\\[\\text{accuracy}=\\frac{' + t1 + '+' + t0 + '}{' + n + '}=' + tx((t1 + t0) / n, 4) + '\\qquad\\text{precision}=\\frac{' + t1 + '}{' + t1 + '+' + f1 + '}=' + tx(t1 / (t1 + f1), 4) + '\\]' +
        '\\[\\text{recall}=\\frac{' + t1 + '}{' + t1 + '+' + f0 + '}=' + tx(t1 / (t1 + f0), 4) + '\\qquad\\text{specificity}=\\frac{' + t0 + '}{' + t0 + '+' + f1 + '}=' + tx(t0 / (t0 + f1), 4) + '\\]'
    };
  } };

  T['adaboost-poids'] = { titre: 'Weight of a learner in AdaBoost', gen: function (R) {
    var e = R.int(5, 40) / 100, a = 0.5 * Math.log((1 - e) / e);
    return {
      enonce: p('A weak learner has a weighted error \\(\\varepsilon=' + tx(e) + '\\). Compute its weight \\(\\alpha\\) in AdaBoost, then the factor by which the weight of a misclassified observation is multiplied.'),
      champs: [num(a, '\\alpha', 0.002), num(Math.exp(a), '\\mathrm{e}^{\\alpha}', 0.002)],
      corrige: '\\[\\alpha=\\frac{1}{2}\\ln\\frac{1-\\varepsilon}{\\varepsilon}=\\frac{1}{2}\\ln\\frac{' + tx(1 - e) + '}{' + tx(e) + '}=' + tx(a, 4) + '\\]' +
        p('The weight of a misclassified observation is multiplied by \\(\\mathrm{e}^{\\alpha}=\\sqrt{(1-\\varepsilon)/\\varepsilon}=' + tx(Math.exp(a), 4) + '\\), that of a correctly classified observation by \\(\\mathrm{e}^{-\\alpha}=' + tx(Math.exp(-a), 4) + '\\).')
    };
  } };

  T['gini-decoupage'] = { titre: 'Gini index of a split', gen: function (R) {
    var a1 = R.int(5, 30), a0 = R.int(1, 15), b1 = R.int(1, 15), b0 = R.int(5, 30);
    function g(x, y) { var n = x + y, p1 = x / n; return 1 - p1 * p1 - (1 - p1) * (1 - p1); }
    var n = a1 + a0 + b1 + b0, gp = g(a1 + b1, a0 + b0), gf = ((a1 + a0) * g(a1, a0) + (b1 + b0) * g(b1, b0)) / n;
    return {
      enonce: p('A node contains ' + (a1 + b1) + ' individuals of class 1 and ' + (a0 + b0) + ' of class 0. A split sends to the left ' + a1 + ' individuals of class 1 and ' + a0 + ' of class 0, and the others to the right. Compute the Gini index of the node, then the mean index of the two children, weighted by their sizes.'),
      champs: [num(gp, 'G_{\\text{parent}}', 0.002), num(gf, 'G_{\\text{children}}', 0.002)],
      corrige: p('The Gini index of a node in which the proportion of class 1 is \\(p\\) is \\(G=1-p^2-(1-p)^2=2p(1-p)\\).') +
        '\\[G_{\\text{parent}}=2\\times\\frac{' + (a1 + b1) + '}{' + n + '}\\times\\frac{' + (a0 + b0) + '}{' + n + '}=' + tx(gp, 4) + '\\]' +
        p('The left child has an index of ' + tx(g(a1, a0), 4) + ', the right child ' + tx(g(b1, b0), 4) + ', hence:') +
        '\\[G_{\\text{children}}=\\frac{' + (a1 + a0) + '\\times' + tx(g(a1, a0), 4) + '+' + (b1 + b0) + '\\times' + tx(g(b1, b0), 4) + '}{' + n + '}=' + tx(gf, 4) + '\\]' +
        p('The split reduces impurity by ' + tx(gp - gf, 4) + '.')
    };
  } };

  T['knn-vote'] = { titre: 'Classifying a point by nearest neighbours', gen: function (R) {
    var d = [], c = [];
    while (d.length < 7) { var v = R.int(5, 60) / 10; if (d.indexOf(v) < 0) { d.push(v); c.push(R.int(0, 1)); } }
    var o = d.map(function (v, i) { return i; }).sort(function (a, b) { return d[a] - d[b]; });
    function vote(k) { var s = 0; for (var j = 0; j < k; j++) s += c[o[j]]; return s * 2 > k ? 1 : 0; }
    var lig = d.map(function (v, i) { return '\\(d_' + (i + 1) + '=' + tx(v) + '\\) (class ' + c[i] + ')'; }).join(', ');
    return {
      enonce: p('The distances from a new point to the seven individuals of a training set, and their classes, are: ' + lig + '. Classify the point with the \\(k\\) nearest neighbours rule for \\(k=1\\), \\(k=3\\) and \\(k=5\\).'),
      champs: [choix(vote(1), 'k=1', ['class 0', 'class 1']), choix(vote(3), 'k=3', ['class 0', 'class 1']), choix(vote(5), 'k=5', ['class 0', 'class 1'])],
      corrige: p('By increasing distance, the individuals are ' + o.map(function (i) { return (i + 1) + ' (class ' + c[i] + ')'; }).join(', ') + '.') +
        p('The nearest neighbour is of class ' + vote(1) + '; among the three nearest, the majority class is ' + vote(3) + '; among the five nearest, ' + vote(5) + '.')
    };
  } };

  T['support-lift'] = { titre: 'Support, confidence and lift of an association rule', gen: function (R) {
    var n = R.pick([100, 200, 400, 500, 1000]), a = R.int(15, 40) * n / 100, b = R.int(10, 50) * n / 100, ab = Math.round(R.int(20, 80) / 100 * Math.min(a, b));
    var s = ab / n, c = ab / a, l = c / (b / n);
    return {
      enonce: p('Out of ' + n + ' till receipts, ' + a + ' contain product A, ' + b + ' product B, and ' + ab + ' both. Compute the support, the confidence and the lift of the rule \\(A\\Rightarrow B\\).'),
      champs: [num(s, '\\text{support}', 0.002), num(c, '\\text{confidence}', 0.002), num(l, '\\text{lift}', 0.005)],
      corrige: '\\[s(A\\cup B)=\\frac{' + ab + '}{' + n + '}=' + tx(s, 4) + '\\qquad c(A\\Rightarrow B)=\\frac{' + ab + '}{' + a + '}=' + tx(c, 4) + '\\qquad\\text{lift}=\\frac{' + tx(c, 4) + '}{' + tx(b / n, 4) + '}=' + tx(l, 4) + '\\]' +
        p(l > 1 ? 'The lift is greater than 1: A and B are bought together more often than if they were independent.' : 'The lift is less than or equal to 1: the rule reveals no positive association.')
    };
  } };

  T['silhouette'] = { titre: 'Silhouette index of an individual', gen: function (R) {
    var a = R.int(5, 40) / 10, b = R.int(5, 40) / 10;
    if (a === b) b += 0.5;
    var s = (b - a) / Math.max(a, b);
    return {
      enonce: p('An individual is on average at distance \\(a=' + tx(a) + '\\) from the other individuals of its cluster, and at distance \\(b=' + tx(b) + '\\) from the individuals of the neighbouring cluster. Compute its silhouette index.'),
      champs: [num(s, 's', 0.002)],
      corrige: '\\[s=\\frac{b-a}{\\max(a,b)}=\\frac{' + tx(b) + '-' + tx(a) + '}{' + tx(Math.max(a, b)) + '}=' + tx(s, 4) + '\\]' +
        p(s < 0 ? 'The index is negative: the individual is closer to the neighbouring cluster than to its own, it is probably misclassified.' : 'The index is positive: the individual is closer to its cluster than to the neighbouring cluster.')
    };
  } };

  T['acp-inertie'] = { titre: 'Share of inertia explained by the first axes', gen: function (R) {
    var p0 = R.int(4, 6), v = [];
    for (var i = 0; i < p0; i++) v.push(R.int(5, 30) / 10);
    v.sort(function (a, b) { return b - a; });
    var tot = v.reduce(function (s, x) { return s + x; }, 0), k = (v[0] + v[1]) / tot;
    return {
      enonce: p('The eigenvalues of a PCA are \\(' + v.map(function (x) { return tx(x); }).join(',\\ ') + '\\). Compute the total inertia and the share of inertia explained by the first factorial plane.'),
      champs: [num(tot, 'I_T', 0.01), num(k, '\\text{share}', 0.002)],
      corrige: p('The total inertia is the sum of the eigenvalues, \\(' + tx(tot) + '\\); the first plane explains the share:') +
        '\\[\\frac{\\lambda_1+\\lambda_2}{I_T}=\\frac{' + tx(v[0]) + '+' + tx(v[1]) + '}{' + tx(tot) + '}=' + tx(k, 4) + '\\]'
    };
  } };

  /* ---------------- Data mining : ANOVA, AFC et ACM ---------------- */
  T['anova-simple'] = { titre: 'Testing the equality of three group means', gen: function (R) {
    var nj = [R.int(4, 8), R.int(4, 8), R.int(4, 8)], mj = [R.int(80, 200) / 10, R.int(80, 200) / 10, R.int(80, 200) / 10], sj = [R.int(10, 120), R.int(10, 120), R.int(10, 120)];
    var n = nj[0] + nj[1] + nj[2], y = (nj[0] * mj[0] + nj[1] * mj[1] + nj[2] * mj[2]) / n;
    var sce = nj.reduce(function (s, v, j) { return s + v * Math.pow(mj[j] - y, 2); }, 0), scr = sj[0] + sj[1] + sj[2];
    var F = (sce / 2) / (scr / (n - 3)), q = S.fisherQ(0.95, 2, n - 3), rej = F > q ? 0 : 1;
    return {
      enonce: p('Three groups of sizes \\(n_1=' + nj[0] + '\\), \\(n_2=' + nj[1] + '\\) and \\(n_3=' + nj[2] + '\\) have means \\(\\overline{Y}_1=' + tx(mj[0]) + '\\), \\(\\overline{Y}_2=' + tx(mj[1]) + '\\) and \\(\\overline{Y}_3=' + tx(mj[2]) + '\\); the sums of squared deviations from each group mean are ' + sj[0] + ', ' + sj[1] + ' and ' + sj[2] + '.') +
        p('Compute the overall mean, the between-group sum of squares and the Fisher statistic, then test the equality of the three means at the 5% level; you are given \\(f_{0.95}(2,' + (n - 3) + ')=' + tx(q, 3) + '\\).'),
      champs: [num(y, '\\overline{Y}', 0.01), num(sce, '\\text{SS}_{\\text{between}}', Math.max(0.05, 0.005 * sce)), num(F, '\\widehat{F}', Math.max(0.02, 0.005 * F)), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[\\overline{Y}=\\frac{' + nj[0] + '\\times' + tx(mj[0]) + '+' + nj[1] + '\\times' + tx(mj[1]) + '+' + nj[2] + '\\times' + tx(mj[2]) + '}{' + n + '}=' + tx(y, 4) + '\\]' +
        '\\[\\text{SS}_{\\text{between}}=\\sum_{j=1}^{3}n_j\\left(\\overline{Y}_j-\\overline{Y}\\right)^2=' + tx(sce, 3) + '\\qquad\\text{SS}_{\\text{within}}=' + sj[0] + '+' + sj[1] + '+' + sj[2] + '=' + scr + '\\]' +
        '\\[\\widehat{F}=\\frac{\\text{SS}_{\\text{between}}/(k-1)}{\\text{SS}_{\\text{within}}/(n-k)}=\\frac{' + tx(sce, 3) + '/2}{' + scr + '/' + (n - 3) + '}=' + tx(F, 3) + '\\]' +
        p(rej === 0 ? 'Since \\(\\widehat{F}>' + tx(q, 3) + '\\), the equality of the means is rejected: the factor has a significant effect at the 5% level.' : 'Since \\(\\widehat{F}\\leq ' + tx(q, 3) + '\\), the equality of the means is not rejected at the 5% level.')
    };
  } };

  T['anova-tableau'] = { titre: 'Completing an analysis of variance table', gen: function (R) {
    var k = R.int(3, 5), n = R.int(4, 12) * k, sct = R.int(200, 900), sce = Math.round(sct * R.int(5, 45) / 100), scr = sct - sce;
    var cmf = sce / (k - 1), cmr = scr / (n - k), F = cmf / cmr, q = S.fisherQ(0.95, k - 1, n - k), rej = F > q ? 0 : 1;
    return {
      enonce: p('A one-way ANOVA involves \\(k=' + k + '\\) groups and \\(n=' + n + '\\) observations. The total sum of squares is \\(\\text{TSS}=' + sct + '\\) and the between-group sum of squares is \\(\\text{SS}_{\\text{between}}=' + sce + '\\). Complete the analysis of variance table and conclude at the 5% level; you are given \\(f_{0.95}(' + (k - 1) + ',' + (n - k) + ')=' + tx(q, 3) + '\\).'),
      champs: [num(scr, '\\text{SS}_{\\text{within}}', 0.01), num(cmf, '\\text{MS}_F', Math.max(0.01, 0.002 * cmf)), num(cmr, '\\text{MS}_R', Math.max(0.01, 0.002 * cmr)), num(F, '\\widehat{F}', Math.max(0.02, 0.005 * F)), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[\\begin{array}{lcccc}\\text{Source}&\\text{SS}&\\text{df}&\\text{MS}&F\\\\\\hline\\text{Between}&' + sce + '&' + (k - 1) + '&' + tx(cmf, 3) + '&' + tx(F, 3) + '\\\\\\text{Within}&' + scr + '&' + (n - k) + '&' + tx(cmr, 3) + '&\\\\\\text{Total}&' + sct + '&' + (n - 1) + '&&\\end{array}\\]' +
        p('We have \\(\\text{SS}_{\\text{within}}=\\text{TSS}-\\text{SS}_{\\text{between}}\\), and each mean square is a sum of squares divided by its degrees of freedom. ' + (rej === 0 ? 'Since \\(\\widehat{F}>' + tx(q, 3) + '\\), the equality of the means is rejected.' : 'Since \\(\\widehat{F}\\leq ' + tx(q, 3) + '\\), the equality of the means is not rejected.') +
          ' The ratio \\(\\text{SS}_{\\text{between}}/\\text{TSS}=' + tx(sce / sct, 3) + '\\) is the share of the total variability explained by the factor.')
    };
  } };

  T['anova-deux-facteurs'] = { titre: 'Sums of squares of a two-way ANOVA', gen: function (R) {
    var k2 = R.pick([2, 3]), m = R.int(3, 6), M = [[], []], i, j;
    for (i = 0; i < 2; i++) for (j = 0; j < k2; j++) M[i].push(R.int(10, 30));
    var scr = R.int(40, 300), g = 0, li = [0, 0], co = [];
    for (j = 0; j < k2; j++) co.push((M[0][j] + M[1][j]) / 2);
    for (i = 0; i < 2; i++) { for (j = 0; j < k2; j++) li[i] += M[i][j] / k2; g += li[i] / 2; }
    var sc1 = k2 * m * (Math.pow(li[0] - g, 2) + Math.pow(li[1] - g, 2)), sc2 = 0, sci = 0;
    for (j = 0; j < k2; j++) sc2 += 2 * m * Math.pow(co[j] - g, 2);
    for (i = 0; i < 2; i++) for (j = 0; j < k2; j++) sci += m * Math.pow(M[i][j] - li[i] - co[j] + g, 2);
    var dr = 2 * k2 * (m - 1), dI = k2 - 1, FI = (sci / dI) / (scr / dr), q = S.fisherQ(0.95, dI, dr), rej = FI > q ? 0 : 1;
    var tab = '\\[\\begin{array}{c|' + 'c'.repeat(k2) + '}&' + co.map(function (v, j) { return 'B_' + (j + 1); }).join('&') + '\\\\\\hline A_1&' + M[0].join('&') + '\\\\A_2&' + M[1].join('&') + '\\end{array}\\]';
    return {
      enonce: p('A balanced design crosses a factor \\(A\\) with 2 levels and a factor \\(B\\) with ' + k2 + ' levels, with \\(m=' + m + '\\) observations per cell. The cell means are:') + tab +
        p('The residual sum of squares is \\(\\text{RSS}=' + scr + '\\). Compute \\(\\text{SS}_1\\), \\(\\text{SS}_2\\) and \\(\\text{SS}_I\\), then test the interaction at the 5% level; you are given \\(f_{0.95}(' + dI + ',' + dr + ')=' + tx(q, 3) + '\\).'),
      champs: [num(sc1, '\\text{SS}_1', Math.max(0.05, 0.003 * sc1)), num(sc2, '\\text{SS}_2', Math.max(0.05, 0.003 * sc2)), num(sci, '\\text{SS}_I', Math.max(0.05, 0.003 * sci)), num(FI, '\\widehat{F}_I', Math.max(0.02, 0.005 * FI)), choix(rej, 'Decision', DEC_REJ)],
      corrige: p('Overall mean \\(' + tx(g, 3) + '\\); row means \\(' + tx(li[0], 3) + '\\) and \\(' + tx(li[1], 3) + '\\); column means \\(' + co.map(function (v) { return tx(v, 3); }).join(',\\ ') + '\\).') +
        '\\[\\text{SS}_1=k_2m\\sum_{j_1}\\left(\\overline{Y}_{j_1,\\bullet}-\\overline{Y}\\right)^2=' + tx(sc1, 3) + '\\qquad\\text{SS}_2=k_1m\\sum_{j_2}\\left(\\overline{Y}_{\\bullet,j_2}-\\overline{Y}\\right)^2=' + tx(sc2, 3) + '\\]' +
        '\\[\\text{SS}_I=m\\sum_{j_1,j_2}\\left(\\overline{Y}_{j_1,j_2}-\\overline{Y}_{j_1,\\bullet}-\\overline{Y}_{\\bullet,j_2}+\\overline{Y}\\right)^2=' + tx(sci, 3) + '\\]' +
        '\\[\\widehat{F}_I=\\frac{\\text{SS}_I/((k_1-1)(k_2-1))}{\\text{RSS}/(k_1k_2(m-1))}=\\frac{' + tx(sci, 3) + '/' + dI + '}{' + scr + '/' + dr + '}=' + tx(FI, 3) + '\\]' +
        p(rej === 0 ? 'Since \\(\\widehat{F}_I>' + tx(q, 3) + '\\), the interaction is significant: the effects of \\(A\\) and \\(B\\) cannot be interpreted separately.' : 'Since \\(\\widehat{F}_I\\leq ' + tx(q, 3) + '\\), the interaction is not significant: the main effects can be interpreted.')
    };
  } };

  T['v-cramer'] = { titre: 'Strength of association: φ² and Cramér’s V', gen: function (R) {
    var pp = R.int(2, 4), qq = R.int(2, 5), n = R.int(10, 200) * 10, d2 = R.int(20, 900) / 10, df = (pp - 1) * (qq - 1);
    var phi = d2 / n, V = Math.sqrt(phi / (Math.min(pp, qq) - 1)), c = CHI2_95[df], rej = d2 > c ? 0 : 1;
    return {
      enonce: p('Crossing two qualitative variables with \\(p=' + pp + '\\) and \\(q=' + qq + '\\) categories, observed on \\(n=' + n + '\\) individuals, gives a \\(\\chi^2\\) statistic equal to \\(' + tx(d2) + '\\). Test independence at the 5% level, then measure the strength of the association; you are given \\(\\chi^2_{0.05}(' + df + ')=' + tx(c, 3) + '\\).'),
      champs: [choix(rej, 'Decision', ['Independence is rejected', 'Independence is not rejected']), num(phi, '\\phi^2', Math.max(0.0005, 0.005 * phi)), num(V, 'V', 0.003)],
      corrige: p('Under the independence hypothesis, the statistic follows a \\(\\chi^2\\) distribution with \\((p-1)(q-1)=' + df + '\\) degrees of freedom. ' + (rej === 0 ? 'Since \\(' + tx(d2) + '>' + tx(c, 3) + '\\), independence is rejected.' : 'Since \\(' + tx(d2) + '\\leq ' + tx(c, 3) + '\\), independence is not rejected.')) +
        '\\[\\phi^2=\\frac{\\chi^2}{n}=\\frac{' + tx(d2) + '}{' + n + '}=' + tx(phi, 4) + '\\qquad V=\\sqrt{\\frac{\\phi^2}{\\min(p,q)-1}}=\\sqrt{\\frac{' + tx(phi, 4) + '}{' + (Math.min(pp, qq) - 1) + '}}=' + tx(V, 3) + '\\]' +
        p('Cramér’s \\(V\\) lies between 0 and 1: it depends neither on \\(n\\) nor on the size of the table, which makes it possible to compare associations. ' + (rej === 0 && V < 0.15 ? 'Here, the association is significant but weak: the test is sensitive to the sample size.' : ''))
    };
  } };

  function tableau(N, lig, col) {
    return '\\[\\begin{array}{c|' + 'c'.repeat(N[0].length) + '}&' + col.join('&') + '\\\\\\hline ' + N.map(function (r, i) { return lig[i] + '&' + r.join('&'); }).join('\\\\') + '\\end{array}\\]';
  }
  function marges(N) {
    var li = N.map(function (r) { return r.reduce(function (s, v) { return s + v; }, 0); });
    var co = N[0].map(function (v, j) { return N.reduce(function (s, r) { return s + r[j]; }, 0); });
    return { li: li, co: co, n: li.reduce(function (s, v) { return s + v; }, 0) };
  }

  T['profil-ligne'] = { titre: 'Row profile and average profile', gen: function (R) {
    var N = [[R.int(5, 60), R.int(5, 60), R.int(5, 60)], [R.int(5, 60), R.int(5, 60), R.int(5, 60)]], M = marges(N);
    var i = R.int(0, 1), j = R.int(0, 2), L = N[i][j] / M.li[i], c = M.co[j] / M.n;
    return {
      enonce: p('Contingency table:') + tableau(N, ['a_1', 'a_2'], ['b_1', 'b_2', 'b_3']) +
        p('Compute the component with index \\(j=' + (j + 1) + '\\) of the row profile \\(\\textbf{L}_' + (i + 1) + '\\), then the same component of the average profile \\(\\textbf{c}\\), and compare.'),
      champs: [num(L, 'L_{' + (i + 1) + ',' + (j + 1) + '}', 0.002), num(c, 'c_{' + (j + 1) + '}', 0.002)],
      corrige: '\\[L_{' + (i + 1) + ',' + (j + 1) + '}=\\frac{f_{' + (i + 1) + ',' + (j + 1) + '}}{f_{' + (i + 1) + ',\\bullet}}=\\frac{n_{' + (i + 1) + ',' + (j + 1) + '}}{n_{' + (i + 1) + ',\\bullet}}=\\frac{' + N[i][j] + '}{' + M.li[i] + '}=' + tx(L, 4) + '\\qquad c_{' + (j + 1) + '}=f_{\\bullet,' + (j + 1) + '}=\\frac{' + M.co[j] + '}{' + M.n + '}=' + tx(c, 4) + '\\]' +
        p('The full row profile is \\((' + N[i].map(function (v) { return tx(v / M.li[i], 3); }).join('\\,;\\,') + ')\\) and the average profile \\((' + M.co.map(function (v) { return tx(v / M.n, 3); }).join('\\,;\\,') + ')\\). ' +
          (L > c ? 'Category \\(b_' + (j + 1) + '\\) is over-represented in row \\(a_' + (i + 1) + '\\) compared with the whole table.' : 'Category \\(b_' + (j + 1) + '\\) is under-represented in row \\(a_' + (i + 1) + '\\) compared with the whole table.'))
    };
  } };

  T['distance-khi2'] = { titre: 'Chi-squared distance between two row profiles', gen: function (R) {
    var N = [], i, j;
    for (i = 0; i < 3; i++) N.push([R.int(5, 50), R.int(5, 50), R.int(5, 50)]);
    var M = marges(N), L = N.map(function (r, i) { return r.map(function (v) { return v / M.li[i]; }); }), c = M.co.map(function (v) { return v / M.n; });
    var d12 = 0, d1c = 0;
    for (j = 0; j < 3; j++) { d12 += Math.pow(L[0][j] - L[1][j], 2) / c[j]; d1c += Math.pow(L[0][j] - c[j], 2) / c[j]; }
    return {
      enonce: p('Contingency table:') + tableau(N, ['a_1', 'a_2', 'a_3'], ['b_1', 'b_2', 'b_3']) +
        p('Compute the squared \\(\\chi^2\\) distance between the row profiles \\(\\textbf{L}_1\\) and \\(\\textbf{L}_2\\), then between \\(\\textbf{L}_1\\) and the average profile \\(\\textbf{c}\\).'),
      champs: [num(d12, 'd^2_{\\chi^2}(\\textbf{L}_1,\\textbf{L}_2)', Math.max(0.0005, 0.01 * d12)), num(d1c, 'd^2_{\\chi^2}(\\textbf{L}_1,\\textbf{c})', Math.max(0.0005, 0.01 * d1c))],
      corrige: p('The profiles are \\(\\textbf{L}_1=(' + L[0].map(function (v) { return tx(v, 4); }).join('\\,;\\,') + ')\\), \\(\\textbf{L}_2=(' + L[1].map(function (v) { return tx(v, 4); }).join('\\,;\\,') + ')\\) and \\(\\textbf{c}=(' + c.map(function (v) { return tx(v, 4); }).join('\\,;\\,') + ')\\). Each squared difference is divided by the weight of the column:') +
        '\\[d^2_{\\chi^2}(\\textbf{L}_1,\\textbf{L}_2)=\\sum_{j=1}^{3}\\frac{(L_{1,j}-L_{2,j})^2}{f_{\\bullet,j}}=' + tx(d12, 4) + '\\qquad d^2_{\\chi^2}(\\textbf{L}_1,\\textbf{c})=' + tx(d1c, 4) + '\\]' +
        p('Weighting by \\(1/f_{\\bullet,j}\\) gives more weight to differences on rare columns.')
    };
  } };

  T['inertie-afc'] = { titre: 'Inertia of the cloud of row profiles', gen: function (R) {
    var N = [[R.int(5, 60), R.int(5, 60), R.int(5, 60)], [R.int(5, 60), R.int(5, 60), R.int(5, 60)]], M = marges(N), j;
    var c = M.co.map(function (v) { return v / M.n; }), I = [0, 0];
    for (var i = 0; i < 2; i++) for (j = 0; j < 3; j++) I[i] += M.li[i] / M.n * Math.pow(N[i][j] / M.li[i] - c[j], 2) / c[j];
    var phi = I[0] + I[1];
    return {
      enonce: p('Contingency table:') + tableau(N, ['a_1', 'a_2'], ['b_1', 'b_2', 'b_3']) +
        p('Compute the inertia \\(I(1)\\) contributed by row \\(a_1\\), the total inertia \\(\\phi^2\\) of the cloud of row profiles, and deduce the \\(\\chi^2\\) statistic.'),
      champs: [num(I[0], 'I(1)', Math.max(0.0005, 0.01 * I[0])), num(phi, '\\phi^2', Math.max(0.0005, 0.01 * phi)), num(M.n * phi, '\\chi^2', Math.max(0.05, 0.01 * M.n * phi))],
      corrige: p('The average profile is \\(\\textbf{c}=(' + c.map(function (v) { return tx(v, 4); }).join('\\,;\\,') + ')\\) and the row weights are \\(' + tx(M.li[0] / M.n, 4) + '\\) and \\(' + tx(M.li[1] / M.n, 4) + '\\).') +
        '\\[I(i)=f_{i,\\bullet}\\,d^2_{\\chi^2}(\\textbf{L}_i,\\textbf{c})\\qquad I(1)=' + tx(I[0], 4) + '\\qquad I(2)=' + tx(I[1], 4) + '\\]' +
        '\\[\\phi^2=I(1)+I(2)=' + tx(phi, 4) + '\\qquad\\chi^2=n\\,\\phi^2=' + M.n + '\\times' + tx(phi, 4) + '=' + tx(M.n * phi, 2) + '\\]' +
        p('The total inertia of the CA is therefore the \\(\\chi^2\\) statistic divided by the sample size.')
    };
  } };

  T['contribution-afc'] = { titre: 'Contribution and quality of representation of a category', gen: function (R) {
    var l1, f, p1, p2, ctr;
    do { l1 = R.int(80, 400) / 1000; f = R.int(5, 40) / 100; p1 = R.pick([-1, 1]) * R.int(2, 9) / 10; ctr = f * p1 * p1 / l1; } while (ctr > 0.9);
    p2 = R.pick([-1, 1]) * R.int(0, 6) / 10;
    var d2 = S.round(p1 * p1 + p2 * p2 + R.int(1, 30) / 100, 2), c1 = p1 * p1 / d2, c12 = (p1 * p1 + p2 * p2) / d2;
    return {
      enonce: p('In a CA, the first axis has eigenvalue \\(\\lambda_1=' + tx(l1, 3) + '\\). Row category \\(i\\) has weight \\(f_{i,\\bullet}=' + tx(f) + '\\), coordinates \\(\\psi_{i,1}=' + tx(p1) + '\\) and \\(\\psi_{i,2}=' + tx(p2) + '\\) on the first two axes, and its squared \\(\\chi^2\\) distance to the average profile is \\(' + tx(d2) + '\\).') +
        p('Compute its contribution to the inertia of the first axis, its squared cosine on this axis and the quality of its representation on the first plane.'),
      champs: [num(ctr, '\\text{CTR}_1(i)', 0.003), num(c1, '\\cos^2_1(i)', 0.003), num(c12, '\\cos^2_1(i)+\\cos^2_2(i)', 0.003)],
      corrige: '\\[\\text{CTR}_1(i)=\\frac{f_{i,\\bullet}\\,\\psi_{i,1}^2}{\\lambda_1}=\\frac{' + tx(f) + '\\times' + tx(p1 * p1, 4) + '}{' + tx(l1, 3) + '}=' + tx(ctr, 4) + '\\qquad\\cos^2_1(i)=\\frac{\\psi_{i,1}^2}{d^2_{\\chi^2}(\\textbf{L}_i,\\textbf{c})}=\\frac{' + tx(p1 * p1, 4) + '}{' + tx(d2) + '}=' + tx(c1, 4) + '\\]' +
        '\\[\\cos^2_1(i)+\\cos^2_2(i)=\\frac{' + tx(p1 * p1, 4) + '+' + tx(p2 * p2, 4) + '}{' + tx(d2) + '}=' + tx(c12, 4) + '\\]' +
        p('The contribution tells whether the category builds the axis; the squared cosine tells whether the axis represents the category well. ' + (c12 < 0.5 ? 'Here, the category is poorly represented on the first plane: its position on the map must be read with caution.' : 'Here, more than half of the deviation of the category from the average profile is captured by the first plane.'))
    };
  } };

  T['acm-inertie'] = { titre: 'Inertia of an MCA: variables and categories', gen: function (R) {
    var s = R.int(3, 6), Jv = [], J = 0;
    for (var v = 0; v < s; v++) { Jv.push(R.int(2, 5)); J += Jv[v]; }
    var w = R.int(0, s - 1), f = R.int(5, 60) / 100, IT = J / s - 1, Iv = (Jv[w] - 1) / s, Ik = (1 - f) / s;
    return {
      enonce: p('An MCA involves \\(s=' + s + '\\) qualitative variables, with respectively ' + Jv.join(', ') + ' categories. Compute the total inertia of the cloud, the inertia contributed by variable \\(V_' + (w + 1) + '\\), and the inertia contributed by one of its categories, held by a proportion \\(f_k=' + tx(f) + '\\) of the individuals.'),
      champs: [num(IT, 'I_T', 0.002), num(Iv, 'I(V_' + (w + 1) + ')', 0.002), num(Ik, 'I(k)', 0.002)],
      corrige: p('The total number of categories is \\(J=' + J + '\\).') +
        '\\[I_T=\\frac{J}{s}-1=\\frac{' + J + '}{' + s + '}-1=' + tx(IT, 4) + '\\qquad I(V_' + (w + 1) + ')=\\frac{J_' + (w + 1) + '-1}{s}=\\frac{' + (Jv[w] - 1) + '}{' + s + '}=' + tx(Iv, 4) + '\\qquad I(k)=\\frac{1-f_k}{s}=' + tx(Ik, 4) + '\\]' +
        p('These inertias depend only on the coding, not on the associations between the variables: a variable weighs more the more categories it has, and a category weighs more the rarer it is.')
    };
  } };

  T['benzecri'] = { titre: 'Benzécri correction of the eigenvalues', gen: function (R) {
    var s = R.int(3, 6), mu = [], k;
    var a = R.int(15, 45) / 100;
    mu.push(S.round(1 / s + a, 3));
    for (k = 1; k < 4; k++) mu.push(S.round(1 / s + a * R.int(5, 60) / 100 / k, 3));
    mu.sort(function (x, y) { return y - x; });
    var b = mu.map(function (m) { return Math.pow(s / (s - 1), 2) * Math.pow(m - 1 / s, 2); }), tot = b.reduce(function (x, y) { return x + y; }, 0);
    return {
      enonce: p('An MCA involves \\(s=' + s + '\\) variables. Its first four eigenvalues, which all exceed \\(1/s\\), are \\(' + mu.map(function (m) { return tx(m, 3); }).join(',\\ ') + '\\). Compute the Benzécri corrected eigenvalue of the first axis and its corrected share of inertia among these four axes.'),
      champs: [num(b[0], '\\mu_1^{\\text{Benz}}', Math.max(0.0005, 0.01 * b[0])), num(b[0] / tot, '\\text{share}', 0.003)],
      corrige: '\\[\\mu_k^{\\text{Benz}}=\\left(\\frac{s}{s-1}\\right)^2\\left(\\mu_k-\\frac{1}{s}\\right)^2\\qquad\\mu_1^{\\text{Benz}}=\\left(\\frac{' + s + '}{' + (s - 1) + '}\\right)^2\\left(' + tx(mu[0], 3) + '-' + tx(1 / s, 4) + '\\right)^2=' + tx(b[0], 4) + '\\]' +
        p('The four corrected values are \\(' + b.map(function (x) { return tx(x, 4); }).join(',\\ ') + '\\), summing to \\(' + tx(tot, 4) + '\\); the corrected share of the first axis is therefore \\(' + tx(b[0] / tot, 3) + '\\), compared with \\(' + tx(mu[0] / (mu[0] + mu[1] + mu[2] + mu[3]), 3) + '\\) before correction among these four axes.') +
        p('The correction makes the first axis appear far more dominant than the raw eigenvalues suggested; Greenacre criticises it for overstating this dominance.')
    };
  } };

  T['acm-eta2'] = { titre: 'Eigenvalue and contributions from correlation ratios', gen: function (R) {
    var s = R.int(3, 5), e = [];
    for (var v = 0; v < s; v++) e.push(R.int(5, 80) / 100);
    var mu = e.reduce(function (x, y) { return x + y; }, 0) / s, w = R.int(0, s - 1), ctr = e[w] / (s * mu);
    return {
      enonce: p('In an MCA on \\(s=' + s + '\\) variables, the correlation ratios of the variables with the first axis are \\(' + e.map(function (x, v) { return '\\eta^2_{' + (v + 1) + ',1}=' + tx(x); }).join(',\\ ') + '\\). Compute the first eigenvalue, then the contribution of variable \\(V_' + (w + 1) + '\\) to the inertia of the axis.'),
      champs: [num(mu, '\\mu_1', 0.002), num(ctr, '\\text{CTR}_1(V_' + (w + 1) + ')', 0.003)],
      corrige: '\\[\\mu_1=\\frac{1}{s}\\sum_{v=1}^{s}\\eta^2_{v,1}=\\frac{' + e.map(function (x) { return tx(x); }).join('+') + '}{' + s + '}=' + tx(mu, 4) + '\\]' +
        p('The contribution of a variable is the sum of the contributions of its categories, that is:') +
        '\\[\\text{CTR}_1(V_' + (w + 1) + ')=\\frac{\\eta^2_{' + (w + 1) + ',1}}{s\\,\\mu_1}=\\frac{' + tx(e[w]) + '}{' + s + '\\times' + tx(mu, 4) + '}=' + tx(ctr, 4) + '\\]' +
        p('The contributions of the ' + s + ' variables sum to 1; a variable whose correlation ratio exceeds the mean \\(\\mu_1\\) contributes more than its share \\(1/s\\).')
    };
  } };

  /* ---------------- Économétrie, chapitre 7 ---------------- */
  T['poisson-taux'] = { titre: 'Incidence rate ratio of a Poisson model', gen: function (R) {
    var b0 = -R.int(5, 20) / 10, b = R.pick([-1, 1]) * R.int(5, 40) / 100, x = R.int(1, 5);
    var l = Math.exp(b0 + b * x);
    return {
      enonce: p('In a Poisson model, \\(\\ln\\mathbb E[Y\\,|\\,x]=' + tx(b0) + sgn(b) + 'x\\). Compute the predicted mean number of events for \\(x=' + x + '\\), the incidence rate ratio of \\(x\\), and the probability of observing no event for \\(x=' + x + '\\).'),
      champs: [num(l, '\\lambda', 0.002), num(Math.exp(b), '\\mathrm{e}^{b}', 0.002), num(Math.exp(-l), 'P(Y=0)', 0.002)],
      corrige: '\\[\\lambda=\\exp(' + tx(b0) + sgn(b) + '\\times' + x + ')=' + tx(l, 4) + '\\qquad\\mathrm{e}^{b}=' + tx(Math.exp(b), 4) + '\\qquad P(Y=0)=\\mathrm{e}^{-\\lambda}=' + tx(Math.exp(-l), 4) + '\\]' +
        p('A one-unit increase in \\(x\\) multiplies the mean number of events by ' + tx(Math.exp(b), 4) + ', that is a change of ' + tx(100 * (Math.exp(b) - 1), 1) + ' %.')
    };
  } };

  T['tobit-effet'] = { titre: 'Marginal effect in a Tobit model', gen: function (R) {
    var xb = R.int(-15, 15) / 10, sig = R.int(10, 30) / 10, b = R.int(2, 20) / 10, z = xb / sig;
    function Ph(t) { var u = Math.abs(t), k = 1 / (1 + 0.2316419 * u), d = Math.exp(-u * u / 2) / Math.sqrt(2 * Math.PI), q = 1 - d * k * (0.31938153 + k * (-0.356563782 + k * (1.781477937 + k * (-1.821255978 + k * 1.330274429)))); return t >= 0 ? q : 1 - q; }
    var P = Ph(z);
    return {
      enonce: p('In a Tobit model censored at 0, the index of an individual is \\(\\textbf{x}_i^T\\textbf{b}=' + tx(xb) + '\\), with \\(\\sigma=' + tx(sig) + '\\). The coefficient of a variable is ' + tx(b) + '. Compute the probability that the individual is uncensored, then the marginal effect of the variable on \\(\\mathbb E[Y_i\\,|\\,\\textbf{x}_i]\\).'),
      champs: [num(P, '\\Phi(z_i)', 0.005), num(P * b, '\\text{marginal effect}', 0.005)],
      corrige: p('We have \\(z_i=' + tx(xb) + '/' + tx(sig) + '=' + tx(z, 4) + '\\), hence \\(P(Y_i>0)=\\Phi(z_i)\\approx ' + tx(P, 4) + '\\).') +
        '\\[\\frac{\\partial\\mathbb E[Y_i\\,|\\,\\textbf{x}_i]}{\\partial x_{i,j}}=\\Phi(z_i)\\,b_j\\approx ' + tx(P, 4) + '\\times' + tx(b) + '=' + tx(P * b, 4) + '\\]'
    };
  } };

  /* ---------------- Économétrie appliquée ---------------- */
  T['doubles-differences'] = { titre: 'Difference-in-differences estimator', gen: function (R) {
    var c0 = R.int(40, 70), c1 = c0 + R.int(-5, 8), t0 = c0 + R.int(-10, 10), t1 = t0 + (c1 - c0) + R.int(-6, 9);
    var dd = (t1 - t0) - (c1 - c0);
    return {
      enonce: p('The mean outcome of a treated group goes from ' + t0 + ' before the reform to ' + t1 + ' after; that of a control group goes from ' + c0 + ' to ' + c1 + '. Compute the difference-in-differences estimator.'),
      champs: [num(dd, '\\widehat{\\delta}', 0.001)],
      corrige: '\\[\\widehat{\\delta}=(' + t1 + '-' + t0 + ')-(' + c1 + '-' + c0 + ')=' + (t1 - t0) + (c1 - c0 < 0 ? '+' + (c0 - c1) : '-' + (c1 - c0)) + '=' + dd + '\\]' +
        p('It attributes to the reform the gap in evolution between the two groups, assuming that the treated group would have evolved like the control group without it.')
    };
  } };

  T['wald-late'] = { titre: 'Wald estimator and local treatment effect', gen: function (R) {
    var p0 = R.int(5, 30) / 100, p1 = p0 + R.int(10, 50) / 100, y0 = R.int(100, 200) * 10, eff = R.int(2, 40) * 10, y1 = y0 + eff * (p1 - p0);
    y1 = Math.round(y1);
    var w = (y1 - y0) / (p1 - p0);
    return {
      enonce: p('A binary instrument \\(Z\\) raises the share of treated individuals from ' + tx(p0) + ' (for \\(Z=0\\)) to ' + tx(p1) + ' (for \\(Z=1\\)). The mean outcome is ' + y0 + ' for \\(Z=0\\) and ' + y1 + ' for \\(Z=1\\). Compute the Wald estimator.'),
      champs: [num(w, '\\widehat{b}_{\\text{Wald}}', Math.max(0.5, Math.abs(w) * 0.005))],
      corrige: '\\[\\widehat{b}_{\\text{Wald}}=\\frac{' + y1 + '-' + y0 + '}{' + tx(p1) + '-' + tx(p0) + '}=\\frac{' + (y1 - y0) + '}{' + tx(p1 - p0) + '}=' + tx(w, 2) + '\\]' +
        p('Under the monotonicity assumption, this is the average treatment effect on compliers, the ' + tx(100 * (p1 - p0), 0) + '% of individuals whose treatment is changed by the instrument.')
    };
  } };

  T['synthetique-poids'] = { titre: 'Weight of a synthetic control with two control units', gen: function (R) {
    var a = R.int(40, 55), b = a + R.int(8, 20), w = R.int(2, 8) / 10, y = Math.round((w * a + (1 - w) * b) * 10) / 10;
    var a2 = a + R.int(1, 4), b2 = b + R.int(1, 6), eff = R.int(-5, 5), yt = Math.round((w * a2 + (1 - w) * b2 + eff) * 10) / 10;
    return {
      enonce: p('Before the policy, the treated unit is ' + tx(y) + ', and two control units are ' + a + ' and ' + b + '. Find the weight \\(w\\) of the first control unit, such that \\(w\\times' + a + '+(1-w)\\times' + b + '=' + tx(y) + '\\). After the policy, the treated unit is ' + tx(yt) + ' and the controls ' + a2 + ' and ' + b2 + ': estimate the effect of the policy.'),
      champs: [num(w, 'w', 0.005), num(yt - (w * a2 + (1 - w) * b2), '\\widehat{\\tau}', 0.05)],
      corrige: '\\[w=\\frac{' + b + '-' + tx(y) + '}{' + b + '-' + a + '}=' + tx(w, 3) + '\\]' +
        p('After the policy, the synthetic unit is \\(' + tx(w) + '\\times' + a2 + '+' + tx(1 - w) + '\\times' + b2 + '=' + tx(w * a2 + (1 - w) * b2, 2) + '\\), hence the estimated effect \\(' + tx(yt) + '-' + tx(w * a2 + (1 - w) * b2, 2) + '=' + tx(yt - (w * a2 + (1 - w) * b2), 2) + '\\).')
    };
  } };

  T['hausman-simple'] = { titre: 'Hausman test on a coefficient', gen: function (R) {
    var bfe = R.int(-30, 30) / 100, bre = bfe + R.pick([-1, 1]) * R.int(1, 15) / 100, vfe = R.int(20, 60) / 10000, vre = vfe - R.int(5, 15) / 10000;
    var H = Math.pow(bfe - bre, 2) / (vfe - vre);
    return {
      enonce: p('The fixed effects estimator of a coefficient is ' + tx(bfe) + ', with variance ' + tx(vfe, 4) + '; the random effects estimator is ' + tx(bre) + ', with variance ' + tx(vre, 4) + '. Compute the Hausman statistic and conclude at the 5% level (the quantile of the \\(\\chi^2(1)\\) distribution is 3.84).'),
      champs: [num(H, 'H', Math.max(0.01, H * 0.005)), choix(H > 3.841 ? 0 : 1, '\\text{decision}', ['fixed effects', 'random effects'])],
      corrige: '\\[H=\\frac{(\\widehat{b}_{\\text{FE}}-\\widehat{b}_{\\text{RE}})^2}{\\text{\\textbf{Var}}(\\widehat{b}_{\\text{FE}})-\\text{\\textbf{Var}}(\\widehat{b}_{\\text{RE}})}=\\frac{(' + tx(bfe - bre, 2) + ')^2}{' + tx(vfe - vre, 4) + '}=' + tx(H, 3) + '\\]' +
        p(H > 3.841 ? 'The null hypothesis is rejected: the individual effects are correlated with the regressors, and fixed effects are retained.' : 'The null hypothesis is not rejected: random effects, which are more precise, can be retained.')
    };
  } };

  /* ---------------- Intelligence artificielle ---------------- */
  T['cout-requete'] = { titre: 'Cost of processing by API', gen: function (R) {
    var n = R.pick([500, 1000, 2000, 5000, 10000]), ti = R.int(2, 30) * 100, to = R.int(1, 10) * 50, pi = R.pick([0.15, 0.5, 1, 2.5, 3]), po = pi * R.pick([2, 4, 5]);
    var c = n * (ti * pi + to * po) / 1e6;
    return {
      enonce: p('A script sends ' + n + ' requests of ' + ti + ' tokens each, and receives ' + to + ' tokens per answer. The model costs ' + tx(pi) + ' euro per million tokens read and ' + tx(po) + ' euros per million tokens produced. Compute the total number of tokens read, then the total cost in euros.'),
      champs: [num(n * ti, '\\text{tokens read}', 1), num(c, '\\text{cost}', Math.max(0.01, c * 0.005))],
      corrige: '\\[' + n + '\\times' + ti + '=' + (n * ti) + '\\ \\text{tokens read}\\qquad ' + n + '\\times' + to + '=' + (n * to) + '\\ \\text{tokens produced}\\]' +
        '\\[\\text{cost}=\\frac{' + (n * ti) + '\\times' + tx(pi) + '+' + (n * to) + '\\times' + tx(po) + '}{10^6}=' + tx(c, 3) + '\\ \\text{euros}\\]'
    };
  } };

  T['memoire-poids'] = { titre: 'Memory taken by the weights of a model', gen: function (R) {
    var P = R.pick([1, 3, 7, 8, 13, 14, 32, 70]), b = R.pick([4, 8, 16]), go = P * b / 8;
    return {
      enonce: p('A model has ' + P + ' billion parameters, each stored on ' + b + ' bits. Compute the memory taken by its weights, in gigabytes (one billion bytes), then say whether it fits in a 24 GB graphics card.'),
      champs: [num(go, '\\text{GB}', 0.01), choix(go <= 24 ? 0 : 1, '\\text{24 GB}', ['it fits', 'it does not fit'])],
      corrige: '\\[' + P + '\\times 10^9\\times\\frac{' + b + '}{8}\\ \\text{bytes}=' + tx(go) + '\\ \\text{GB}\\]' +
        p(go <= 24 ? 'The weights fit in 24 GB; some memory is still needed for the context.' : 'The weights do not fit in 24 GB: the model must be quantised further, or a smaller model chosen.')
    };
  } };

  T['softmax-temp'] = { titre: 'Probabilities of a softmax with temperature', gen: function (R) {
    var z = [R.int(10, 40) / 10, R.int(0, 30) / 10, R.int(-10, 20) / 10], T = R.pick([0.5, 1, 1.5, 2]);
    var e = z.map(function (v) { return Math.exp(v / T); }), s = e[0] + e[1] + e[2];
    return {
      enonce: p('A model assigns the scores (logits) \\(' + z.map(function (v) { return tx(v); }).join(',\\ ') + '\\) to three candidate tokens. With a temperature \\(T=' + tx(T) + '\\), compute the probability of drawing the first token.'),
      champs: [num(e[0] / s, 'p_1', 0.003)],
      corrige: '\\[p_1=\\frac{\\mathrm{e}^{z_1/T}}{\\mathrm{e}^{z_1/T}+\\mathrm{e}^{z_2/T}+\\mathrm{e}^{z_3/T}}=\\frac{' + tx(e[0], 3) + '}{' + tx(e[0], 3) + '+' + tx(e[1], 3) + '+' + tx(e[2], 3) + '}=' + tx(e[0] / s, 4) + '\\]' +
        p('A lower temperature concentrates probability on the token with the highest score; a higher temperature spreads it out.')
    };
  } };

  T['fiabilite-etapes'] = { titre: 'Reliability of a multi-step agent', gen: function (R) {
    var p0 = R.int(900, 995) / 1000, n = R.int(3, 25);
    return {
      enonce: p('An agent chains ' + n + ' independent steps, each succeeding with probability ' + tx(p0, 3) + '. Compute the probability that it completes the whole task, then the mean number of failures out of 1,000 tasks.'),
      champs: [num(Math.pow(p0, n), 'P', 0.003), num(1000 * (1 - Math.pow(p0, n)), '\\text{failures}', 2)],
      corrige: '\\[P=' + tx(p0, 3) + '^{' + n + '}=' + tx(Math.pow(p0, n), 4) + '\\]' +
        p('Out of 1,000 tasks, about ' + tx(1000 * (1 - Math.pow(p0, n)), 0) + ' fail: the reliability of a chain decreases quickly with its length.')
    };
  } };

  T['cosinus-vecteurs'] = { titre: 'Cosine similarity of two embeddings', gen: function (R) {
    var u = [R.int(-4, 5), R.int(-4, 5), R.int(-4, 5)], v = [R.int(-4, 5), R.int(-4, 5), R.int(-4, 5)];
    if (!u[0] && !u[1] && !u[2]) u[0] = 1; if (!v[0] && !v[1] && !v[2]) v[1] = 1;
    var ps = u[0] * v[0] + u[1] * v[1] + u[2] * v[2], nu = Math.sqrt(u[0] * u[0] + u[1] * u[1] + u[2] * u[2]), nv = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]);
    return {
      enonce: p('Compute the scalar product, then the cosine similarity of the embeddings \\(u=(' + u.join(',') + ')\\) and \\(v=(' + v.join(',') + ')\\).'),
      champs: [num(ps, 'u\\cdot v', 0.001), num(ps / (nu * nv), '\\cos(u,v)', 0.003)],
      corrige: '\\[u\\cdot v=' + ps + '\\qquad\\lVert u\\rVert=' + tx(nu, 4) + '\\qquad\\lVert v\\rVert=' + tx(nv, 4) + '\\qquad\\cos(u,v)=\\frac{' + ps + '}{' + tx(nu, 4) + '\\times' + tx(nv, 4) + '}=' + tx(ps / (nu * nv), 4) + '\\]'
    };
  } };

  T['minutes-actions'] = { titre: 'Minutes used by a scheduled workflow', gen: function (R) {
    var f = R.pick([5, 10, 15, 20, 30, 60]), d = R.int(1, 5), q = R.pick([2000, 3000]);
    var m = 60 / f * 24 * 30 * d;
    return {
      enonce: p('A GitHub Actions workflow runs every ' + f + ' minutes and lasts ' + d + ' minute' + (d > 1 ? 's' : '') + '. How many minutes does it use in 30 days? Is the quota of ' + q + ' minutes of a private repository enough?'),
      champs: [num(m, '\\text{minutes}', 1), choix(m <= q ? 0 : 1, '\\text{quota}', ['it is enough', 'it is not enough'])],
      corrige: '\\[\\frac{60}{' + f + '}\\times 24\\times 30\\times' + d + '=' + m + '\\ \\text{minutes}\\]' +
        p(m <= q ? 'The quota is enough.' : 'The quota is exceeded: the repository can be made public, with no secret or personal data, or the frequency of runs reduced.')
    };
  } };

  /* ---------------- Décembre 2026 : Jarque-Bera, lasso, logit ordonné, Bayes naïf, DBSCAN ---------------- */
  T['jarque-bera'] = { titre: 'Jarque-Bera statistic', gen: function (R) {
    var n = R.pick([50, 80, 100, 150, 200, 300, 500]), Sk = R.int(-8, 8) / 10, K = R.int(25, 55) / 10;
    var jb = n / 6 * (Sk * Sk + (K - 3) * (K - 3) / 4), rej = jb > 5.99 ? 0 : 1;
    return {
      enonce: p('The residuals of a regression estimated on \\(n=' + n + '\\) observations have a skewness coefficient \\(S=' + tx(Sk) + '\\) and a kurtosis coefficient \\(K=' + tx(K) + '\\). Compute the Jarque-Bera statistic and conclude at the 5% level, given that the 0.95 quantile of the \\(\\chi^2\\) distribution with two degrees of freedom equals 5.99.'),
      champs: [num(jb, '\\text{JB}', 0.02), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[\\text{JB}=\\frac{' + n + '}{6}\\left((' + tx(Sk) + ')^2+\\frac{(' + tx(K) + '-3)^2}{4}\\right)=' + tx(jb, 3) + '\\]' +
        p(rej === 0 ? 'The statistic exceeds 5.99: the hypothesis of normal disturbances is rejected.' : 'The statistic does not exceed 5.99: the hypothesis of normal disturbances is not rejected.')
    };
  } };

  T['lasso-seuil'] = { titre: 'Ridge and lasso estimates with orthonormal regressors', gen: function (R) {
    var b = R.int(-30, 30) / 10, lam = R.pick([0.5, 1, 1.5, 2, 3, 4]);
    if (b === 0) b = 1.2;
    var rid = b / (1 + lam), las = (b > 0 ? 1 : -1) * Math.max(Math.abs(b) - lam / 2, 0);
    return {
      enonce: p('The regressors are centred and orthonormal, and the least squares estimate of a coefficient equals \\(\\widehat{b}_j=' + tx(b) + '\\). Compute its ridge regression and lasso estimates, for \\(\\lambda=' + tx(lam) + '\\).'),
      champs: [num(rid, '\\widehat{b}_{j,\\text{ridge}}', 0.002), num(las, '\\widehat{b}_{j,\\text{lasso}}', 0.002)],
      corrige: '\\[\\widehat{b}_{j,\\text{ridge}}=\\frac{' + tx(b) + '}{1+' + tx(lam) + '}=' + tx(rid, 4) + '\\qquad\\widehat{b}_{j,\\text{lasso}}=\\text{sign}(\\widehat{b}_j)\\max\\left(|' + tx(b) + '|-' + tx(lam / 2) + ',0\\right)=' + tx(las, 4) + '\\]' +
        p(las === 0 ? 'The threshold \\(\\lambda/2\\) exceeds the absolute value of the coefficient: the lasso sets it to zero, whereas ridge regression only shrinks it.' : 'The lasso subtracts \\(\\lambda/2\\) from the absolute value of the coefficient; ridge regression divides it by \\(1+\\lambda\\).')
    };
  } };

  T['logit-ordonne'] = { titre: 'Probabilities of an ordered logit', gen: function (R) {
    var c1 = R.int(-20, 0) / 10, c2 = c1 + R.int(10, 25) / 10, v = R.int(-15, 15) / 10;
    function L(t) { return 1 / (1 + Math.exp(-t)); }
    var p0 = L(c1 - v), p1 = L(c2 - v) - L(c1 - v), p2 = 1 - L(c2 - v);
    return {
      enonce: p('In an ordered logit with three categories (0, 1 and 2), the thresholds equal \\(c_1=' + tx(c1) + '\\) and \\(c_2=' + tx(c2) + '\\), and the index of an individual equals \\(\\textbf{x}_i^T\\textbf{b}=' + tx(v) + '\\). Compute the probabilities of the three categories, with \\(\\Lambda(t)=1/(1+\\mathrm{e}^{-t})\\).'),
      champs: [num(p0, '\\mathbb{P}(Y_i=0)', 0.003), num(p1, '\\mathbb{P}(Y_i=1)', 0.003), num(p2, '\\mathbb{P}(Y_i=2)', 0.003)],
      corrige: '\\[\\mathbb{P}(Y_i\\leq 0)=\\Lambda(' + tx(c1) + '-(' + tx(v) + '))=' + tx(p0, 4) + '\\qquad\\mathbb{P}(Y_i\\leq 1)=\\Lambda(' + tx(c2) + '-(' + tx(v) + '))=' + tx(p0 + p1, 4) + '\\]' +
        p('Hence \\(\\mathbb{P}(Y_i=0)\\approx ' + tx(p0, 3) + '\\), \\(\\mathbb{P}(Y_i=1)\\approx ' + tx(p1, 3) + '\\) and \\(\\mathbb{P}(Y_i=2)\\approx ' + tx(p2, 3) + '\\).')
    };
  } };

  T['bayes-naif'] = { titre: 'Posterior probability of a naive Bayes classifier', gen: function (R) {
    var pi = R.int(10, 50) / 100, a1 = R.int(20, 60) / 100, a0 = R.int(2, 15) / 100, b1 = R.int(1, 10) / 100, b0 = R.int(10, 40) / 100;
    var s1 = pi * a1 * (1 - b1), s0 = (1 - pi) * a0 * (1 - b0), post = s1 / (s1 + s0);
    return {
      enonce: p('According to a filter, spam makes up ' + tx(100 * pi, 0) + '% of emails. Word A appears in ' + tx(100 * a1, 0) + '% of spam emails and in ' + tx(100 * a0, 0) + '% of the others; word B in ' + tx(100 * b1, 0) + '% of spam emails and in ' + tx(100 * b0, 0) + '% of the others. An email contains A but not B. Compute, under the naive Bayes assumption, the posterior probability that it is spam.'),
      champs: [num(post, '\\mathbb{P}(\\text{spam}\\,|\\,A,\\bar{B})', 0.003)],
      corrige: '\\[\\frac{' + tx(pi) + '\\times ' + tx(a1) + '\\times ' + tx(1 - b1) + '}{' + tx(pi) + '\\times ' + tx(a1) + '\\times ' + tx(1 - b1) + '+' + tx(1 - pi) + '\\times ' + tx(a0) + '\\times ' + tx(1 - b0) + '}=\\frac{' + tx(s1, 5) + '}{' + tx(s1 + s0, 5) + '}\\approx ' + tx(post, 4) + '\\]' +
        p('The two words are assumed independent within each class: the likelihood of a class is the product of the probabilities of each word, present or absent.')
    };
  } };

  T['dbscan-points'] = { titre: 'Core points and noise for DBSCAN', gen: function (R) {
    var x = [], v = 0;
    for (var i = 0; i < 9; i++) { v += R.pick([0.5, 0.5, 1, 1, 1.5, 2, 3]); x.push(v); }
    var eps = R.pick([1, 1.5]), m = R.pick([3, 3, 4]);
    var SEPD = '; ';
    var vois = x.map(function (a) { return x.filter(function (b) { return Math.abs(a - b) <= eps + 1e-9; }).length; });
    var cen = vois.map(function (k) { return k >= m; });
    var bord = x.map(function (a, i) { return !cen[i] && x.some(function (b, j) { return cen[j] && Math.abs(a - b) <= eps + 1e-9; }); });
    var nc = cen.filter(Boolean).length, nb = x.filter(function (a, i) { return !cen[i] && !bord[i]; }).length;
    return {
      enonce: p('DBSCAN is applied, with \\(\\varepsilon=' + tx(eps) + '\\) and \\(m=' + m + '\\) (the point itself included), to nine points on a line with abscissae ' + x.map(function (a) { return '\\(' + tx(a) + '\\)'; }).join(SEPD) + '. How many points are core points? How many are noise?'),
      champs: [num(nc, '\\text{core points}', 0), num(nb, '\\text{noise}', 0)],
      corrige: p('Sizes of the \\(\\varepsilon\\)-neighbourhoods, point included: ' + x.map(function (a, i) { return '\\(' + tx(a) + '\\) (' + vois[i] + ')'; }).join(SEPD) + '.') +
        p('The points whose neighbourhood contains at least ' + m + ' points are core points (' + nc + '); the others are border points if they are neighbours of a core point, noise otherwise (' + nb + ').')
    };
  } };

  /* ---------------- Intelligence artificielle, chapitre 2 : les fondements ---------------- */
  T['attention-poids'] = { titre: 'Attention weights of a token', gen: function (R) {
    var sc = [R.int(-2, 3), R.int(-2, 3), R.int(-2, 3)];
    var e = sc.map(function (x) { return Math.exp(x); }), tot = e[0] + e[1] + e[2];
    var a = e.map(function (x) { return x / tot; });
    return {
      enonce: p('The attention scores of a token for the three tokens of the text are \\(s_1=' + tx(sc[0]) + '\\), \\(s_2=' + tx(sc[1]) + '\\) and \\(s_3=' + tx(sc[2]) + '\\). Compute the attention weights obtained with the softmax function.'),
      champs: [num(a[0], 'a_1', 0.003), num(a[1], 'a_2', 0.003), num(a[2], 'a_3', 0.003)],
      corrige: '\\[a_j=\\frac{\\mathrm{e}^{s_j}}{\\mathrm{e}^{' + tx(sc[0]) + '}+\\mathrm{e}^{' + tx(sc[1]) + '}+\\mathrm{e}^{' + tx(sc[2]) + '}}\\qquad\\mathrm{e}^{s_1}+\\mathrm{e}^{s_2}+\\mathrm{e}^{s_3}\\approx ' + tx(tot, 3) + '\\]' +
        p('Hence \\(a_1\\approx ' + tx(a[0], 3) + '\\), \\(a_2\\approx ' + tx(a[1], 3) + '\\) and \\(a_3\\approx ' + tx(a[2], 3) + '\\): the weights are positive and sum to 1.')
    };
  } };

  T['perplexite'] = { titre: 'Cross-entropy loss and perplexity', gen: function (R) {
    var pr = [R.pick([0.5, 0.25, 0.125, 0.8, 0.4, 0.2, 0.1]), R.pick([0.5, 0.25, 0.8, 0.4, 0.2]), R.pick([0.5, 0.25, 0.125, 0.8, 0.4])];
    var L = -(Math.log(pr[0]) + Math.log(pr[1]) + Math.log(pr[2])) / 3, ppl = Math.exp(L);
    return {
      enonce: p('On a text of three tokens, a model assigns the right tokens the probabilities \\(' + tx(pr[0]) + '\\), \\(' + tx(pr[1]) + '\\) and \\(' + tx(pr[2]) + '\\). Compute the cross-entropy loss and the perplexity.'),
      champs: [num(L, '\\mathcal L', 0.005), num(ppl, '\\text{perplexity}', 0.01)],
      corrige: '\\[\\mathcal L=-\\frac{1}{3}\\left(\\ln ' + tx(pr[0]) + '+\\ln ' + tx(pr[1]) + '+\\ln ' + tx(pr[2]) + '\\right)\\approx ' + tx(L, 4) + '\\qquad\\exp(\\mathcal L)\\approx ' + tx(ppl, 3) + '\\]' +
        p('Perplexity is the inverse of the geometric mean of the probabilities of the right tokens: the model hesitates as if between ' + tx(ppl, 2) + ' equally likely tokens.')
    };
  } };

  T['parametres-transformer'] = { titre: 'Number of parameters of a Transformer', gen: function (R) {
    var L = R.pick([24, 32, 40, 48, 60, 80]), d = R.pick([2048, 3072, 4096, 5120, 6144, 8192]);
    var N = 12 * L * d * d / 1e9;
    return {
      enonce: p('A Transformer stacks \\(L=' + L + '\\) blocks of dimension \\(d=' + tx(d) + '\\). Estimate its number of parameters, in billions, not counting the embeddings, then the memory needed, in gigabytes, to store them on 16 bits.'),
      champs: [num(N, 'N\\ (\\text{billions})', Math.max(0.05, 0.01 * N)), num(2 * N, '\\text{memory (GB)}', Math.max(0.1, 0.02 * N))],
      corrige: '\\[N\\approx 12\\,L\\,d^2=12\\times ' + L + '\\times ' + tx(d) + '^2\\approx ' + tx(N, 2) + '\\times 10^9\\]' +
        p('Each block has about \\(4d^2\\) attention parameters and \\(8d^2\\) feed-forward network parameters. On 16 bits, that is 2 bytes per parameter, about ' + tx(2 * N, 1) + ' GB.')
    };
  } };

  /* ---------------- Économétrie, chapitre 6 : endogénéité et inférence asymptotique ---------------- */
  /* entiers à cinq chiffres ou plus : séparateur de milliers (espace fine en français, virgule en anglais ; \, en formule) */
  function mil(v, m) {
    var t = String(Math.round(v));
    if (t.replace('-', '').length < 5) return t;
    return t.replace(/\B(?=(\d{3})+(?!\d))/g, m ? '\\,' : (document.documentElement.lang === 'en' ? ',' : '\u202f'));
  }

  T['erreur-mesure'] = { titre: 'Attenuation bias due to measurement error', gen: function (R) {
    var b = R.pick([0.5, 0.8, 1.2, 1.5, 2, 2.5]), vx = R.pick([1, 2, 4, 5, 9]), ve = R.pick([0.25, 0.5, 1, 2, 3]);
    var lam = vx / (vx + ve), pl = b * lam;
    return {
      enonce: p('In the model \\(Y_i=a+bX_i^*+u_i\\), with \\(b=' + tx(b) + '\\), the variable \\(X_i^*\\) is observed with an error: one observes \\(X_i=X_i^*+e_i\\), where \\(e_i\\) is independent of \\(X_i^*\\) and of \\(u_i\\). We have \\(\\text{\\textbf{Var}}(X_i^*)=' + tx(vx) + '\\) and \\(\\text{\\textbf{Var}}(e_i)=' + tx(ve) + '\\). Compute the attenuation factor and the probability limit of the least squares estimator of the regression of \\(Y\\) on \\(X\\).'),
      champs: [num(lam, '\\lambda', 0.005), num(pl, '\\text{plim}\\,\\widehat{b}', 0.01)],
      corrige: '\\[\\lambda=\\frac{\\text{\\textbf{Var}}(X^*)}{\\text{\\textbf{Var}}(X^*)+\\text{\\textbf{Var}}(e)}=\\frac{' + tx(vx) + '}{' + tx(vx) + '+' + tx(ve) + '}\\approx ' + tx(lam, 3) + '\\qquad\\text{plim}\\,\\widehat{b}=\\lambda b\\approx ' + tx(pl, 3) + '\\]' +
        p('The measurement error makes the regressor endogenous, since \\(X_i\\) is correlated with the disturbance \\(u_i-be_i\\) of the model written in terms of \\(X_i\\). The estimator is biased towards zero, even with a very large sample.')
    };
  } };

  T['biais-omission'] = { titre: 'Omitted variable bias', gen: function (R) {
    var b1 = R.pick([0.5, 1, 1.5, 2]), b2 = R.pick([-2, -1, -0.5, 0.5, 1, 2, 3]), v1 = R.pick([1, 2, 4]), c12 = R.pick([-1, -0.5, 0.5, 1, 1.5]);
    var pl = b1 + b2 * c12 / v1;
    return {
      enonce: p('The true model is \\(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\\), with \\(b_1=' + tx(b1) + '\\) and \\(b_2=' + tx(b2) + '\\), and the disturbances are exogenous. Yet \\(Y\\) is regressed on \\(X_1\\) alone. Given that \\(\\text{\\textbf{Var}}(X_1)=' + tx(v1) + '\\) and \\(\\text{\\textbf{Cov}}(X_1,X_2)=' + tx(c12) + '\\), compute the probability limit of the estimator of \\(b_1\\).'),
      champs: [num(pl, '\\text{plim}\\,\\widehat{b}_1', 0.01)],
      corrige: '\\[\\text{plim}\\,\\widehat{b}_1=b_1+b_2\\,\\frac{\\text{\\textbf{Cov}}(X_1,X_2)}{\\text{\\textbf{Var}}(X_1)}=' + tx(b1) + (b2 < 0 ? '' : '+') + tx(b2) + '\\times\\frac{' + tx(c12) + '}{' + tx(v1) + '}=' + tx(pl, 3) + '\\]' +
        p('The omitted variable moves into the disturbance, which becomes correlated with \\(X_1\\): the bias has the sign of the product of \\(b_2\\) and of the covariance between the two regressors, here ' + (b2 * c12 > 0 ? 'positive' : 'negative') + '.')
    };
  } };

  T['estimateur-vi'] = { titre: 'Instrumental variables estimator', gen: function (R) {
    var czx = R.pick([0.4, 0.5, 0.8, 1, 1.2, 1.5]), b = R.pick([0.5, 0.8, 1, 1.5, 2]), czy = S.round(b * czx, 3), vx = R.pick([2, 2.5, 3, 4]), cxy = S.round(b * vx + R.pick([0.5, 0.8, 1, 1.5]), 3);
    var biv = czy / czx, bmco = cxy / vx;
    return {
      enonce: p('On a sample, the following empirical covariances are obtained: \\(\\widetilde{\\textbf{Cov}}(\\textbf{Z},\\textbf{Y})=' + tx(czy) + '\\), \\(\\widetilde{\\textbf{Cov}}(\\textbf{Z},\\textbf{X})=' + tx(czx) + '\\), \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=' + tx(cxy) + '\\), and the variance \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=' + tx(vx) + '\\). Compute the least squares estimator and the instrumental variables estimator of the slope, with the instrument \\(Z\\).'),
      champs: [num(bmco, '\\widehat{b}_{\\text{OLS}}', 0.01), num(biv, '\\widehat{b}_{\\text{IV}}', 0.01)],
      corrige: '\\[\\widehat{b}_{\\text{OLS}}=\\frac{' + tx(cxy) + '}{' + tx(vx) + '}\\approx ' + tx(bmco, 3) + '\\qquad\\widehat{b}_{\\text{IV}}=\\frac{\\widetilde{\\textbf{Cov}}(\\textbf{Z},\\textbf{Y})}{\\widetilde{\\textbf{Cov}}(\\textbf{Z},\\textbf{X})}=\\frac{' + tx(czy) + '}{' + tx(czx) + '}\\approx ' + tx(biv, 3) + '\\]' +
        p('The gap between the two estimators suggests that \\(X\\) is endogenous: the least squares estimator is then biased, whereas the instrumental variables estimator remains consistent if the instrument is exogenous and correlated with \\(X\\).')
    };
  } };

  T['premier-etage'] = { titre: 'First stage of two-stage least squares', gen: function (R) {
    var pi = R.pick([0.2, 0.3, 0.4, 0.5, 0.6, 0.8]), se = R.pick([0.05, 0.08, 0.1, 0.12, 0.15, 0.2]), b = R.pick([0.5, 1, 1.5, 2]), g = S.round(b * pi, 3);
    var t = pi / se, F0 = t * t, b2 = g / pi, faible = F0 < 10 ? 0 : 1;
    return {
      enonce: p('With a single instrument \\(Z\\) and a single endogenous regressor \\(X\\), the regression of \\(X\\) on \\(Z\\) (first stage) gives a coefficient \\(\\widehat{\\pi}=' + tx(pi) + '\\), with standard error \\(' + tx(se) + '\\), and the regression of \\(Y\\) on \\(Z\\) (reduced form) a coefficient \\(\\widehat{\\gamma}=' + tx(g) + '\\). Compute the first-stage Fisher statistic and the two-stage least squares estimator, and state whether the instrument is weak.'),
      champs: [num(F0, 'F', Math.max(0.05, F0 * 0.01)), num(b2, '\\widehat{b}_{\\text{2SLS}}', 0.01), choix(faible, 'Instrument', ['weak (F < 10)', 'not weak (F ≥ 10)'])],
      corrige: '\\[F=\\left(\\frac{' + tx(pi) + '}{' + tx(se) + '}\\right)^2\\approx ' + tx(F0, 2) + '\\qquad\\widehat{b}_{\\text{2SLS}}=\\frac{\\widehat{\\gamma}}{\\widehat{\\pi}}=\\frac{' + tx(g) + '}{' + tx(pi) + '}\\approx ' + tx(b2, 3) + '\\]' +
        p('With a single instrument, the first-stage Fisher statistic is the square of the Student statistic of \\(\\widehat{\\pi}\\). ' + (F0 < 10 ? 'It is below the rule of thumb of 10: the instrument is weak, and the two-stage least squares estimator may be biased towards the least squares estimator, with unreliable inference.' : 'It exceeds the rule of thumb of 10: the instrument is not weak.') + ' The two-stage least squares estimator is here the ratio of the reduced form to the first stage.')
    };
  } };

  T['mv-bernoulli'] = { titre: 'Maximum likelihood and likelihood ratio test', gen: function (R) {
    var n = R.pick([50, 80, 100, 120, 200]), k = R.int(Math.round(0.2 * n), Math.round(0.7 * n)), p0 = R.pick([0.3, 0.4, 0.5]);
    var ph = k / n, se = Math.sqrt(ph * (1 - ph) / n);
    var l1 = k * Math.log(ph) + (n - k) * Math.log(1 - ph), l0 = k * Math.log(p0) + (n - k) * Math.log(1 - p0), LR = 2 * (l1 - l0), rej = LR > 3.841 ? 0 : 1;
    return {
      enonce: p('On \\(n=' + n + '\\) customers, \\(' + k + '\\) responded favourably to an offer; each answer is modelled by a Bernoulli distribution with parameter \\(p\\). Compute the maximum likelihood estimator of \\(p\\), its estimated standard error, and the likelihood ratio statistic to test \\(H_0\\colon p=' + tx(p0) + '\\) at the 5% level.'),
      champs: [num(ph, '\\widehat{p}', 0.002), num(se, '\\text{standard error}', 0.002), num(LR, 'LR', 0.05), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[\\widehat{p}=\\frac{' + k + '}{' + n + '}\\approx ' + tx(ph, 4) + '\\qquad\\sqrt{\\frac{\\widehat{p}(1-\\widehat{p})}{n}}\\approx ' + tx(se, 4) + '\\]' +
        '\\[LR=2\\left[\\ell(\\widehat{p})-\\ell(' + tx(p0) + ')\\right]\\approx 2\\left[(' + tx(l1, 3) + ')-(' + tx(l0, 3) + ')\\right]\\approx ' + tx(LR, 3) + '\\]' +
        p('Under \\(H_0\\), the statistic asymptotically follows a \\(\\chi^2\\) distribution with one degree of freedom, whose 95% quantile is 3.841: ' + (rej === 0 ? '\\(H_0\\) is rejected.' : '\\(H_0\\) is not rejected.'))
    };
  } };

  T['wald-egalite'] = { titre: 'Wald test of equality of two coefficients', gen: function (R) {
    var b1 = R.int(40, 160) / 100, b2 = R.int(20, 140) / 100, v1 = R.pick([0.01, 0.0144, 0.0225, 0.04]), v2 = R.pick([0.01, 0.0144, 0.0225, 0.04]), c = R.pick([-0.005, 0, 0.002, 0.005]);
    var vd = v1 + v2 - 2 * c, W = Math.pow(b1 - b2, 2) / vd, rej = W > 3.841 ? 0 : 1;
    return {
      enonce: p('A regression estimated on a large sample gives \\(\\widehat{b}_1=' + tx(b1) + '\\) and \\(\\widehat{b}_2=' + tx(b2) + '\\), with estimated variances \\(' + tx(v1, 4) + '\\) and \\(' + tx(v2, 4) + '\\) and an estimated covariance \\(' + tx(c, 3) + '\\). Compute the Wald statistic of the test of \\(H_0\\colon b_1=b_2\\) and conclude at the 5% level.'),
      champs: [num(W, 'W', Math.max(0.02, W * 0.01)), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[W=\\frac{(\\widehat{b}_1-\\widehat{b}_2)^2}{\\widehat{\\text{\\textbf{Var}}}(\\widehat{b}_1)+\\widehat{\\text{\\textbf{Var}}}(\\widehat{b}_2)-2\\,\\widehat{\\text{\\textbf{Cov}}}(\\widehat{b}_1,\\widehat{b}_2)}=\\frac{' + tx(Math.pow(b1 - b2, 2), 4) + '}{' + tx(vd, 4) + '}\\approx ' + tx(W, 3) + '\\]' +
        p('Under \\(H_0\\), \\(W\\) asymptotically follows a \\(\\chi^2\\) distribution with one degree of freedom (a single constraint): ' + (rej === 0 ? 'with \\(W>3.841\\), the equality of the two coefficients is rejected.' : 'with \\(W\\leq 3.841\\), the equality of the two coefficients is not rejected.'))
    };
  } };

  /* ---------------- Économétrie appliquée, chapitre 1 : programmation pour l'économétrie ---------------- */
  T['stats-descriptives'] = { titre: 'Mean, median and standard deviation of a series', gen: function (R) {
    var x = [], i;
    for (i = 0; i < 7; i++) x.push(R.int(-15, 25) / 10);
    var m = x.reduce(function (a, b) { return a + b; }, 0) / 7, tri = x.slice().sort(function (a, b) { return a - b; }), med = tri[3];
    var v = x.reduce(function (a, b) { return a + (b - m) * (b - m); }, 0) / 6, sd = Math.sqrt(v);
    return {
      enonce: p('Seven hourly returns are, in percent, \\(' + x.map(function (v2) { return tx(v2, 1); }).join(',\\ ') + '\\). Compute their mean, their median and their standard deviation, as computed by the functions \\(\\texttt{sd}\\) in R and \\(\\texttt{std}\\) in pandas (with divisor \\(n-1\\)).'),
      champs: [num(m, '\\overline{\\textbf{X}}', 0.005), num(med, '\\text{median}', 0.001), num(sd, '\\text{standard deviation}', 0.005)],
      corrige: p('In increasing order, the values are \\(' + tri.map(function (v2) { return tx(v2, 1); }).join(',\\ ') + '\\): the median is the fourth, ' + tx(med, 1) + '.') +
        '\\[\\overline{\\textbf{X}}=\\frac{' + tx(m * 7, 1) + '}{7}\\approx ' + tx(m, 3) + '\\qquad s=\\sqrt{\\frac{1}{6}\\dsum{i=1}{7}\\left(X_i-\\overline{\\textbf{X}}\\right)^2}\\approx\\sqrt{' + tx(v, 3) + '}\\approx ' + tx(sd, 3) + '\\]' +
        p((Math.abs(m - med) > 0.3 ? 'The mean and the median differ markedly: an extreme value pulls the mean, which is why both should always be examined.' : 'The mean and the median are close: the series has no marked extreme value.'))
    };
  } };

  T['lecture-sortie'] = { titre: 'Reading one line of a regression output', gen: function (R) {
    var b = R.int(-250, 250) / 100, se = R.int(20, 120) / 100, n = R.pick([60, 100, 150, 250]), k = R.pick([2, 3, 4]);
    if (Math.abs(b) < 0.05) b = 0.4;
    var t = b / se, q = S.studentQ(0.975, n - k - 1), rej = Math.abs(t) > q ? 0 : 1;
    return {
      enonce: p('The output of the \\(\\texttt{lm}\\) function for a regression with \\(k=' + k + '\\) explanatory variables estimated on \\(n=' + n + '\\) observations shows, for the coefficient of one variable, the estimate ' + tx(b, 2) + ' and the standard error ' + tx(se, 2) + '. Compute the Student statistic and the lower bound of the 95% confidence interval, then conclude on significance at the 5% level.'),
      champs: [num(t, 't', 0.01), num(b - q * se, '\\text{lower bound}', 0.01), choix(rej, 'Decision', DEC_REJ)],
      corrige: '\\[t=\\frac{' + tx(b, 2) + '}{' + tx(se, 2) + '}\\approx ' + tx(t, 3) + '\\qquad t_{0.025}(' + (n - k - 1) + ')\\approx ' + tx(q, 3) + '\\]' +
        '\\[' + tx(b, 2) + '\\pm ' + tx(q, 3) + '\\times ' + tx(se, 2) + '=[' + tx(b - q * se, 3) + ',\\ ' + tx(b + q * se, 3) + ']\\]' +
        p((rej === 0 ? 'We have \\(|t|>t_{0.025}\\): the coefficient is significantly different from zero, and the confidence interval does not contain 0.' : 'We have \\(|t|\\leq t_{0.025}\\): the coefficient is not significantly different from zero, and the confidence interval contains 0.') + ' The \\(\\texttt{Pr(>|t|)}\\) column of the output gives the corresponding p-value directly.')
    };
  } };

  T['rendements-log'] = { titre: 'Log returns of a price series', gen: function (R) {
    var P = [R.int(250, 450) * 100], i;
    for (i = 0; i < 3; i++) P.push(Math.round(P[i] * (1 + R.int(-60, 60) / 1000)));
    var r = [1, 2, 3].map(function (t) { return 100 * Math.log(P[t] / P[t - 1]); }), tot = 100 * Math.log(P[3] / P[0]);
    return {
      enonce: p('The closing price of a cryptocurrency is successively ' + P.map(function (v) { return mil(v); }).join(', ') + ' dollars. Compute, in percent, the three log returns \\(r_t=100\\ln(P_t/P_{t-1})\\), then the log return over the whole period.'),
      champs: [num(r[0], 'r_1', 0.005), num(r[1], 'r_2', 0.005), num(r[2], 'r_3', 0.005), num(tot, '\\text{total}', 0.005)],
      corrige: '\\[r_1=100\\ln\\frac{' + mil(P[1], 1) + '}{' + mil(P[0], 1) + '}\\approx ' + tx(r[0], 3) + '\\qquad r_2\\approx ' + tx(r[1], 3) + '\\qquad r_3\\approx ' + tx(r[2], 3) + '\\]' +
        p('Log returns add up: \\(' + tx(r[0], 3) + (r[1] < 0 ? '' : '+') + tx(r[1], 3) + (r[2] < 0 ? '' : '+') + tx(r[2], 3) + '\\approx ' + tx(tot, 3) + '\\), which is indeed \\(100\\ln(' + mil(P[3], 1) + '/' + mil(P[0], 1) + ')\\). This is one of the reasons why returns rather than prices, which are generally not stationary, are studied.')
    };
  } };

  /* ---------------- Économétrie appliquée, chapitre 2 : trading algorithmique ---------------- */
  T['bandes-bollinger'] = { titre: 'Bollinger bands', gen: function (R) {
    var c = [], i, base = R.int(200, 400) * 10;
    for (i = 0; i < 5; i++) c.push(base + R.int(-40, 40) * 5);
    var m = c.reduce(function (a, b) { return a + b; }, 0) / 5, v = c.reduce(function (a, b) { return a + (b - m) * (b - m); }, 0) / 5, s = Math.sqrt(v);
    return {
      enonce: p('The last five closing prices are ' + c.map(function (v2) { return tx(v2); }).join(', ') + ' dollars. Compute the moving average over these five periods, then the upper and lower Bollinger bands, at two standard deviations, the standard deviation being computed with divisor 5.'),
      champs: [num(m, '\\text{mean}', 0.01), num(m + 2 * s, '\\text{upper band}', 0.05), num(m - 2 * s, '\\text{lower band}', 0.05)],
      corrige: '\\[\\overline{c}=' + tx(m, 2) + '\\qquad \\sigma=\\sqrt{\\frac{1}{5}\\dsum{t=1}{5}(c_t-\\overline{c})^2}\\approx ' + tx(s, 3) + '\\qquad \\overline{c}\\pm 2\\sigma=[' + tx(m - 2 * s, 2) + ',\\ ' + tx(m + 2 * s, 2) + ']\\]' +
        p('The last price, ' + tx(c[4]) + ', ' + (c[4] > m + 2 * s ? 'exceeds the upper band' : c[4] < m - 2 * s ? 'falls below the lower band' : 'stays between the two bands') + '. The bands widen when volatility increases and narrow when it decreases.')
    };
  } };

  T['rsi'] = { titre: 'Relative strength index (RSI)', gen: function (R) {
    var T0 = R.pick([5, 7, 10, 13, 14, 21]), H = R.int(15, 120) / 10, B = R.int(15, 120) / 10;
    var rsi = 100 - 100 / (1 + H / B);
    var hi = T0 < 7 ? 80 : T0 === 7 ? 70 : T0 <= 13 ? 75 : T0 === 14 ? 72 : 70, lo = 100 - hi;
    var zone = rsi > hi ? 0 : rsi < lo ? 2 : 1;
    return {
      enonce: p('Over the last ' + T0 + ' periods, the exponential moving average of price rises is ' + tx(H, 1) + ' dollars, and that of price falls ' + tx(B, 1) + ' dollars. Compute the RSI of order ' + T0 + ' and say which zone the market is in, using the bounds of the course.'),
      champs: [num(rsi, '\\text{RSI}', 0.05), choix(zone, 'Zone', ['overbought', 'neutral', 'oversold'])],
      corrige: '\\[\\text{RSI}=100-\\frac{100}{1+' + tx(H, 1) + '/' + tx(B, 1) + '}\\approx ' + tx(rsi, 2) + '\\]' +
        p('For \\(T=' + T0 + '\\), the overbought and oversold bounds are ' + hi + '% and ' + lo + '%: ' + (zone === 0 ? 'the market is in the overbought zone.' : zone === 2 ? 'the market is in the oversold zone.' : 'the market is in the neutral zone.'))
    };
  } };

  T['break-even-frais'] = { titre: 'Break-even of a position, fees included', gen: function (R) {
    var F0 = R.pick([0.1, 0.15, 0.2, 0.26, 0.4, 0.5, 0.75, 1]) / 100, r = F0 * (2 - F0) / Math.pow(1 - F0, 2);
    return {
      enonce: p('A platform charges a fee of ' + tx(100 * F0, 2) + '% on each order, both when buying and when selling. Compute, in percent, the price rise needed for a round trip not to lose money.'),
      champs: [num(100 * r, 'r\\ (\\%)', 0.002)],
      corrige: '\\[r=\\frac{F(2-F)}{(1-F)^2}=\\frac{' + tx(F0, 4) + '\\times(2-' + tx(F0, 4) + ')}{(1-' + tx(F0, 4) + ')^2}\\approx ' + tx(r, 5) + '\\]' +
        p('A rise of about ' + tx(100 * r, 3) + '% in the price is needed, slightly more than twice the fee: a strategy that aims for gains of this order on each trade does not even cover its fees.')
    };
  } };

  T['var-gaussienne'] = { titre: 'VaR and expected shortfall under a Gaussian assumption', gen: function (R) {
    var mu = R.int(-5, 15) / 100, sg = R.int(80, 400) / 100, V = R.pick([10000, 20000, 50000, 100000]);
    var q = mu - 1.645 * sg, es = mu - 2.063 * sg;
    return {
      enonce: p('The daily performance of a strategy approximately follows a normal distribution with mean ' + tx(mu, 2) + '% and standard deviation ' + tx(sg, 2) + '%. Compute, in percent, the 95% VaR, that is the 5% quantile of the performance, and the associated expected shortfall, given that \\(z_{0.05}=1.645\\) and that the mean of a standard normal distribution beyond this quantile is 2.063 in absolute value. Express the VaR in euros for a capital of ' + mil(V) + ' euros.'),
      champs: [num(q, '\\text{VaR}\\ (\\%)', 0.005), num(es, '\\text{ES}\\ (\\%)', 0.005), num(q / 100 * V, '\\text{VaR (euros)}', Math.max(1, V * 0.0002))],
      corrige: '\\[\\text{VaR}_{95\\,\\%}=\\mu-1.645\\,\\sigma=' + tx(mu, 2) + '-1.645\\times ' + tx(sg, 2) + '\\approx ' + tx(q, 3) + '\\,\\%\\qquad\\text{ES}=\\mu-2.063\\,\\sigma\\approx ' + tx(es, 3) + '\\,\\%\\]' +
        p('On a capital of ' + mil(V) + ' euros, the strategy should not lose more than ' + mil(-q / 100 * V) + ' euros in one day in 95% of cases; on the days when this threshold is crossed, the average loss reaches ' + mil(-es / 100 * V) + ' euros. Since actual performances often have fatter tails than the normal distribution, the historical VaR of the course is generally more prudent.')
    };
  } };

  /* ---------------- Économétrie appliquée, chapitre 5 : les données publiques ---------------- */
  // nombre écrit avec d décimales exactement (deux par défaut : le zéro final d'un prix ou d'un indice se garde)
  function prix(v, m, d) {
    var s = v.toFixed(d === undefined ? 2 : d);
    return document.documentElement.lang === 'en' ? s : s.replace('.', m ? '{,}' : ',');
  }
  T['spread-carnet'] = { titre: 'Spread and cost of an order in an order book', gen: function (R) {
    var B = R.int(150000, 400000) / 100, A1 = Math.round((B + R.pick([1, 2, 5, 10, 20, 50]) / 100) * 100) / 100;
    var A2 = Math.round((A1 + R.pick([10, 20, 30, 50, 80]) / 100) * 100) / 100;
    var q1 = R.pick([0.5, 1, 1.5, 2]), q2 = R.pick([3, 4, 5]), x = R.pick([0.5, 1, 1.5, 2]), Q = q1 + x;
    var mid = (B + A1) / 2, sbp = 1e4 * (A1 - B) / mid, pm = (q1 * A1 + x * A2) / Q, ebp = 1e4 * (pm - mid) / mid;
    return {
      enonce: p('In the order book of a crypto-asset quoted in euros, the best bid is ' + prix(B) + ' euros. The two best sell orders offer ' + tx(q1, 1) + ' and ' + q2 + ' units, at prices of ' + prix(A1) + ' and ' + prix(A2) + ' euros respectively. Compute the spread in basis points of the mid price, then the average price paid to buy ' + tx(Q, 1) + ' units immediately and the gap between this price and the mid price, in basis points.'),
      champs: [num(sbp, '\\text{spread (bp)}', Math.max(0.005, sbp * 0.01)), num(pm, '\\text{average price}', 0.01), num(ebp, '\\text{gap (bp)}', Math.max(0.01, ebp * 0.01))],
      corrige: '\\[\\text{mid}=\\frac{' + prix(B, 1) + '+' + prix(A1, 1) + '}{2}=' + tx(mid, 3) + '\\qquad s=10\\,000\\times\\frac{' + prix(A1, 1) + '-' + prix(B, 1) + '}{' + tx(mid, 3) + '}\\approx ' + tx(sbp, 3) + '\\]' +
        p('The purchase first exhausts the first sell level, then is completed at the second level with a quantity of ' + tx(x, 1) + ', smaller than the quantity offered there:') +
        '\\[\\overline{p}=\\frac{' + tx(q1, 1) + '\\times ' + prix(A1, 1) + '+' + tx(x, 1) + '\\times ' + prix(A2, 1) + '}{' + tx(Q, 1) + '}\\approx ' + tx(pm, 3) + '\\qquad 10\\,000\\times\\frac{\\overline{p}-\\text{mid}}{\\text{mid}}\\approx ' + tx(ebp, 3) + '\\]' +
        p('The gap to the mid price exceeds the half-spread, which is ' + tx(sbp / 2, 3) + ' in basis points: the cost of an order depends on its size and on the depth of the book, not only on the spread.')
    };
  } };

  T['glissement-annuel'] = { titre: 'Year-on-year change of a quarterly index', gen: function (R) {
    var I = [R.int(1150, 1350) / 10], i;
    for (i = 0; i < 4; i++) I.push(Math.round((I[i] + R.int(-15, 15) / 10) * 10) / 10);
    var rev = R.pick([-6, -4, -3, 3, 4, 6]) / 10, I4r = Math.round((I[4] + rev) * 10) / 10;
    var g = 100 * (I[4] / I[0] - 1), v = 100 * (I[4] / I[3] - 1), gr = 100 * (I4r / I[0] - 1);
    return {
      enonce: p('A seasonally adjusted quarterly house price index is successively ' + I.slice(0, 4).map(function (y) { return prix(y, 0, 1); }).join('; ') + ' and ' + prix(I[4], 0, 1) + ' over five consecutive quarters, the last value being provisional. Compute, in percent, the year-on-year change of the last quarter and its change from the previous quarter. The provisional value is then revised to ' + prix(I4r, 0, 1) + ': compute the new year-on-year change.'),
      champs: [num(g, '\\text{year on year (\\%)}', 0.006), num(v, '\\text{quarter on quarter (\\%)}', 0.006), num(gr, '\\text{after revision (\\%)}', 0.006)],
      corrige: '\\[\\frac{I_t}{I_{t-4}}-1=\\frac{' + prix(I[4], 1, 1) + '}{' + prix(I[0], 1, 1) + '}-1\\approx ' + tx(g, 3) + '\\,\\%\\qquad\\frac{I_t}{I_{t-1}}-1=\\frac{' + prix(I[4], 1, 1) + '}{' + prix(I[3], 1, 1) + '}-1\\approx ' + tx(v, 3) + '\\,\\%\\]' +
        p('After the revision, the year-on-year change becomes:') +
        '\\[\\frac{' + prix(I4r, 1, 1) + '}{' + prix(I[0], 1, 1) + '}-1\\approx ' + tx(gr, 3) + '\\,\\%\\]' +
        p('A revision of ' + tx(Math.abs(rev), 1) + ' index point moves the year-on-year change by ' + tx(Math.abs(gr - g), 3) + ' percentage point: a provisional value is quoted with its extraction date. The year-on-year change compares two quarters of the same rank, which neutralises any residual seasonality; the quarterly change reacts faster, but it is noisier.')
    };
  } };

  /* ---------------- Intelligence artificielle, chapitre 5 : l'IA responsable ---------------- */
  T['amende-ai-act'] = { titre: 'Fine caps under the AI regulation', gen: function (R) {
    var pme = R.pick([false, false, true]);
    var ca = pme ? R.pick([8, 12, 20, 30, 40, 45]) : R.pick([150, 300, 800, 1200, 2500, 6000]);
    var f1 = pme ? Math.min(35, 0.07 * ca) : Math.max(35, 0.07 * ca);
    var f2 = pme ? Math.min(15, 0.03 * ca) : Math.max(15, 0.03 * ca);
    var regle = pme ? 'the lower' : 'the higher';
    var op = pme ? '\\min' : '\\max';
    return {
      enonce: p((pme ? 'An SME' : 'A company') + ' has a worldwide annual turnover of \\(' + tx(ca) + '\\) million euros. Compute, in million euros, the cap on the fine it faces for a prohibited practice, then for a breach of the obligations of a provider of a high-risk system.'),
      champs: [num(f1, '\\text{prohibited practice}', 0.01), num(f2, '\\text{other infringement}', 0.01)],
      corrige: '\\[' + op + '(35,\\ 0.07\\times ' + tx(ca) + ')=' + tx(f1, 2) + '\\qquad ' + op + '(15,\\ 0.03\\times ' + tx(ca) + ')=' + tx(f2, 2) + '\\]' +
        p('We use ' + regle + ' of the two amounts' + (pme ? ', as for any SME or start-up.' : '.') + ' These are caps: the authority sets the amount according to gravity, duration, intent and cooperation.')
    };
  } };

  T['equite-metriques'] = { titre: 'Measuring the fairness of a classifier', gen: function (R) {
    var g = [], i;
    for (i = 0; i < 2; i++) {
      var n = R.pick([200, 400, 600]), pb = R.pick([0.4, 0.5, 0.6]), t = R.pick([0.5, 0.6, 0.7, 0.8, 0.9]), f = R.pick([0.05, 0.1, 0.15, 0.2]);
      var P = Math.round(n * pb), TP = Math.round(P * t), FP = Math.round((n - P) * f);
      g.push({ n: n, P: P, TP: TP, S: TP + FP, s: (TP + FP) / n, tpr: TP / P, vpp: TP / (TP + FP) });
    }
    var ratio = Math.min(g[0].s, g[1].s) / Math.max(g[0].s, g[1].s);
    return {
      enonce: p('Group A: ' + g[0].n + ' candidates, of whom ' + g[0].P + ' are qualified; the tool retains ' + g[0].S + ', of whom ' + g[0].TP + ' are qualified. Group B: ' + g[1].n + ' candidates, of whom ' + g[1].P + ' are qualified; the tool retains ' + g[1].S + ', of whom ' + g[1].TP + ' are qualified. Compute the disparate impact ratio and the true positive rate of each group.'),
      champs: [num(ratio, '\\text{ratio}', 0.005), num(g[0].tpr, '\\text{TPR}_A', 0.005), num(g[1].tpr, '\\text{TPR}_B', 0.005)],
      corrige: '\\[\\frac{' + g[0].S + '}{' + g[0].n + '}=' + tx(g[0].s, 3) + '\\qquad\\frac{' + g[1].S + '}{' + g[1].n + '}=' + tx(g[1].s, 3) + '\\qquad\\text{ratio}=\\frac{' + tx(Math.min(g[0].s, g[1].s), 3) + '}{' + tx(Math.max(g[0].s, g[1].s), 3) + '}\\approx ' + tx(ratio, 3) + '\\]' +
        '\\[\\text{TPR}_A=\\frac{' + g[0].TP + '}{' + g[0].P + '}=' + tx(g[0].tpr, 3) + '\\qquad\\text{TPR}_B=\\frac{' + g[1].TP + '}{' + g[1].P + '}=' + tx(g[1].tpr, 3) + '\\]' +
        p((ratio < 0.8 ? 'The ratio is below 0.8: according to the four-fifths rule, the selection gap calls for examination.' : 'The ratio is at least 0.8: the four-fifths rule does not flag a selection gap.') +
          ' The positive predictive values are \\(' + tx(g[0].vpp, 3) + '\\) and \\(' + tx(g[1].vpp, 3) + '\\)' + (Math.abs(g[0].tpr - g[1].tpr) < 1e-9 ? '; the true positive rates are equal, equal opportunity is met.' : '; the true positive rates differ, equal opportunity is not met.'))
    };
  } };

  /* ---------------- Rendu d'un exercice ---------------- */
  var params = new URLSearchParams(location.search);
  function okValue(f, raw) {
    if (f.type === 'choix') return Number(raw) === f.v;
    var x = S.parseNum(raw);
    if (isNaN(x)) return false;
    var tol = f.tol !== undefined ? f.tol : Math.max(0.01, Math.abs(f.v) * 0.005);
    return Math.abs(x - f.v) <= tol + 1e-9;
  }
  function render(box, seed) {
    var id = box.getAttribute('data-flash'), def = T[id];
    if (!def) { box.innerHTML = '<p class="ftitre">Exercise unavailable: ' + ECO.esc(id) + '</p>'; return; }
    var ex = def.gen(S.rng(seed));
    var champs = ex.champs.map(function (f, i) {
      var lab = window.katex ? katex.renderToString(f.label, { throwOnError: false }) : f.label;
      if (f.type === 'choix') {
        return '<label>' + (/\\/.test(f.label) && window.katex ? katex.renderToString(f.label, { throwOnError: false }) : ECO.esc(f.label)) + ' <select data-i="' + i + '"><option value="">—</option>' + f.options.map(function (o, k) { return '<option value="' + k + '">' + ECO.esc(o) + '</option>'; }).join('') + '</select></label>';
      }
      return '<label>' + lab + ' =<input type="text" inputmode="decimal" autocomplete="off" data-i="' + i + '"></label>';
    }).join('');
    box.innerHTML =
      '<p class="ftitre">' + ECO.esc(def.titre) + '</p>' +
      '<div class="prose">' + ECO.tex(ex.enonce) + '</div>' +
      '<form class="reponses" novalidate>' + champs +
      '<button type="submit" class="bouton">Check</button>' +
      '<button type="button" class="lien-bouton" data-a="corrige">Show the solution</button>' +
      '<button type="button" class="lien-bouton" data-a="autre">Another variant</button></form>' +
      '<div class="verdict" aria-live="polite"></div>' +
      '<div class="solution prose" hidden>' + ECO.tex(ex.corrige) + '</div>' +
      '<div class="graine">Seed ' + seed + ' · <button type="button" class="lien-bouton" style="min-height:0;font-size:12.5px" data-a="lien">Copy the link to this variant</button></div>';
    var form = box.querySelector('form'), verdict = box.querySelector('.verdict'), sol = box.querySelector('.solution');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var n = 0;
      ex.champs.forEach(function (f, i) {
        var el = form.querySelector('[data-i="' + i + '"]');
        var ok = okValue(f, el.value);
        el.classList.toggle('juste', ok); el.classList.toggle('faux', !ok);
        if (ok) n++;
      });
      var all = n === ex.champs.length;
      verdict.className = 'verdict ' + (all ? 'ok' : 'ko');
      verdict.textContent = all ? 'All correct.' : (n === 0 ? 'No correct answer' : n + ' correct answer' + (n > 1 ? 's' : '')) + ' out of ' + ex.champs.length + '. The fields in red need another look.';
      if (all) sol.hidden = false;
    });
    box.querySelector('[data-a="corrige"]').addEventListener('click', function () { sol.hidden = !sol.hidden; });
    box.querySelector('[data-a="autre"]').addEventListener('click', function () { render(box, ECO.randomSeed()); });
    box.querySelector('[data-a="lien"]').addEventListener('click', function (ev) {
      var u = new URL(location.href);
      u.search = '?flash=' + id + '&seed=' + seed; u.hash = 'flash-' + id;
      var b = ev.target;
      (navigator.clipboard ? navigator.clipboard.writeText(u.toString()) : Promise.reject()).then(function () { b.textContent = 'Link copied'; }, function () { prompt('Link to this variant:', u.toString()); });
    });
  }
  ECO.renderFlash = render;
  document.querySelectorAll('.flash[data-flash]').forEach(function (box) {
    var id = box.getAttribute('data-flash');
    var s = params.get('flash') === id && /^\d+$/.test(params.get('seed') || '') ? params.get('seed') : ECO.randomSeed();
    render(box, s);
  });
  if (params.get('flash')) {
    var el = document.getElementById('flash-' + params.get('flash'));
    if (el) setTimeout(function () { el.scrollIntoView({ block: 'start' }); }, 50);
  }
})();
