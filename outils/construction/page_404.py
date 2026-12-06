"""Page 404 du site (404.html, à la racine), servie par GitHub Pages pour toute adresse inconnue.

La page est autonome : servie à n'importe quelle profondeur, elle ne peut pas compter sur des adresses relatives.
Son script retrouve la racine du site (le premier dossier parent qui contient assets/js/site.js), puis charge les
polices du site et les données de la langue (assets/js/donnees.js, ou en/assets/js/donnees.js). Une page renommée par
une restructuration du cours (renommages) est redirigée vers sa nouvelle adresse ; sinon, la page propose les pages
dont l'adresse ou le titre ressemblent le plus à l'adresse demandée. Elle est bilingue : la partie en/ de l'adresse
choisit l'anglais.
"""
import os

from config import OUT

HTML = r'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page introuvable | Analyse de données</title>
<style>
body { margin: 0; font-family: Inter, system-ui, -apple-system, "Segoe UI", sans-serif; color: #16181d; background: #fff; }
a { color: #2448c7; text-decoration: none; }
a:hover { text-decoration: underline; }
.p4-barre { border-bottom: 1px solid #eceef2; }
.p4-barre div { max-width: 1180px; margin: 0 auto; padding: 18px 32px; display: flex; align-items: center; gap: 10px; font-weight: 600; font-size: 17px; }
.p4-barre a { color: #16181d; display: inline-flex; align-items: center; gap: 10px; }
main { max-width: 760px; margin: 0 auto; padding: 72px 32px 96px; }
.p4-code { font-size: 13px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; color: #2448c7; margin: 0 0 10px; }
h1 { font-size: 40px; line-height: 48px; letter-spacing: -.02em; margin: 0 0 16px; }
.p4-texte { font-family: "Source Serif 4", Georgia, serif; font-size: 19px; line-height: 31px; color: #3a3f4a; margin: 0 0 12px; }
.p4-adresse { font-size: 14px; color: #8a8f9b; word-break: break-all; margin: 0 0 36px; }
.p4-actions { display: flex; flex-wrap: wrap; gap: 10px; margin: 0 0 48px; }
.p4-actions a { display: inline-flex; align-items: center; min-height: 42px; padding: 0 18px; border-radius: 8px; border: 1px solid #d6d9e0; color: #16181d; font-size: 14px; font-weight: 500; }
.p4-actions a.p4-principal { background: #16181d; border-color: #16181d; color: #fff; }
.p4-actions a:hover { text-decoration: none; border-color: #2448c7; }
.p4-actions a.p4-principal:hover { background: #2b2f38; }
.p4-proches h2 { font-size: 15px; font-weight: 600; margin: 0 0 8px; }
.p4-proches ul { list-style: none; margin: 0; padding: 0; }
.p4-proches li a { display: flex; gap: 12px; align-items: baseline; padding: 12px 0; border-bottom: 1px solid #eceef2; color: #16181d; font-size: 15px; line-height: 22px; }
.p4-proches li a:hover { color: #2448c7; text-decoration: none; }
.p4-proches .n { color: #8a8f9b; font-size: 13px; min-width: 52px; }
.p4-proches .c { margin-left: auto; color: #8a8f9b; font-size: 13px; white-space: nowrap; }
.p4-pied { text-align: center; font-size: 13px; color: #8a8f9b; padding: 0 0 40px; }
@media (max-width: 640px) { main { padding: 48px 20px 72px; } h1 { font-size: 30px; line-height: 38px; } .p4-proches .c { display: none; } }
</style>
</head>
<body>
<header class="p4-barre"><div><a data-r="index.html" href="index.html"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="5" cy="17" r="2" fill="#2448c7"></circle><circle cx="10" cy="12" r="2" fill="#2448c7"></circle><circle cx="15" cy="13" r="2" fill="#2448c7"></circle><circle cx="19" cy="6" r="2" fill="#2448c7"></circle><path d="M3 20L21 4" stroke="#16181d" stroke-width="1.6"></path></svg><span>Analyse de données</span></a></div></header>
<main>
<p class="p4-code">Erreur 404</p>
<h1 data-t="titre">Cette page n’existe pas</h1>
<p class="p4-texte" data-t="texte">L’adresse demandée ne correspond à aucune page du site ; elle a peut-être changé lors d’une mise à jour du cours.</p>
<p class="p4-adresse" id="p4-adresse"></p>
<div class="p4-actions">
<a class="p4-principal" data-r="index.html" href="index.html" data-t="accueil">Revenir à l’accueil</a>
<a data-r="plan-du-site.html" href="plan-du-site.html" data-t="plan">Plan du site</a>
<a data-r="exercices.html" href="exercices.html" data-t="exercices">Exercices</a>
</div>
<section class="p4-proches" id="p4-proches" hidden><h2 data-t="proches">Pages proches</h2><ul></ul></section>
</main>
<footer class="p4-pied">© Thomas Hossen · <span data-t="droits">Tous droits réservés</span></footer>
<script>
(function () {
  'use strict';
  var EN_T = { titre: 'This page does not exist', texte: 'The requested address does not match any page of the site; it may have changed when the course was updated.',
    accueil: 'Back to the home page', plan: 'Site map', exercices: 'Exercises', proches: 'Closest pages', droits: 'All rights reserved' };
  var chemin = location.pathname;
  document.getElementById('p4-adresse').textContent = decodeURIComponent(chemin);
  /* racines possibles : chaque dossier parent de l'adresse, du plus profond au plus haut */
  var segs = chemin.split('/').slice(0, -1), cands = [];
  for (var i = segs.length; i >= 1; i--) cands.push(segs.slice(0, i).join('/') + '/');
  function essai(k) {
    if (k >= cands.length) return;
    fetch(cands[k] + 'assets/js/site.js', { method: 'HEAD', cache: 'no-store' }).then(function (r) {
      if (r.ok) trouve(cands[k]); else essai(k + 1);
    }, function () { essai(k + 1); });
  }
  function trouve(racine) {
    var reste = chemin.slice(racine.length), en = /^en\//.test(reste);
    var base = racine + (en ? 'en/' : '');
    if (en) {
      document.documentElement.lang = 'en';
      document.title = 'Page not found | Data analysis';
      Array.prototype.forEach.call(document.querySelectorAll('[data-t]'), function (e) { if (EN_T[e.getAttribute('data-t')]) e.textContent = EN_T[e.getAttribute('data-t')]; });
      document.querySelector('.p4-barre span').textContent = 'Data analysis';
    }
    Array.prototype.forEach.call(document.querySelectorAll('[data-r]'), function (a) { a.href = base + a.getAttribute('data-r'); });
    /* polices du site seulement (la feuille de style du site supposerait sa mise en page) */
    var st = document.createElement('style');
    st.textContent = [['Inter', 400, 'inter-latin-400-normal'], ['Inter', 500, 'inter-latin-500-normal'], ['Inter', 600, 'inter-latin-600-normal'], ['Source Serif 4', 400, 'source-serif-4-latin-400-normal']]
      .map(function (f) { return "@font-face{font-family:'" + f[0] + "';font-weight:" + f[1] + ";font-display:swap;src:url(" + racine + 'assets/fonts/' + f[2] + ".woff2) format('woff2')}"; }).join('');
    document.head.appendChild(st);
    var ic = document.createElement('link'); ic.rel = 'icon'; ic.type = 'image/svg+xml'; ic.href = racine + 'assets/img/favicon.svg'; document.head.appendChild(ic);
    var s = document.createElement('script'); s.src = base + 'assets/js/donnees.js';
    s.onload = function () { proposer(base, reste.replace(/^en\//, '')); };
    document.body.appendChild(s);
  }
  function mots(x) {
    return String(x).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').split(/[^a-z0-9]+/).filter(function (m) { return m.length > 2; });
  }
  function proposer(base, reste) {
    var D = window.ECO_DONNEES || {}, pages = D.pages || [], cours = D.cours || {};
    /* page renommée par une restructuration du cours : redirection directe vers sa nouvelle adresse */
    var R = D.renommages || {}, cible = R[reste.split('#')[0]];
    if (cible) { location.replace(base + cible + location.search + location.hash); return; }
    var nom = reste.split('/').pop().replace(/\.html?$/, ''), dossier = reste.split('/')[0];
    var num = (/^(\d+(?:-\d+)*)-/.exec(nom) || [])[1];
    num = num ? num.replace(/-/g, '.') : '';
    var cherches = mots(nom);
    var notes = pages.map(function (p) {
      var cible = mots(p.u.split('/').pop() + ' ' + p.t), sc = 0;
      cherches.forEach(function (m) { if (cible.indexOf(m) >= 0) sc += 2; else if (cible.some(function (c) { return c.indexOf(m) === 0 || m.indexOf(c) === 0; })) sc += 1; });
      var meme = p.u.split('/')[0] === dossier;
      if (num && p.n === num) sc += meme ? 4 : 1;
      if (sc && meme) sc += 1;
      return { p: p, sc: sc };
    }).filter(function (x) { return x.sc > 1; }).sort(function (a, b) { return b.sc - a.sc; }).slice(0, 6);
    if (!notes.length) return;
    var sec = document.getElementById('p4-proches'), ul = sec.querySelector('ul');
    notes.forEach(function (x) {
      var li = document.createElement('li'), a = document.createElement('a');
      a.setAttribute('href', base + x.p.u);
      [['n', x.p.n], ['', String(x.p.t).replace(/\$/g, '')], ['c', cours[x.p.c] || '']].forEach(function (z) {
        var sp = document.createElement('span'); if (z[0]) sp.className = z[0]; sp.textContent = z[1]; a.appendChild(sp);
      });
      li.appendChild(a); ul.appendChild(li);
    });
    sec.hidden = false;
  }
  essai(0);
})();
</script>
</body>
</html>
'''


def ecrire():
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(HTML)
