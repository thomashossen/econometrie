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
  var DEC_REJ = ['On rejette (H₀)', 'On ne rejette pas (H₀)'];

  var T = {};

  /* ---------------- Chapitre 1 : calcul matriciel ---------------- */
  T['produit-matrices'] = { titre: 'Produit de deux matrices', gen: function (R) {
    var A = [[R.int(-3, 4), R.int(-3, 4), R.int(-3, 4)], [R.int(-3, 4), R.int(-3, 4), R.int(-3, 4)]];
    var B = [[R.int(-3, 4), R.int(-3, 4)], [R.int(-3, 4), R.int(-3, 4)], [R.int(-3, 4), R.int(-3, 4)]];
    var C = [[0, 0], [0, 0]];
    for (var i = 0; i < 2; i++) for (var j = 0; j < 2; j++) for (var k = 0; k < 3; k++) C[i][j] += A[i][k] * B[k][j];
    var det = function (i, j) { return A[i].map(function (a, k) { return tx(a) + '\\times' + (B[k][j] < 0 ? '(' + tx(B[k][j]) + ')' : tx(B[k][j])); }).join('+'); };
    return {
      enonce: p('On considère les matrices \\(\\textbf{A}=' + mat(A) + '\\) et \\(\\textbf{B}=' + mat(B) + '\\). Calculer les coefficients de \\(\\textbf{C}=\\textbf{AB}\\).'),
      champs: [num(C[0][0], 'c_{1,1}'), num(C[0][1], 'c_{1,2}'), num(C[1][0], 'c_{2,1}'), num(C[1][1], 'c_{2,2}')],
      corrige: p('Le coefficient \\(c_{i,j}\\) est le produit de la ligne \\(i\\) de \\(\\textbf{A}\\) par la colonne \\(j\\) de \\(\\textbf{B}\\). Par exemple, \\(c_{1,1}=' + det(0, 0) + '=' + tx(C[0][0]) + '\\).') +
        p('On obtient :') + '\\[\\textbf{AB}=' + mat(C) + '\\]'
    };
  } };

  T['inverse-2x2'] = { titre: 'Inverse d’une matrice 2 × 2', gen: function (R) {
    var a, b, c, d, D;
    do { a = R.int(-4, 6); b = R.int(-4, 5); c = R.int(-4, 5); d = R.int(-4, 6); D = a * d - b * c; } while ([1, -1, 2, -2, 4, -4, 5, -5].indexOf(D) < 0);
    return {
      enonce: p('Soit \\(\\textbf{A}=' + mat([[a, b], [c, d]]) + '\\). Calculer son déterminant, puis les coefficients de \\(\\textbf{A}^{-1}\\) (fractions acceptées, par exemple 3/4).'),
      champs: [num(D, '\\det(\\textbf{A})'), num(d / D, '(\\textbf{A}^{-1})_{1,1}'), num(-b / D, '(\\textbf{A}^{-1})_{1,2}'), num(-c / D, '(\\textbf{A}^{-1})_{2,1}'), num(a / D, '(\\textbf{A}^{-1})_{2,2}')],
      corrige: p('On a \\(\\det(\\textbf{A})=ad-bc=' + tx(a) + '\\times' + (d < 0 ? '(' + tx(d) + ')' : tx(d)) + '-' + (b < 0 ? '(' + tx(b) + ')' : tx(b)) + '\\times' + (c < 0 ? '(' + tx(c) + ')' : tx(c)) + '=' + tx(D) + '\\neq 0\\), donc \\(\\textbf{A}\\) est inversible et :') +
        '\\[\\textbf{A}^{-1}=\\frac{1}{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}=\\frac{1}{' + tx(D) + '}' + mat([[d, -b], [-c, a]]) + '=' + mat([[d / D, -b / D], [-c / D, a / D]]) + '\\]'
    };
  } };

  T['determinant-3x3'] = { titre: 'Déterminant d’une matrice 3 × 3', gen: function (R) {
    var A = [0, 1, 2].map(function () { return [R.int(-3, 3), R.int(-3, 3), R.int(-3, 3)]; });
    var a = A;
    var D = a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0]) + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]);
    var m1 = a[1][1] * a[2][2] - a[1][2] * a[2][1], m2 = a[1][0] * a[2][2] - a[1][2] * a[2][0], m3 = a[1][0] * a[2][1] - a[1][1] * a[2][0];
    return {
      enonce: p('Calculer le déterminant de \\(\\textbf{A}=' + mat(A) + '\\).'),
      champs: [num(D, '\\det(\\textbf{A})')],
      corrige: p('En développant selon la première ligne :') +
        '\\[\\det(\\textbf{A})=' + tx(a[0][0]) + '\\times(' + tx(m1) + ')-(' + tx(a[0][1]) + ')\\times(' + tx(m2) + ')+(' + tx(a[0][2]) + ')\\times(' + tx(m3) + ')=' + tx(D) + '\\]' +
        p(D === 0 ? 'Le déterminant est nul : la matrice n’est pas inversible.' : 'Le déterminant est non nul : la matrice est inversible.')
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
  T['valeurs-propres-sym'] = { titre: 'Valeurs propres d’une matrice symétrique', gen: function (R) {
    var M = symMatrix(R), A = M.A, tr = A[0][0] + A[1][1], dt = A[0][0] * A[1][1] - A[0][1] * A[1][0];
    var hi = Math.max(M.l1, M.l2), lo = Math.min(M.l1, M.l2);
    return {
      enonce: p('Soit \\(\\textbf{A}=' + mat(A) + '\\). Déterminer ses deux valeurs propres \\(\\lambda_1>\\lambda_2\\).'),
      champs: [num(hi, '\\lambda_1'), num(lo, '\\lambda_2')],
      corrige: p('Les valeurs propres sont les racines du polynôme caractéristique \\(\\det(\\textbf{A}-\\lambda\\textbf{I})=\\lambda^2-\\operatorname{tr}(\\textbf{A})\\lambda+\\det(\\textbf{A})\\), avec \\(\\operatorname{tr}(\\textbf{A})=' + tx(tr) + '\\) et \\(\\det(\\textbf{A})=' + tx(dt) + '\\) :') +
        '\\[\\lambda^2' + sgn(-tr) + '\\lambda' + sgn(dt) + '=(\\lambda' + sgn(-hi) + ')(\\lambda' + sgn(-lo) + ')\\]' +
        p('Donc \\(\\lambda_1=' + tx(hi) + '\\) et \\(\\lambda_2=' + tx(lo) + '\\). La matrice étant symétrique réelle, elle est diagonalisable dans une base orthonormée.')
    };
  } };

  T['vecteur-propre-sym'] = { titre: 'Vecteur propre d’une matrice symétrique', gen: function (R) {
    var M = symMatrix(R), A = M.A;
    var useFirst = R.u() < 0.5, l = useFirst ? M.l1 : M.l2, v = useFirst ? M.v1 : M.v2;
    if (v[0] === 0) { v = useFirst ? M.v2 : M.v1; l = useFirst ? M.l2 : M.l1; }
    var y = v[1] / v[0];
    return {
      enonce: p('Soit \\(\\textbf{A}=' + mat(A) + '\\), qui admet \\(\\lambda=' + tx(l) + '\\) pour valeur propre. Déterminer le réel \\(y\\) tel que \\(\\textbf{u}=(1,y)^T\\) soit un vecteur propre associé.'),
      champs: [num(y, 'y')],
      corrige: p('On résout \\((\\textbf{A}-\\lambda\\textbf{I})\\textbf{u}=\\textbf{0}\\). La première ligne donne \\((' + tx(A[0][0]) + '-' + (l < 0 ? '(' + tx(l) + ')' : tx(l)) + ')\\times 1+' + (A[0][1] < 0 ? '(' + tx(A[0][1]) + ')' : tx(A[0][1])) + 'y=0\\), soit \\(y=' + tx(y) + '\\).') +
        p('Le vecteur \\((1,' + tx(y) + ')^T\\) engendre le sous-espace propre ; on le normalise si l’on veut une base orthonormée.')
    };
  } };

  /* ---------------- Chapitre 1 : analyse ---------------- */
  function quad(a, b, c, d, e) {
    return 'f(x,y)=' + [lin(a, 'x^2', true), lin(b, 'xy'), lin(c, 'y^2'), lin(d, 'x'), lin(e, 'y')].join('').replace(/^\+/, '');
  }
  T['derivees-partielles'] = { titre: 'Dérivées partielles en un point', gen: function (R) {
    var a = R.nz(-3, 4), b = R.nz(-4, 4), c = R.nz(-3, 4), d = R.int(-6, 6), e = R.int(-6, 6), x0 = R.int(-2, 3), y0 = R.int(-2, 3);
    var fx = 2 * a * x0 + b * y0 + d, fy = b * x0 + 2 * c * y0 + e;
    return {
      enonce: p('Soit \\(' + quad(a, b, c, d, e) + '\\). Calculer \\(\\frac{\\partial f}{\\partial x}(' + x0 + ',' + y0 + ')\\), \\(\\frac{\\partial f}{\\partial y}(' + x0 + ',' + y0 + ')\\) et \\(\\frac{\\partial^2 f}{\\partial x\\,\\partial y}\\).'),
      champs: [num(fx, '\\partial f/\\partial x'), num(fy, '\\partial f/\\partial y'), num(b, '\\partial^2 f/\\partial x\\partial y')],
      corrige: '\\[\\frac{\\partial f}{\\partial x}(x,y)=' + [lin(2 * a, 'x', true), lin(b, 'y'), d ? sgn(d) : ''].join('') + '\\qquad\\frac{\\partial f}{\\partial y}(x,y)=' + [lin(b, 'x', true), lin(2 * c, 'y'), e ? sgn(e) : ''].join('') + '\\]' +
        p('Au point \\((' + x0 + ',' + y0 + ')\\), on trouve \\(' + tx(fx) + '\\) et \\(' + tx(fy) + '\\). La dérivée croisée vaut \\(' + tx(b) + '\\) en tout point.')
    };
  } };

  T['optimum-quadratique'] = { titre: 'Point critique et nature de l’extremum', gen: function (R) {
    var a, b, c, H;
    do { a = R.nz(-4, 4); b = R.int(-4, 4); c = R.nz(-4, 4); H = 4 * a * c - b * b; } while (H === 0);
    var xs = R.int(-3, 3), ys = R.int(-3, 3);
    var d = -(2 * a * xs + b * ys), e = -(b * xs + 2 * c * ys);
    var nat = H < 0 ? 2 : (a > 0 ? 0 : 1);
    var NAT = ['Un minimum', 'Un maximum', 'Un point selle'];
    return {
      enonce: p('Soit \\(' + quad(a, b, c, d, e) + '\\). Déterminer son unique point critique \\((x^*,y^*)\\) et sa nature.'),
      champs: [num(xs, 'x^*'), num(ys, 'y^*'), choix(nat, 'Nature', NAT)],
      corrige: p('Les conditions du premier ordre donnent le système :') +
        '\\[\\begin{cases}' + [lin(2 * a, 'x', true), lin(b, 'y'), d ? sgn(d) : ''].join('') + '=0\\\\' + [lin(b, 'x', true), lin(2 * c, 'y'), e ? sgn(e) : ''].join('') + '=0\\end{cases}\\]' +
        p('dont la solution est \\((' + xs + ',' + ys + ')\\). Le hessien vaut \\(\\det\\begin{pmatrix}' + tx(2 * a) + '&' + tx(b) + '\\\\' + tx(b) + '&' + tx(2 * c) + '\\end{pmatrix}=' + tx(H) + '\\)' +
          (H < 0 ? ' : il est négatif, c’est un point selle.' : ' : il est positif, c’est un extremum, et \\(\\frac{\\partial^2 f}{\\partial x^2}=' + tx(2 * a) + (a > 0 ? '>0\\) : c’est un minimum.' : '<0\\) : c’est un maximum.')))
    };
  } };

  /* ---------------- Chapitre 1 : probabilités ---------------- */
  T['esperance-variance-lineaire'] = { titre: 'Espérance et variance d’une combinaison linéaire', gen: function (R) {
    var m1 = R.int(-3, 6), m2 = R.int(-3, 6), v1 = R.int(1, 9), v2 = R.int(1, 9);
    var cmax = Math.floor(Math.sqrt(v1 * v2)), c = R.int(-cmax, cmax);
    var a = R.nz(-3, 3), b = R.nz(-3, 3), k = R.int(-5, 5);
    var E = a * m1 + b * m2 + k, V = a * a * v1 + b * b * v2 + 2 * a * b * c;
    return {
      enonce: p('On a \\(\\mathbb E[X]=' + tx(m1) + '\\), \\(\\mathbb E[Y]=' + tx(m2) + '\\), \\(\\textbf{Var}(X)=' + v1 + '\\), \\(\\textbf{Var}(Y)=' + v2 + '\\) et \\(\\textbf{Cov}(X,Y)=' + tx(c) + '\\). Soit \\(Z=' + [lin(a, 'X', true), lin(b, 'Y'), k ? sgn(k) : ''].join('') + '\\). Calculer \\(\\mathbb E[Z]\\) et \\(\\textbf{Var}(Z)\\).'),
      champs: [num(E, '\\mathbb E[Z]'), num(V, '\\textbf{Var}(Z)')],
      corrige: p('Par linéarité de l’espérance, \\(\\mathbb E[Z]=' + tx(a) + '\\times' + (m1 < 0 ? '(' + tx(m1) + ')' : tx(m1)) + (b < 0 ? '-' : '+') + tx(Math.abs(b)) + '\\times' + (m2 < 0 ? '(' + tx(m2) + ')' : tx(m2)) + (k ? sgn(k) : '') + '=' + tx(E) + '\\). La constante ne modifie pas la variance :') +
        '\\[\\textbf{Var}(Z)=a^2\\textbf{Var}(X)+b^2\\textbf{Var}(Y)+2ab\\,\\textbf{Cov}(X,Y)=' + (a * a * v1) + '+' + (b * b * v2) + (2 * a * b * c < 0 ? '' : '+') + tx(2 * a * b * c) + '=' + tx(V) + '\\]'
    };
  } };

  T['koenig-huygens'] = { titre: 'Variance par la formule de Kœnig-Huygens', gen: function (R) {
    var xs = [R.int(-2, 1), R.int(2, 4), R.int(5, 8)];
    var p1 = R.int(1, 5), p2 = R.int(1, 8 - p1), p3 = 10 - p1 - p2;
    var P = [p1 / 10, p2 / 10, p3 / 10];
    var E = xs[0] * P[0] + xs[1] * P[1] + xs[2] * P[2], E2 = xs[0] * xs[0] * P[0] + xs[1] * xs[1] * P[1] + xs[2] * xs[2] * P[2];
    return {
      enonce: p('La variable \\(X\\) prend les valeurs \\(' + xs.join(',\\ ') + '\\) avec les probabilités \\(' + P.map(function (v) { return tx(v); }).join(',\\ ') + '\\). Calculer \\(\\mathbb E[X]\\), \\(\\mathbb E[X^2]\\) puis \\(\\textbf{Var}(X)\\).'),
      champs: [num(E, '\\mathbb E[X]'), num(E2, '\\mathbb E[X^2]'), num(E2 - E * E, '\\textbf{Var}(X)')],
      corrige: '\\[\\mathbb E[X]=' + xs.map(function (x, i) { return tx(x) + '\\times' + tx(P[i]); }).join('+') + '=' + tx(E) + '\\]' +
        '\\[\\mathbb E[X^2]=' + xs.map(function (x, i) { return tx(x * x) + '\\times' + tx(P[i]); }).join('+') + '=' + tx(E2) + '\\]' +
        p('Par la formule de Kœnig-Huygens, \\(\\textbf{Var}(X)=\\mathbb E[X^2]-\\mathbb E[X]^2=' + tx(E2) + '-' + tx(E * E) + '=' + tx(E2 - E * E) + '\\).')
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
  T['moments-empiriques'] = { titre: 'Moyennes, variance et covariance empiriques', gen: function (R) {
    var D = dataset(R, 5), M = moments(D.X, D.Y);
    return {
      enonce: p('On observe \\(\\textbf{X}=(' + D.X.join(',') + ')\\) et \\(\\textbf{Y}=(' + D.Y.join(',') + ')\\). Calculer \\(\\overline{\\textbf{X}}\\), \\(\\overline{\\textbf{Y}}\\), \\(\\widetilde{\\textbf{Var}}(\\textbf{X})\\) et \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})\\) (convention en \\(1/n\\)).'),
      champs: [num(M.mx, '\\overline{\\textbf{X}}'), num(M.my, '\\overline{\\textbf{Y}}'), num(M.vx, '\\widetilde{\\textbf{Var}}(\\textbf{X})'), num(M.c, '\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})')],
      corrige: p('\\(\\overline{\\textbf{X}}=' + tx(M.mx) + '\\) et \\(\\overline{\\textbf{Y}}=' + tx(M.my) + '\\). Par Kœnig-Huygens :') +
        '\\[\\widetilde{\\textbf{Var}}(\\textbf{X})=\\overline{\\textbf{X}^2}-\\overline{\\textbf{X}}^2=' + tx(M.vx + M.mx * M.mx) + '-' + tx(M.mx * M.mx) + '=' + tx(M.vx) + '\\]' +
        '\\[\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=\\overline{\\textbf{XY}}-\\overline{\\textbf{X}}\\,\\overline{\\textbf{Y}}=' + tx(M.c + M.mx * M.my) + '-' + tx(M.mx * M.my) + '=' + tx(M.c) + '\\]'
    };
  } };

  T['mco-moments'] = { titre: 'Estimateurs des MCO à partir des moments', gen: function (R) {
    var mx = R.int(1, 9), my = R.int(2, 20), vx = R.pick([1, 1.2, 1.5, 2, 2.5, 4, 5]), b = R.pick([-1.5, -0.8, -0.6, -0.4, 0.3, 0.5, 0.75, 1.2, 1.6, 2, 2.4, 3]);
    var c = S.round(b * vx, 4), a = my - b * mx;
    return {
      enonce: p('Sur un échantillon, on a obtenu \\(\\overline{\\textbf{X}}=' + mx + '\\), \\(\\overline{\\textbf{Y}}=' + my + '\\), \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=' + tx(c) + '\\) et \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=' + tx(vx) + '\\). Calculer \\(\\widehat{b}\\) puis \\(\\widehat{a}\\).'),
      champs: [num(b, '\\widehat{b}'), num(a, '\\widehat{a}')],
      corrige: '\\[\\widehat{b}=\\frac{\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})}{\\widetilde{\\textbf{Var}}(\\textbf{X})}=\\frac{' + tx(c) + '}{' + tx(vx) + '}=' + tx(b) + '\\qquad \\widehat{a}=\\overline{\\textbf{Y}}-\\widehat{b}\\,\\overline{\\textbf{X}}=' + my + '-' + (b < 0 ? '(' + tx(b) + ')' : tx(b)) + '\\times' + mx + '=' + tx(a) + '\\]' +
        p('La droite des MCO passe par le point moyen : c’est ce qui donne \\(\\widehat{a}\\).')
    };
  } };

  T['mco-sommes'] = { titre: 'Estimateurs des MCO à partir des sommes', gen: function (R) {
    var n = R.int(6, 10), D = dataset(R, n);
    var sx = 0, sy = 0, sxx = 0, sxy = 0;
    D.X.forEach(function (x, i) { sx += x; sy += D.Y[i]; sxx += x * x; sxy += x * D.Y[i]; });
    var b = (n * sxy - sx * sy) / (n * sxx - sx * sx), a = sy / n - b * sx / n;
    return {
      enonce: p('Sur \\(n=' + n + '\\) observations, on a \\(\\sum X_i=' + sx + '\\), \\(\\sum Y_i=' + sy + '\\), \\(\\sum X_i^2=' + sxx + '\\) et \\(\\sum X_iY_i=' + sxy + '\\). Calculer \\(\\widehat{b}\\) et \\(\\widehat{a}\\) (à 0,01 près).'),
      champs: [num(b, '\\widehat{b}', 0.01), num(a, '\\widehat{a}', 0.02)],
      corrige: p('Les équations normales donnent :') +
        '\\[\\widehat{b}=\\frac{n\\sum X_iY_i-\\sum X_i\\sum Y_i}{n\\sum X_i^2-\\left(\\sum X_i\\right)^2}=\\frac{' + n + '\\times' + sxy + '-' + sx + '\\times' + (sy < 0 ? '(' + sy + ')' : sy) + '}{' + n + '\\times' + sxx + '-' + sx + '^2}=' + tx(b, 4) + '\\]' +
        '\\[\\widehat{a}=\\overline{\\textbf{Y}}-\\widehat{b}\\,\\overline{\\textbf{X}}=' + tx(sy / n) + '-' + tx(b, 4) + '\\times' + tx(sx / n) + '=' + tx(a, 4) + '\\]'
    };
  } };

  T['r2-sce-sct'] = { titre: 'Coefficient de détermination et analyse de la variance', gen: function (R) {
    var sct = R.int(80, 900), r2 = R.real(0.3, 0.95, 2), sce = S.round(sct * r2, 2), scr = S.round(sct - sce, 2);
    return {
      enonce: p('Dans un modèle avec constante estimé par les MCO, \\(\\text{SCT}=' + sct + '\\) et \\(\\text{SCR}=' + tx(scr) + '\\). Calculer \\(\\text{SCE}\\) puis \\(R^2\\).'),
      champs: [num(sce, '\\text{SCE}'), num(sce / sct, 'R^2', 0.005)],
      corrige: p('L’équation d’analyse de la variance donne \\(\\text{SCE}=\\text{SCT}-\\text{SCR}=' + sct + '-' + tx(scr) + '=' + tx(sce) + '\\), puis :') +
        '\\[R^2=\\frac{\\text{SCE}}{\\text{SCT}}=\\frac{' + tx(sce) + '}{' + sct + '}=' + tx(sce / sct, 4) + '\\]' +
        p('Le modèle explique environ ' + fr(100 * sce / sct, 1) + ' % de la dispersion de \\(Y\\).')
    };
  } };

  T['r2-correlation'] = { titre: 'R² et coefficient de corrélation', gen: function (R) {
    var vx = R.pick([2, 4, 5, 8, 9, 16]), vy = R.pick([3, 6, 10, 12, 25]), r = R.real(-0.95, 0.95, 2);
    if (Math.abs(r) < 0.2) r = 0.62;
    var c = S.round(r * Math.sqrt(vx * vy), 3), rr = c / Math.sqrt(vx * vy);
    return {
      enonce: p('Dans un modèle linéaire simple, \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=' + vx + '\\), \\(\\widetilde{\\textbf{Var}}(\\textbf{Y})=' + vy + '\\) et \\(\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})=' + tx(c) + '\\). Calculer le coefficient de corrélation linéaire \\(r\\), puis \\(R^2\\).'),
      champs: [num(rr, 'r', 0.005), num(rr * rr, 'R^2', 0.005)],
      corrige: '\\[r=\\frac{\\widetilde{\\textbf{Cov}}(\\textbf{X},\\textbf{Y})}{\\sqrt{\\widetilde{\\textbf{Var}}(\\textbf{X})\\,\\widetilde{\\textbf{Var}}(\\textbf{Y})}}=\\frac{' + tx(c) + '}{\\sqrt{' + vx + '\\times' + vy + '}}=' + tx(rr, 4) + '\\]' +
        p('Dans le modèle simple, et seulement dans ce cas, \\(R^2=r^2=' + tx(rr * rr, 4) + '\\).')
    };
  } };

  T['sigma2-chapeau'] = { titre: 'Estimateur sans biais de la variance des perturbations', gen: function (R) {
    var n = R.int(12, 60), scr = R.real(20, 400, 1);
    return {
      enonce: p('Un modèle linéaire simple est estimé sur \\(n=' + n + '\\) observations et \\(\\text{SCR}=' + tx(scr) + '\\). Calculer \\(\\widehat{\\sigma^2}\\), l’estimateur sans biais usuel de \\(\\sigma^2\\).'),
      champs: [num(scr / (n - 2), '\\widehat{\\sigma^2}', 0.005)],
      corrige: '\\[\\widehat{\\sigma^2}=\\frac{\\text{SCR}}{n-2}=\\frac{' + tx(scr) + '}{' + (n - 2) + '}=' + tx(scr / (n - 2), 4) + '\\]' +
        p('On divise par \\(n-2\\) et non par \\(n\\) : deux paramètres ont été estimés, ce qui rend l’estimateur sans biais.')
    };
  } };

  T['variance-b'] = { titre: 'Variance estimée et erreur-type de la pente', gen: function (R) {
    var n = R.int(15, 50), s2 = R.real(0.5, 9, 2), vx = R.real(1, 12, 1);
    var v = s2 / (n * vx);
    return {
      enonce: p('Dans un modèle linéaire simple, \\(n=' + n + '\\), \\(\\widehat{\\sigma^2}=' + tx(s2) + '\\) et \\(\\widetilde{\\textbf{Var}}(\\textbf{X})=' + tx(vx) + '\\). Calculer \\(\\widehat{\\textbf{Var}}(\\widehat{b})\\) puis l’erreur-type de \\(\\widehat{b}\\).'),
      champs: [num(v, '\\widehat{\\textbf{Var}}(\\widehat{b})', Math.max(1e-4, v * 0.01)), num(Math.sqrt(v), '\\widehat{\\sigma}_{\\widehat{b}}', 0.002)],
      corrige: '\\[\\widehat{\\textbf{Var}}(\\widehat{b})=\\frac{\\widehat{\\sigma^2}}{\\sum_{i=1}^{n}(X_i-\\overline{\\textbf{X}})^2}=\\frac{\\widehat{\\sigma^2}}{n\\,\\widetilde{\\textbf{Var}}(\\textbf{X})}=\\frac{' + tx(s2) + '}{' + n + '\\times' + tx(vx) + '}=' + tx(v, 5) + '\\]' +
        p('L’erreur-type est sa racine carrée : \\(\\sqrt{' + tx(v, 5) + '}=' + tx(Math.sqrt(v), 4) + '\\).')
    };
  } };

  T['changement-unites'] = { titre: 'Effet d’un changement d’unités', gen: function (R) {
    var a = R.real(-20, 50, 1), b = R.real(0.2, 4, 2);
    var cas = R.pick([['X', 1000, 'X est désormais exprimé en milliers d’euros (au lieu d’euros)'], ['Y', 100, 'Y est désormais exprimé en centimes (au lieu d’euros)'], ['X', 0.01, 'X est désormais exprimé en centimes (au lieu d’euros)']]);
    var na, nb;
    if (cas[0] === 'X') { na = a; nb = b * cas[1]; } else { na = a * cas[1]; nb = b * cas[1]; }
    return {
      enonce: p('L’estimation donne \\(\\widehat{Y}=' + tx(a) + '+' + tx(b) + 'X\\). On change d’unité : ' + cas[2] + '. Que deviennent l’ordonnée à l’origine et la pente estimées ?'),
      champs: [num(na, "\\widehat{a}'"), num(nb, "\\widehat{b}'")],
      corrige: cas[0] === 'X'
        ? p('Si \\(X\'=X/' + tx(cas[1]) + '\\), alors \\(X=' + tx(cas[1]) + 'X\'\\) et \\(\\widehat{Y}=' + tx(a) + '+' + tx(b) + '\\times' + tx(cas[1]) + 'X\'\\) : la pente est multipliée par ' + fr(cas[1]) + ', l’ordonnée à l’origine ne change pas.')
        : p('Si \\(Y\'=' + tx(cas[1]) + 'Y\\), les deux coefficients sont multipliés par ' + fr(cas[1]) + ' : \\(\\widehat{Y}\'=' + tx(na) + '+' + tx(nb) + 'X\\).') +
          p('Le \\(R^2\\) et les statistiques de Student ne changent pas.')
    };
  } };

  T['elasticite-loglog'] = { titre: 'Élasticité dans un modèle log-log', gen: function (R) {
    var b = R.real(-1.8, 1.6, 2), pc = R.pick([1, 2, 5, 10]);
    if (Math.abs(b) < 0.1) b = 0.45;
    return {
      enonce: p('On estime \\(\\ln(Y_i)=\\widehat{a}+' + tx(b) + '\\ln(X_i)\\). De combien de pour cent varie approximativement \\(Y\\) quand \\(X\\) augmente de ' + pc + ' % ?'),
      champs: [num(b * pc, 'Variation de Y (en %)', 0.05)],
      corrige: p('Dans un modèle log-log, le coefficient est une élasticité : \\(\\frac{\\Delta Y/Y}{\\Delta X/X}\\approx ' + tx(b) + '\\). Une hausse de ' + pc + ' % de \\(X\\) entraîne donc une variation d’environ \\(' + tx(b) + '\\times ' + pc + '=' + tx(b * pc) + '\\) % de \\(Y\\).') +
        p('Le calcul exact donne \\((1+' + tx(pc / 100) + ')^{' + tx(b) + '}-1\\approx ' + tx(100 * (Math.pow(1 + pc / 100, b) - 1), 2) + '\\) %.')
    };
  } };

  T['semi-elasticite'] = { titre: 'Semi-élasticité dans un modèle log-niveau', gen: function (R) {
    var b = R.real(-0.12, 0.12, 3);
    if (Math.abs(b) < 0.01) b = 0.045;
    return {
      enonce: p('On estime \\(\\ln(Y_i)=\\widehat{a}+' + tx(b) + 'X_i\\). De combien de pour cent varie approximativement \\(Y\\) quand \\(X\\) augmente d’une unité ?'),
      champs: [num(100 * b, 'Variation de Y (en %)', 0.05)],
      corrige: p('Dans un modèle log-niveau, \\(\\frac{\\Delta Y}{Y}\\approx \\widehat{b}\\,\\Delta X\\) : une unité de plus fait varier \\(Y\\) d’environ \\(100\\times' + tx(b) + '=' + tx(100 * b) + '\\) %. Le calcul exact donne \\(\\mathrm{e}^{' + tx(b) + '}-1\\approx ' + tx(100 * (Math.exp(b) - 1), 2) + '\\) %.')
    };
  } };

  /* ---------------- Chapitre 3 ---------------- */
  T['xtx-petit'] = { titre: 'Calcul de la matrice XᵀX', gen: function (R) {
    var n = 4, x1 = [], x2 = [];
    for (var i = 0; i < n; i++) { x1.push(R.int(-2, 4)); x2.push(R.int(0, 5)); }
    var s = function (a, b) { var t = 0; for (var i = 0; i < n; i++) t += a[i] * b[i]; return t; };
    var one = [1, 1, 1, 1];
    var M = [[n, s(one, x1), s(one, x2)], [s(x1, one), s(x1, x1), s(x1, x2)], [s(x2, one), s(x2, x1), s(x2, x2)]];
    var X = x1.map(function (v, i) { return [1, v, x2[i]]; });
    return {
      enonce: p('Le modèle \\(Y_i=b_0+b_1X_{1,i}+b_2X_{2,i}+u_i\\) est estimé sur quatre observations ; la matrice des régresseurs est \\(\\textbf{X}=' + mat(X) + '\\). Calculer les coefficients de \\(\\textbf{X}^T\\textbf{X}\\).'),
      champs: [num(M[0][1], '\\sum X_{1,i}'), num(M[0][2], '\\sum X_{2,i}'), num(M[1][1], '\\sum X_{1,i}^2'), num(M[1][2], '\\sum X_{1,i}X_{2,i}'), num(M[2][2], '\\sum X_{2,i}^2')],
      corrige: p('Le coefficient \\((j,\\ell)\\) de \\(\\textbf{X}^T\\textbf{X}\\) est le produit scalaire des colonnes \\(j\\) et \\(\\ell\\) de \\(\\textbf{X}\\) ; la matrice est symétrique et son premier coefficient vaut \\(n\\) :') +
        '\\[\\textbf{X}^T\\textbf{X}=' + mat(M) + '\\]'
    };
  } };

  T['effet-marginal-quadratique'] = { titre: 'Effet marginal dans un modèle quadratique', gen: function (R) {
    var b1 = R.real(0.5, 6, 2), b2 = -R.real(0.02, 0.4, 3), x0 = R.int(1, 10);
    return {
      enonce: p('On estime \\(\\widehat{Y}=\\widehat{b}_0+' + tx(b1) + 'X-' + tx(-b2) + 'X^2\\). Calculer l’effet marginal de \\(X\\) en \\(X=' + x0 + '\\), puis la valeur \\(X^*\\) à partir de laquelle cet effet devient négatif.'),
      champs: [num(b1 + 2 * b2 * x0, '\\partial \\widehat{Y}/\\partial X', 0.005), num(-b1 / (2 * b2), 'X^*', 0.05)],
      corrige: '\\[\\frac{\\partial \\widehat{Y}}{\\partial X}=' + tx(b1) + '-2\\times' + tx(-b2) + 'X\\quad\\text{donc en }X=' + x0 + '\\text{ : }' + tx(b1 + 2 * b2 * x0, 4) + '\\]' +
        p('L’effet s’annule en \\(X^*=-\\widehat{b}_1/(2\\widehat{b}_2)=' + tx(-b1 / (2 * b2), 3) + '\\) : c’est l’effet de seuil déterminé a posteriori.')
    };
  } };

  T['r2-ajuste'] = { titre: 'R² ajusté', gen: function (R) {
    var n = R.int(20, 120), k = R.int(2, 6), r2 = R.real(0.2, 0.9, 3);
    var ra = 1 - (1 - r2) * (n - 1) / (n - k - 1);
    return {
      enonce: p('Un modèle à \\(k=' + k + '\\) variables explicatives et une constante est estimé sur \\(n=' + n + '\\) observations ; \\(R^2=' + tx(r2) + '\\). Calculer le \\(R^2\\) ajusté.'),
      champs: [num(ra, '\\overline{R}^2', 0.002)],
      corrige: '\\[\\overline{R}^2=1-(1-R^2)\\frac{n-1}{n-k-1}=1-' + tx(1 - r2) + '\\times\\frac{' + (n - 1) + '}{' + (n - k - 1) + '}=' + tx(ra, 4) + '\\]' +
        p('Il est inférieur au \\(R^2\\) : il pénalise l’ajout de variables peu explicatives.')
    };
  } };

  /* ---------------- Chapitre 4 ---------------- */
  T['student-decision'] = { titre: 'Test de Student sur un coefficient', gen: function (R) {
    var n = R.int(20, 80), k = R.int(1, 4), df = n - k - 1, se = R.real(0.05, 0.8, 3), b0 = R.pick([0, 0, 0, 1, -1]);
    var t = R.real(-4, 4, 2); if (Math.abs(t) < 0.3) t = 2.4;
    var b = S.round(b0 + t * se, 3), tt = (b - b0) / se;
    var q = S.studentQ(0.975, df), rej = Math.abs(tt) > q ? 0 : 1;
    return {
      enonce: p('Dans un modèle à \\(k=' + k + '\\) régresseurs et une constante estimé sur \\(n=' + n + '\\) observations, \\(\\widehat{b}_1=' + tx(b) + '\\) avec une erreur-type de \\(' + tx(se) + '\\). On teste \\((H_0):b_1=' + b0 + '\\) contre \\((H_1):b_1\\neq ' + b0 + '\\) au niveau 5 %. On donne \\(t_{0{,}975}(' + df + ')=' + tx(q, 3) + '\\).'),
      champs: [num(tt, '\\widehat{t}', 0.01), choix(rej, 'Décision', DEC_REJ)],
      corrige: '\\[\\widehat{t}=\\frac{\\widehat{b}_1-' + (b0 < 0 ? '(' + b0 + ')' : b0) + '}{\\widehat{\\sigma}_{\\widehat{b}_1}}=\\frac{' + tx(b) + (b0 ? (b0 > 0 ? '-' + b0 : '+' + (-b0)) : '') + '}{' + tx(se) + '}=' + tx(tt, 3) + '\\]' +
        p('Sous \\((H_0)\\), \\(\\widehat{t}\\) suit une loi de Student à \\(n-k-1=' + df + '\\) degrés de liberté. Comme \\(|\\widehat{t}|=' + tx(Math.abs(tt), 3) + (rej === 0 ? '>' : '\\leq ') + tx(q, 3) + '\\), ' + (rej === 0 ? 'on rejette \\((H_0)\\) au niveau 5 %.' : 'on ne rejette pas \\((H_0)\\) au niveau 5 %.'))
    };
  } };

  T['intervalle-confiance'] = { titre: 'Intervalle de confiance d’un coefficient', gen: function (R) {
    var df = R.int(15, 90), b = R.real(-3, 3, 3), se = R.real(0.05, 0.9, 3), lv = R.pick([0.9, 0.95, 0.99]);
    var q = S.studentQ(1 - (1 - lv) / 2, df);
    return {
      enonce: p('On a \\(\\widehat{b}_2=' + tx(b) + '\\), d’erreur-type \\(' + tx(se) + '\\), avec ' + df + ' degrés de liberté. On donne \\(t_{' + tx(1 - (1 - lv) / 2, 3) + '}(' + df + ')=' + tx(q, 3) + '\\). Donner l’intervalle de confiance à ' + fr(100 * lv) + ' % de \\(b_2\\).'),
      champs: [num(b - q * se, 'Borne inférieure', 0.005), num(b + q * se, 'Borne supérieure', 0.005)],
      corrige: '\\[\\left[\\widehat{b}_2-t\\,\\widehat{\\sigma}_{\\widehat{b}_2}\\,;\\,\\widehat{b}_2+t\\,\\widehat{\\sigma}_{\\widehat{b}_2}\\right]=\\left[' + tx(b) + '-' + tx(q, 3) + '\\times' + tx(se) + '\\,;\\,' + tx(b) + '+' + tx(q, 3) + '\\times' + tx(se) + '\\right]=\\left[' + tx(b - q * se, 3) + '\\,;\\,' + tx(b + q * se, 3) + '\\right]\\]' +
        p((b - q * se) * (b + q * se) > 0 ? 'L’intervalle ne contient pas 0 : le coefficient est significatif à ce niveau.' : 'L’intervalle contient 0 : le coefficient n’est pas significatif à ce niveau.')
    };
  } };

  T['fisher-r2'] = { titre: 'Test de significativité globale à partir du R²', gen: function (R) {
    var n = R.int(25, 150), k = R.int(2, 5), r2 = R.real(0.03, 0.6, 3);
    var F = (r2 / k) / ((1 - r2) / (n - k - 1)), q = S.fisherQ(0.95, k, n - k - 1), rej = F > q ? 0 : 1;
    return {
      enonce: p('Un modèle à \\(k=' + k + '\\) régresseurs et une constante, estimé sur \\(n=' + n + '\\) observations, a un \\(R^2\\) de \\(' + tx(r2) + '\\). Tester la significativité globale au niveau 5 % ; on donne \\(f_{0{,}95}(' + k + ',' + (n - k - 1) + ')=' + tx(q, 3) + '\\).'),
      champs: [num(F, 'F', 0.02), choix(rej, 'Décision', DEC_REJ)],
      corrige: '\\[F=\\frac{R^2/k}{(1-R^2)/(n-k-1)}=\\frac{' + tx(r2) + '/' + k + '}{' + tx(1 - r2) + '/' + (n - k - 1) + '}=' + tx(F, 3) + '\\]' +
        p('Sous \\((H_0):b_1=\\cdots=b_k=0\\), \\(F\\) suit une loi de Fisher à \\((' + k + ',' + (n - k - 1) + ')\\) degrés de liberté. ' + (rej === 0 ? 'Comme \\(F>' + tx(q, 3) + '\\), on rejette \\((H_0)\\) : le modèle est globalement significatif.' : 'Comme \\(F\\leq ' + tx(q, 3) + '\\), on ne rejette pas \\((H_0)\\).'))
    };
  } };

  T['fisher-scr'] = { titre: 'Test de Fisher de contraintes linéaires', gen: function (R) {
    var n = R.int(30, 120), k = R.int(3, 6), qn = R.int(1, Math.min(3, k)), scr = R.real(50, 500, 1), inc = R.real(0.01, 0.25, 3);
    var scrc = S.round(scr * (1 + inc), 1), df = n - k - 1;
    var F = ((scrc - scr) / qn) / (scr / df), q = S.fisherQ(0.95, qn, df), rej = F > q ? 0 : 1;
    return {
      enonce: p('Modèle non contraint : \\(k=' + k + '\\) régresseurs et une constante, \\(n=' + n + '\\), \\(\\text{SCR}=' + tx(scr) + '\\). Modèle contraint par \\(q=' + qn + '\\) contrainte' + (qn > 1 ? 's' : '') + ' : \\(\\text{SCR}_c=' + tx(scrc) + '\\). Tester les contraintes au niveau 5 % ; on donne \\(f_{0{,}95}(' + qn + ',' + df + ')=' + tx(q, 3) + '\\).'),
      champs: [num(F, 'F', 0.02), choix(rej, 'Décision', DEC_REJ)],
      corrige: '\\[F=\\frac{(\\text{SCR}_c-\\text{SCR})/q}{\\text{SCR}/(n-k-1)}=\\frac{(' + tx(scrc) + '-' + tx(scr) + ')/' + qn + '}{' + tx(scr) + '/' + df + '}=' + tx(F, 3) + '\\]' +
        p(rej === 0 ? 'Comme \\(F>' + tx(q, 3) + '\\), on rejette les contraintes au niveau 5 %.' : 'Comme \\(F\\leq ' + tx(q, 3) + '\\), on ne rejette pas les contraintes : le modèle contraint est acceptable.')
    };
  } };

  T['durbin-watson'] = { titre: 'Statistique de Durbin-Watson', gen: function (R) {
    var rho = R.real(-0.8, 0.9, 2);
    var dw = 2 * (1 - rho);
    var sens = R.u() < 0.5;
    return sens ? {
      enonce: p('Le coefficient d’autocorrélation d’ordre 1 des résidus vaut \\(\\widehat{\\rho}=' + tx(rho) + '\\). Donner la valeur approchée de la statistique de Durbin-Watson.'),
      champs: [num(dw, 'DW', 0.01)],
      corrige: p('On a \\(DW\\approx 2(1-\\widehat{\\rho})=2\\times(1-' + (rho < 0 ? '(' + tx(rho) + ')' : tx(rho)) + ')=' + tx(dw) + '\\). ' + (dw < 1.5 ? 'Une valeur nettement inférieure à 2 signale une autocorrélation positive.' : dw > 2.5 ? 'Une valeur nettement supérieure à 2 signale une autocorrélation négative.' : 'Une valeur proche de 2 est compatible avec l’absence d’autocorrélation.'))
    } : {
      enonce: p('La statistique de Durbin-Watson vaut \\(DW=' + tx(dw) + '\\). En déduire une valeur approchée de \\(\\widehat{\\rho}\\).'),
      champs: [num(rho, '\\widehat{\\rho}', 0.01)],
      corrige: p('De \\(DW\\approx 2(1-\\widehat{\\rho})\\), on tire \\(\\widehat{\\rho}\\approx 1-DW/2=' + tx(rho) + '\\).')
    };
  } };

  /* ---------------- Data mining ---------------- */
  T['centrer-reduire'] = { titre: 'Centrer et réduire une variable', gen: function (R) {
    var x = [R.int(2, 9), R.int(5, 14), R.int(8, 20), R.int(1, 12)];
    var n = 4, m = (x[0] + x[1] + x[2] + x[3]) / n, v = x.reduce(function (s, a) { return s + (a - m) * (a - m); }, 0) / n, sd = Math.sqrt(v);
    var i = R.int(0, 3);
    return {
      enonce: p('Une variable prend les valeurs \\(' + x.join(',\\ ') + '\\) sur quatre individus. Calculer sa moyenne, son écart-type (convention en \\(1/n\\)), puis la valeur centrée réduite de l’individu ' + (i + 1) + '.'),
      champs: [num(m, '\\overline{x}'), num(sd, 's', 0.005), num((x[i] - m) / sd, 'z_' + (i + 1), 0.005)],
      corrige: p('\\(\\overline{x}=' + tx(m) + '\\), \\(s^2=\\frac{1}{4}\\sum(x_j-\\overline{x})^2=' + tx(v) + '\\), donc \\(s=' + tx(sd, 4) + '\\).') +
        '\\[z_' + (i + 1) + '=\\frac{x_' + (i + 1) + '-\\overline{x}}{s}=\\frac{' + x[i] + '-' + tx(m) + '}{' + tx(sd, 4) + '}=' + tx((x[i] - m) / sd, 4) + '\\]'
    };
  } };

  T['chi2-independance'] = { titre: 'Effectif théorique et contribution au khi-deux', gen: function (R) {
    var N = [[R.int(5, 40), R.int(5, 40), R.int(5, 40)], [R.int(5, 40), R.int(5, 40), R.int(5, 40)]];
    var li = N.map(function (r) { return r[0] + r[1] + r[2]; }), co = [0, 1, 2].map(function (j) { return N[0][j] + N[1][j]; }), n = li[0] + li[1];
    var i = R.int(0, 1), j = R.int(0, 2), e = li[i] * co[j] / n, ctr = Math.pow(N[i][j] - e, 2) / e;
    return {
      enonce: p('Tableau de contingence :') + '\\[\\begin{array}{c|ccc}&b_1&b_2&b_3\\\\\\hline a_1&' + N[0].join('&') + '\\\\a_2&' + N[1].join('&') + '\\end{array}\\]' +
        p('Calculer l’effectif théorique sous indépendance de la case \\((a_' + (i + 1) + ',b_' + (j + 1) + ')\\), puis sa contribution à la statistique du \\(\\chi^2\\).'),
      champs: [num(e, 'n^{\\star}_{' + (i + 1) + ',' + (j + 1) + '}', 0.01), num(ctr, '\\text{contribution}', 0.005)],
      corrige: '\\[n^{\\star}_{' + (i + 1) + ',' + (j + 1) + '}=\\frac{n_{' + (i + 1) + ',\\bullet}\\,n_{\\bullet,' + (j + 1) + '}}{n}=\\frac{' + li[i] + '\\times' + co[j] + '}{' + n + '}=' + tx(e, 3) + '\\]' +
        '\\[\\frac{(n_{' + (i + 1) + ',' + (j + 1) + '}-n^{\\star})^2}{n^{\\star}}=\\frac{(' + N[i][j] + '-' + tx(e, 3) + ')^2}{' + tx(e, 3) + '}=' + tx(ctr, 4) + '\\]'
    };
  } };

  T['distance-ward'] = { titre: 'Distance de Ward entre deux classes', gen: function (R) {
    var N = R.pick([5, 6, 8, 10]), n1 = R.int(1, 3), n2 = R.int(1, 3);
    var g1 = [R.int(0, 8), R.int(0, 8)], g2 = [R.int(0, 8), R.int(0, 8)];
    if (g1[0] === g2[0] && g1[1] === g2[1]) g2[0] += 2;
    var p1 = n1 / N, p2 = n2 / N, d2 = Math.pow(g1[0] - g2[0], 2) + Math.pow(g1[1] - g2[1], 2), w = p1 * p2 / (p1 + p2) * d2;
    return {
      enonce: p('Sur ' + N + ' individus équipondérés, la classe \\(C_1\\) compte ' + n1 + ' individu' + (n1 > 1 ? 's' : '') + ' de centre de gravité \\(g_1=(' + g1.join(',') + ')\\), et la classe \\(C_2\\) en compte ' + n2 + ' de centre \\(g_2=(' + g2.join(',') + ')\\). Calculer la distance de Ward entre les deux classes.'),
      champs: [num(w, '\\Delta(C_1,C_2)', 0.005)],
      corrige: p('Les poids des classes sont \\(p_1=' + n1 + '/' + N + '\\) et \\(p_2=' + n2 + '/' + N + '\\), et \\(\\lVert g_1-g_2\\rVert^2=' + d2 + '\\) :') +
        '\\[\\Delta(C_1,C_2)=\\frac{p_1p_2}{p_1+p_2}\\lVert g_1-g_2\\rVert^2=\\frac{' + tx(p1, 4) + '\\times' + tx(p2, 4) + '}{' + tx(p1 + p2, 4) + '}\\times' + d2 + '=' + tx(w, 4) + '\\]' +
        p('C’est la perte d’inertie inter-classes provoquée par la fusion de \\(C_1\\) et \\(C_2\\).')
    };
  } };

  ECO.FLASH = T;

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
    if (!def) { box.innerHTML = '<p class="ftitre">Exercice indisponible : ' + ECO.esc(id) + '</p>'; return; }
    var ex = def.gen(S.rng(seed));
    var champs = ex.champs.map(function (f, i) {
      var lab = window.katex ? katex.renderToString(f.label, { throwOnError: false }) : f.label;
      if (f.type === 'choix') {
        return '<label>' + ECO.esc(f.label) + ' <select data-i="' + i + '"><option value="">—</option>' + f.options.map(function (o, k) { return '<option value="' + k + '">' + ECO.esc(o) + '</option>'; }).join('') + '</select></label>';
      }
      return '<label>' + lab + ' =<input type="text" inputmode="decimal" autocomplete="off" data-i="' + i + '"></label>';
    }).join('');
    box.innerHTML =
      '<p class="ftitre">' + ECO.esc(def.titre) + '</p>' +
      '<div class="prose">' + ECO.tex(ex.enonce) + '</div>' +
      '<form class="reponses" novalidate>' + champs +
      '<button type="submit" class="bouton">Vérifier</button>' +
      '<button type="button" class="lien-bouton" data-a="corrige">Voir le corrigé</button>' +
      '<button type="button" class="lien-bouton" data-a="autre">Autre variante</button></form>' +
      '<div class="verdict" aria-live="polite"></div>' +
      '<div class="solution prose" hidden>' + ECO.tex(ex.corrige) + '</div>' +
      '<div class="graine">Seed ' + seed + ' · <button type="button" class="lien-bouton" style="min-height:0;font-size:12.5px" data-a="lien">Copier le lien de cette variante</button></div>';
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
      verdict.textContent = all ? 'Tout est juste.' : (n === 0 ? 'Aucune réponse juste' : n + ' réponse' + (n > 1 ? 's' : '') + ' juste' + (n > 1 ? 's' : '')) + ' sur ' + ex.champs.length + '. Les cases en rouge sont à revoir.';
      if (all) sol.hidden = false;
    });
    box.querySelector('[data-a="corrige"]').addEventListener('click', function () { sol.hidden = !sol.hidden; });
    box.querySelector('[data-a="autre"]').addEventListener('click', function () { render(box, ECO.randomSeed()); });
    box.querySelector('[data-a="lien"]').addEventListener('click', function (ev) {
      var u = new URL(location.href);
      u.search = '?flash=' + id + '&seed=' + seed; u.hash = 'flash-' + id;
      var b = ev.target;
      (navigator.clipboard ? navigator.clipboard.writeText(u.toString()) : Promise.reject()).then(function () { b.textContent = 'Lien copié'; }, function () { prompt('Lien de cette variante :', u.toString()); });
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
