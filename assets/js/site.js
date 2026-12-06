/* ==========================================================================
   Économétrie — script commun
   Menu, démonstrations, glossaire en infobulle, générateurs intégrés,
   recherche (Ctrl K), sommaire actif.
   ========================================================================== */
(function () {
  'use strict';
  var ROOT = document.body.getAttribute('data-root') || '';
  var ECO = (window.ECO = window.ECO || {});
  /* Langue de la page : les textes de l'interface existent en français et en anglais ;
     les générateurs, communs aux deux langues, sont à la racine du site. */
  var EN = document.documentElement.lang === 'en';
  function L(fr, en) { return EN ? en : fr; }
  var SHARED = document.body.getAttribute('data-shared');
  if (SHARED === null) SHARED = ROOT;
  ECO.EN = EN; ECO.L = L; ECO.shared = SHARED;

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  ECO.esc = esc;
  ECO.root = ROOT;

  /* ---------- Menu (petits écrans) ---------- */
  var bm = $('#bouton-menu'), plan = $('#plan');
  if (bm && plan) {
    var fp = document.createElement('button');
    fp.type = 'button'; fp.className = 'fermer-plan'; fp.textContent = L('Fermer le plan ×', 'Close the menu ×');
    plan.insertBefore(fp, plan.firstChild);
    var setPlan = function (o) { plan.classList.toggle('ouvert', o); bm.setAttribute('aria-expanded', o ? 'true' : 'false'); };
    bm.addEventListener('click', function (e) { e.stopPropagation(); setPlan(!plan.classList.contains('ouvert')); });
    fp.addEventListener('click', function () { setPlan(false); bm.focus(); });
    document.addEventListener('click', function (e) { if (plan.classList.contains('ouvert') && !plan.contains(e.target)) setPlan(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setPlan(false); });
  } else if (bm) { bm.style.display = 'none'; }
  if (plan) {
    var cur = $('a[aria-current="page"]', plan);
    if (cur && cur.scrollIntoView) { try { cur.scrollIntoView({ block: 'center' }); } catch (e) {} window.scrollTo(0, 0); }
  }

  /* ---------- Démonstrations : tout déplier / replier ---------- */
  var bd = $('[data-action="demos"]');
  if (bd) {
    bd.addEventListener('click', function () {
      var ds = $$('details.demo');
      var open = ds.some(function (d) { return !d.open; });
      ds.forEach(function (d) { d.open = open; });
      bd.textContent = open ? L('Replier toutes les démonstrations', 'Collapse all proofs') : L('Déplier toutes les démonstrations', 'Expand all proofs');
    });
  }
  // une ancre vers une démonstration l'ouvre
  function openTarget() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    if (el && el.tagName === 'DETAILS') el.open = true;
    var d = el && el.closest && el.closest('details');
    if (d) d.open = true;
  }
  window.addEventListener('hashchange', openTarget);
  openTarget();

  /* ---------- Glossaire : première occurrence de chaque terme ---------- */
  function linkGlossary() {
    var G = window.GLOSSAIRE;
    var prose = $('.prose');
    if (!G || !prose || document.body.getAttribute('data-noglossaire') !== null) return;
    var here = document.body.getAttribute('data-glossaire-page');
    var entries = [];
    var cours = document.body.getAttribute('data-course');
    var IA = 'intelligence-artificielle';
    G.forEach(function (g) {
      /* une entrée du cours d'IA n'est relevée que dans ce cours ; ce cours ne relève que ses entrées et celles du data mining */
      if (g.c && (cours === IA ? (g.c !== IA && g.c !== 'data-mining') : g.c === IA)) return;
      (g.formes || [g.terme]).forEach(function (f) { entries.push({ g: g, f: f }); });
    });
    entries.sort(function (a, b) { return b.f.length - a.f.length; });
    var done = {};
    var walker = document.createTreeWalker(prose, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        var p = n.parentNode;
        if (!n.nodeValue || n.nodeValue.length < 4) return NodeFilter.FILTER_REJECT;
        if (p.closest('.katex, a, code, pre, h1, h2, h3, h4, summary, .etiquette, button, figcaption, .bulle, .tableau, .liste-sections, .footnotes, .vocabulaire, .figure-bloc, .criteres, .lecture-table'))
          return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    var count = 0;
    nodes.forEach(function (node) {
      if (count > 40) return;
      var text = node.nodeValue;
      for (var i = 0; i < entries.length; i++) {
        var e = entries[i];
        if (done[e.g.id] || e.g.id === here) continue;
        var acr = (e.f.match(/[A-ZÀ-Þ]/g) || []).length >= 2;
        var re = new RegExp('(^|[^A-Za-zÀ-ÿ\\-])(' + e.f.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')(?![A-Za-zÀ-ÿ])', acr ? '' : 'i');
        var m = re.exec(text);
        if (!m) continue;
        var start = m.index + m[1].length;
        var before = document.createTextNode(text.slice(0, start));
        var after = document.createTextNode(text.slice(start + m[2].length));
        var wrap = document.createElement('span');
        wrap.className = 'terme-wrap';
        var b = document.createElement('span');
        b.setAttribute('role', 'button');
        b.tabIndex = 0;
        b.className = 'terme';
        b.textContent = m[2];
        b.setAttribute('aria-expanded', 'false');
        b.setAttribute('data-g', e.g.id);
        wrap.appendChild(b);
        node.parentNode.insertBefore(before, node);
        node.parentNode.insertBefore(wrap, node);
        node.parentNode.insertBefore(after, node);
        node.parentNode.removeChild(node);
        done[e.g.id] = true;
        count++;
        node = after; text = after.nodeValue; i = -1;
      }
    });
  }
  var GIDX = {};
  (window.GLOSSAIRE || []).forEach(function (g) { GIDX[g.id] = g; });
  var openWrap = null, pinned = false;
  function closeBulle() {
    if (!openWrap) return;
    var bl = $('.bulle', openWrap);
    if (bl) bl.remove();
    $('span.terme', openWrap).setAttribute('aria-expanded', 'false');
    openWrap = null; pinned = false;
  }
  function openBulle(wrap) {
    if (openWrap === wrap) return;
    closeBulle();
    var b = $('span.terme', wrap);
    var g = GIDX[b.getAttribute('data-g')];
    if (!g) return;
    var d = document.createElement('span');
    d.className = 'bulle';
    d.setAttribute('role', 'tooltip');
    d.id = 'bulle-' + g.id;
    d.innerHTML = '<span class="bt">' + esc(g.terme) + (g.en ? ' <span>· ' + esc(g.en) + '</span>' : '') + '</span>' +
      '<span>' + g.def + '</span>' +
      '<a href="' + ROOT + 'glossaire.html#' + g.id + '">' + L('Ouvrir dans le glossaire', 'Open in the glossary') + ' →</a>';
    wrap.appendChild(d);
    b.setAttribute('aria-expanded', 'true');
    b.setAttribute('aria-describedby', d.id);
    // évite le débordement à droite
    var r = d.getBoundingClientRect();
    if (r.right > window.innerWidth - 12) d.style.left = Math.min(-12, window.innerWidth - 12 - r.right - 12) + 'px';
    openWrap = wrap;
  }
  document.addEventListener('mouseover', function (ev) {
    var w = ev.target.closest && ev.target.closest('.terme-wrap');
    if (w) { if (!pinned) openBulle(w); }
  });
  document.addEventListener('mouseout', function (ev) {
    var w = ev.target.closest && ev.target.closest('.terme-wrap');
    if (w && !pinned && !(ev.relatedTarget && w.contains(ev.relatedTarget))) closeBulle();
  });
  document.addEventListener('click', function (ev) {
    var b = ev.target.closest && ev.target.closest('span.terme');
    if (b) {
      var w = b.parentNode;
      if (openWrap === w && pinned) { closeBulle(); return; }
      openBulle(w); pinned = true;
      return;
    }
    if (openWrap && !(ev.target.closest && ev.target.closest('.bulle'))) closeBulle();
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') closeBulle();
    if ((ev.key === 'Enter' || ev.key === ' ') && ev.target.classList && ev.target.classList.contains('terme')) { ev.preventDefault(); ev.target.click(); }
  });
  document.addEventListener('focusin', function (ev) {
    var b = ev.target.closest && ev.target.closest('span.terme');
    if (b) openBulle(b.parentNode);
  });
  linkGlossary();

  /* ---------- Générateurs intégrés ---------- */
  function randomSeed() { return String(10000 + Math.floor(Math.random() * 89990000)); }
  ECO.randomSeed = randomSeed;
  $$('.generateur').forEach(function (box) {
    var code = box.getAttribute('data-gen');
    var q = box.getAttribute('data-q');
    var full = $('[data-action="plein-ecran"]', box);
    var lien = $('[data-action="lien"]', box);
    var vide = $('.gvide', box);
    var frame = null, seed = null;
    function url(s, embed) {
      var u = SHARED + 'generateurs/' + code + '.html?seed=' + s + (EN ? '&lang=en' : '');
      if (q) u += '&q=' + q;
      if (embed) u += '&embed=1';
      return u;
    }
    function load(s) {
      seed = s;
      if (!frame) {
        frame = document.createElement('iframe');
        frame.title = L('Générateur : ', 'Generator: ') + ($('strong', box) || {}).textContent;
        if (vide) vide.remove();
        box.appendChild(frame);
      }
      frame.src = url(s, true);
      full.href = url(s, false);
    }
    lien.addEventListener('click', function () {
      var u = new URL(url(seed, false), location.href).toString();
      (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { lien.textContent = L('Lien copié', 'Link copied'); setTimeout(function () { lien.textContent = L('Copier le lien de cet énoncé', 'Copy the link to this exercise'); }, 2000); }, function () { prompt(L('Lien de cet énoncé :', 'Link to this exercise:'), u); });
    });
    window.addEventListener('message', function (ev) {
      if (!frame || ev.source !== frame.contentWindow) return;
      var d = ev.data || {};
      if (d.kitHeight) frame.style.height = Math.max(400, d.kitHeight + 8) + 'px';
      if (d.kitSeed) { seed = d.kitSeed; full.href = url(d.kitSeed, false); }
    });
    var s0 = new URLSearchParams(location.search).get('seed-' + code);
    var go = function () { load(s0 || randomSeed()); };
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); go(); }
      }, { rootMargin: '400px' });
      io.observe(box);
    } else go();
  });

  /* ---------- Feuille d'exercices imprimable : filtre par niveau, corrigés, impression ---------- */
  (function () {
    if (!document.body.classList.contains('page-feuille')) return;
    var cases = $$('.feuille-barre input[value]');
    function filtrer() {
      var garder = {};
      cases.forEach(function (c) { garder[c.value] = c.checked; });
      $$('.feuille-exo').forEach(function (e) {
        var v = e.getAttribute('data-niveau');
        e.classList.toggle('masque', !!(v && garder[v] === false));
      });
      $$('.feuille-page').forEach(function (h) {
        var vu = false, n = h.nextElementSibling;
        while (n && n.classList.contains('feuille-exo')) { if (!n.classList.contains('masque')) vu = true; n = n.nextElementSibling; }
        h.classList.toggle('masque', !vu);
      });
    }
    cases.forEach(function (c) { c.addEventListener('change', filtrer); });
    var co = $('#feuille-corriges');
    if (co) co.addEventListener('change', function () { document.body.classList.toggle('sans-corriges', !co.checked); });
    var imp = $('[data-action="imprimer"]');
    if (imp) imp.addEventListener('click', function () { window.print(); });
  })();

  /* ---------- Progression enregistrée dans le navigateur (pages lues, questions réussies) ----------
     Rien ne quitte le navigateur : la progression est gardée dans localStorage, sous la clef eco-progression,
     commune aux versions française et anglaise (même adresse relative des pages). */
  var PROG = 'eco-progression';
  function progLire() {
    try { var p = JSON.parse(localStorage.getItem(PROG) || '{}'); p.pages = p.pages || {}; p.qcm = p.qcm || {}; return p; }
    catch (e) { return { pages: {}, qcm: {} }; }
  }
  function progEcrire(p) { try { localStorage.setItem(PROG, JSON.stringify(p)); return true; } catch (e) { return false; } }
  function cleDe(url) {
    var segs = String(url).split('#')[0].split('?')[0].split('/').filter(Boolean);
    return segs.length >= 2 ? decodeURIComponent(segs.slice(-2).join('/')) : '';
  }
  var COURS_RE = /^(econometrie|data-mining|econometrie-appliquee|intelligence-artificielle)\//;
  var CLE = cleDe(location.pathname);
  ECO.prog = { lire: progLire, ecrire: progEcrire, cle: cleDe };
  (function () {
    var art = $('main.page article.article');
    if (!art || !COURS_RE.test(CLE)) return;
    var voisins = $('nav.voisins', art);
    var bloc = document.createElement('div');
    bloc.className = 'progression-page';
    bloc.innerHTML = '<button type="button" class="bouton-lu" aria-pressed="false"></button>' +
      '<a href="' + ROOT + 'progression.html">' + L('Voir ma progression', 'See my progress') + '</a>';
    if (voisins) art.insertBefore(bloc, voisins); else art.appendChild(bloc);
    var bouton = $('.bouton-lu', bloc), retire = false;
    function etat() {
      var lu = !!progLire().pages[CLE];
      bouton.setAttribute('aria-pressed', String(lu));
      bouton.textContent = lu ? L('Page lue ✓', 'Page read ✓') : L('Marquer comme lue', 'Mark as read');
      bloc.classList.toggle('lue', lu);
    }
    function marquer(lu) {
      var p = progLire();
      if (lu) p.pages[CLE] = Date.now(); else delete p.pages[CLE];
      progEcrire(p); etat();
      var pl = $('#plan');
      if (pl) $$('a[href]', pl).forEach(function (a) { if (cleDe(a.href) === CLE) a.classList.toggle('lu', lu); });
    }
    bouton.addEventListener('click', function () { var lu = bouton.getAttribute('aria-pressed') !== 'true'; retire = !lu; marquer(lu); });
    etat();
    /* page lue : la fin de l'article reste visible deux secondes */
    if ('IntersectionObserver' in window) {
      var minuterie = null;
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (e.isIntersecting && !retire && !progLire().pages[CLE]) minuterie = setTimeout(function () { marquer(true); io.disconnect(); }, 2000);
          else if (!e.isIntersecting && minuterie) { clearTimeout(minuterie); minuterie = null; }
        });
      });
      io.observe(bloc);
    }
  })();
  /* plan du cours : une coche devant les pages lues */
  (function () {
    var pl = $('#plan'); if (!pl) return;
    var lues = progLire().pages;
    $$('a[href]', pl).forEach(function (a) { if (lues[cleDe(a.href)]) a.classList.add('lu'); });
  })();
  /* questions déjà réussies lors d'une visite précédente : rappel sous le titre de la section */
  (function () {
    if (!COURS_RE.test(CLE)) return;
    var q = progLire().qcm;
    $$('.comprehension').forEach(function (sec) {
      var n = $$('.qcm', sec).length, ok = 0, score = $('.qcm-score', sec);
      for (var i = 0; i < n; i++) if (q[CLE + '#' + i] === 1) ok++;
      if (ok && score && !score.textContent) score.textContent = L('Déjà réussies dans ce navigateur : ' + ok + ' sur ' + n + '.', 'Already answered correctly in this browser: ' + ok + ' out of ' + n + '.');
    });
  })();
  function progQcm(qs) {
    if (!COURS_RE.test(CLE)) return;
    var p = progLire(), change = false;
    qs.forEach(function (q, i) {
      if (q.classList.contains('repondu')) {
        var k = CLE + '#' + i, v = q.classList.contains('juste') ? 1 : 0;
        if (p.qcm[k] !== 1 && p.qcm[k] !== v) { p.qcm[k] = v; change = true; }
      }
    });
    if (change) progEcrire(p);
  }

  /* ---------- Questions de compréhension ---------- */
  $$('.comprehension').forEach(function (sec) {
    var qs = $$('.qcm', sec), score = $('.qcm-score', sec);
    function maj() {
      var rep = qs.filter(function (q) { return q.classList.contains('repondu'); });
      var ok = rep.filter(function (q) { return q.classList.contains('juste'); }).length;
      var reste = qs.length - rep.length;
      progQcm(qs);
      score.textContent = !rep.length ? '' : EN
        ? ok + ' correct answer' + (ok > 1 ? 's' : '') + ' out of ' + rep.length + (reste ? ' (' + reste + ' left)' : '')
        : ok + ' bonne' + (ok > 1 ? 's' : '') + ' réponse' + (ok > 1 ? 's' : '') + ' sur ' + rep.length + (reste ? ' (' + reste + ' restante' + (reste > 1 ? 's' : '') + ')' : '');
    }
    qs.forEach(function (q) {
      if (q.classList.contains('multi')) {
        /* plusieurs bonnes réponses : on coche les options, puis on valide */
        var justes = q.getAttribute('data-ok').split(',').map(Number);
        $$('.qopt', q).forEach(function (b) {
          b.addEventListener('click', function () {
            if (q.classList.contains('repondu')) return;
            var on = b.getAttribute('aria-pressed') !== 'true';
            b.setAttribute('aria-pressed', String(on));
            b.classList.toggle('choisi', on);
          });
        });
        var v = $('[data-action="qcm-valider"]', q);
        v.addEventListener('click', function () {
          if (q.classList.contains('repondu')) return;
          var choix = $$('.qopt', q).map(function (b, i) { return b.getAttribute('aria-pressed') === 'true' ? i : -1; }).filter(function (i) { return i >= 0; });
          var juste = choix.length === justes.length && choix.every(function (i) { return justes.indexOf(i) >= 0; });
          q.classList.add('repondu', juste ? 'juste' : 'faux');
          $$('.qopt', q).forEach(function (b, i) {
            var bon = justes.indexOf(i) >= 0, pris = choix.indexOf(i) >= 0;
            if (bon) b.classList.add('bon');
            if (pris && !bon) b.classList.add('mauvais');
            if (bon && !pris) b.classList.add('oubli');
            b.setAttribute('aria-disabled', 'true');
          });
          v.hidden = true;
          var ex = $('.qexp', q);
          ex.hidden = false;
          ex.insertAdjacentHTML('afterbegin', '<p class="qverdict">' + (juste ? L('Juste.', 'Correct.') : L('Pas tout à fait : les bonnes réponses sont en vert, les réponses cochées à tort en rouge.', 'Not quite: the correct answers are in green, the wrongly ticked answers in red.')) + '</p>');
          maj();
        });
        return;
      }
      var ok = Number(q.getAttribute('data-ok'));
      $$('.qopt', q).forEach(function (b) {
        b.addEventListener('click', function () {
          if (q.classList.contains('repondu')) return;
          var i = Number(b.getAttribute('data-i'));
          q.classList.add('repondu', i === ok ? 'juste' : 'faux');
          b.classList.add(i === ok ? 'bon' : 'mauvais');
          $$('.qopt', q)[ok].classList.add('bon');
          $$('.qopt', q).forEach(function (x) { x.setAttribute('aria-disabled', 'true'); });
          var ex = $('.qexp', q);
          ex.hidden = false;
          ex.insertAdjacentHTML('afterbegin', '<p class="qverdict">' + (i === ok ? L('Juste.', 'Correct.') : L('Non : la réponse choisie est en rouge, la bonne réponse en vert.', 'No: the chosen answer is in red, the correct answer in green.')) + '</p>');
          maj();
        });
      });
    });
    var rb = $('[data-action="qcm-reset"]', sec);
    if (rb) rb.addEventListener('click', function () {
      qs.forEach(function (q) {
        q.classList.remove('repondu', 'juste', 'faux');
        $$('.qopt', q).forEach(function (x) { x.classList.remove('bon', 'mauvais', 'oubli', 'choisi'); x.removeAttribute('aria-disabled'); if (q.classList.contains('multi')) x.setAttribute('aria-pressed', 'false'); });
        var vb = $('[data-action="qcm-valider"]', q); if (vb) vb.hidden = false;
        var ex = $('.qexp', q); ex.hidden = true; var v = $('.qverdict', ex); if (v) v.remove();
      });
      maj();
    });
  });

  /* ---------- Sommaire : section courante ---------- */
  var links = $$('.sommaire a[href^="#"]');
  if (links.length && 'IntersectionObserver' in window) {
    var map = {};
    links.forEach(function (a) { var el = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))); if (el) map[el.id] = a; });
    var io2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) {
          links.forEach(function (a) { a.classList.remove('actif'); });
          var a = map[e.target.id]; if (a) a.classList.add('actif');
        }
      });
    }, { rootMargin: '-80px 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { io2.observe(document.getElementById(id)); });
  }

  /* ---------- Recherche (Ctrl K) ---------- */
  var fond = null, input = null, list = null, sel = -1, results = [];
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function loadIndex(cb) {
    if (window.RECHERCHE_PAGES) return cb();
    var s = document.createElement('script');
    s.src = ROOT + 'assets/js/recherche-index.js';
    s.onload = cb;
    document.head.appendChild(s);
  }
  function corpus() {
    if (ECO._corpus) return ECO._corpus;
    var c = [];
    (window.RECHERCHE_PAGES || []).forEach(function (p) {
      c.push({ t: (p.n ? p.n + ' ' : '') + p.t, c: p.c, u: ROOT + p.u, x: p.x, e: p.e, nt: norm(p.t + ' ' + (p.e || []).join(' ')), nx: norm(p.x) });
    });
    (window.GLOSSAIRE || []).forEach(function (g) {
      c.push({ t: g.terme, c: L('Glossaire', 'Glossary'), u: ROOT + 'glossaire.html#' + g.id, x: g.texte || '', nt: norm(g.terme + ' ' + (g.en || '') + ' ' + (g.formes || []).join(' ')), nx: norm(g.texte || '') });
    });
    (window.RECHERCHE_EXOS || []).forEach(function (e) {
      c.push({ t: e.t, c: L('Exercice corrigé', 'Worked exercise') + ' · ' + e.n, u: ROOT + e.u, x: e.x, nt: norm(e.t + ' ' + e.th), nx: norm(e.x) });
    });
    var D = window.ECO_DONNEES || {};
    Object.keys(D.generateurs || {}).forEach(function (k) {
      var g = D.generateurs[k];
      c.push({ t: g.titre, c: L('Exercice à seed', 'Seeded exercise'), u: SHARED + 'generateurs/' + k + '.html' + (EN ? '?lang=en' : ''), x: g.notions, nt: norm(g.titre + ' ' + g.notions), nx: norm(g.notions) });
    });
    ECO._corpus = c;
    return c;
  }
  function snippet(x, q) {
    var nx = norm(x), i = nx.indexOf(q);
    if (i < 0) return '';
    var a = Math.max(0, i - 60), b = Math.min(x.length, i + q.length + 90);
    var s = (a > 0 ? '…' : '') + x.slice(a, i) + '\u0000' + x.slice(i, i + q.length) + '\u0001' + x.slice(i + q.length, b) + (b < x.length ? '…' : '');
    return esc(s).replace('\u0000', '<mark>').replace('\u0001', '</mark>');
  }
  function search(q) {
    var nq = norm(q.trim());
    if (nq.length < 2) { list.innerHTML = '<li class="rvide">' + L('Tapez au moins deux lettres : une notion, un test, un nom d’exercice…', 'Type at least two letters: a concept, a test, an exercise name…') + '</li>'; results = []; return; }
    var words = nq.split(/\s+/);
    var scored = [];
    corpus().forEach(function (it) {
      var s = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i];
        var inT = it.nt.indexOf(w) >= 0, inX = it.nx.indexOf(w) >= 0;
        if (!inT && !inX) return;
        s += inT ? 10 : 1;
      }
      if (it.nt.indexOf(nq) >= 0) s += 20;
      if (it.c === L('Glossaire', 'Glossary') && it.nt.indexOf(nq) === 0) s += 15;
      scored.push({ it: it, s: s });
    });
    scored.sort(function (a, b) { return b.s - a.s; });
    results = scored.slice(0, 30).map(function (r) { return r.it; });
    sel = results.length ? 0 : -1;
    if (!results.length) { list.innerHTML = '<li class="rvide">' + L('Aucun résultat.', 'No results.') + '</li>'; return; }
    list.innerHTML = results.map(function (it, i) {
      var sn = snippet(it.x || '', words[0]);
      return '<li><a href="' + it.u + '"' + (i === 0 ? ' class="sel"' : '') + '><div class="rc">' + esc(it.c) + '</div><div class="rt">' + esc(it.t) + '</div>' + (sn ? '<div class="rx">' + sn + '</div>' : '') + '</a></li>';
    }).join('');
  }
  function openSearch() {
    if (!fond) {
      fond = document.createElement('div');
      fond.className = 'rech-fond';
      fond.innerHTML = '<div class="rech" role="dialog" aria-modal="true" aria-label="' + L('Recherche', 'Search') + '"><input type="search" placeholder="' + L('Rechercher une notion, un théorème, un exercice…', 'Search for a concept, a theorem, an exercise…') + '" aria-label="' + L('Rechercher', 'Search') + '"><ol></ol></div>';
      document.body.appendChild(fond);
      input = $('input', fond); list = $('ol', fond);
      fond.addEventListener('click', function (e) { if (e.target === fond) closeSearch(); });
      input.addEventListener('input', function () { search(input.value); });
      input.addEventListener('keydown', function (e) {
        var as = $$('a', list);
        if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
          e.preventDefault();
          if (!as.length) return;
          sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + as.length) % as.length;
          as.forEach(function (a, i) { a.classList.toggle('sel', i === sel); });
          as[sel].scrollIntoView({ block: 'nearest' });
        } else if (e.key === 'Enter' && as[sel]) { location.href = as[sel].href; }
        else if (e.key === 'Escape') closeSearch();
      });
    }
    fond.classList.add('ouvert');
    input.value = '';
    list.innerHTML = '<li class="rvide">Chargement de l’index…</li>';
    loadIndex(function () { search(input.value); });
    setTimeout(function () { input.focus(); }, 20);
  }
  function closeSearch() { if (fond) fond.classList.remove('ouvert'); }
  var ob = $('#ouvrir-recherche');
  if (ob) ob.addEventListener('click', openSearch);
  document.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); openSearch(); }
    else if (e.key === '/' && !/INPUT|TEXTAREA/.test((document.activeElement || {}).tagName || '')) { e.preventDefault(); openSearch(); }
  });
  ECO.openSearch = openSearch;
})();

/* Bascule R / Python des encadrés de code (le choix est retenu d'une page à l'autre) */
(function () {
  'use strict';
  var groupes = document.querySelectorAll('.langages');
  if (!groupes.length) return;
  function lire() { try { return localStorage.getItem('eco-langage') || 'r'; } catch (e) { return 'r'; } }
  function appliquer(lang) {
    document.querySelectorAll('pre.lang-r').forEach(function (el) { el.hidden = lang !== 'r'; });
    document.querySelectorAll('pre.lang-py').forEach(function (el) { el.hidden = lang !== 'py'; });
    document.querySelectorAll('.lab-r').forEach(function (el) { el.hidden = lang !== 'r'; });
    document.querySelectorAll('.lab-py').forEach(function (el) { el.hidden = lang !== 'py'; });
    document.querySelectorAll('.langages button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === lang)); });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('.langages button') : null;
    if (!b) return;
    var lang = b.getAttribute('data-lang');
    try { localStorage.setItem('eco-langage', lang); } catch (err) { /* navigation privée */ }
    appliquer(lang);
  });
  appliquer(lire());
})();

/* ---------- Formules en ligne trop larges (téléphone) ----------
   Une formule en ligne sans coupure possible et plus large que sa colonne passe sur une ligne à part,
   qui défile horizontalement ; la ponctuation qui la suit (span.colle) reste avec elle. */
(function () {
  'use strict';
  function verifier(racine) {
    var els = (racine || document).querySelectorAll('.prose .katex');
    for (var i = 0; i < els.length; i++) {
      var k = els[i];
      if (k.closest('.katex-display, .tableau, .trop-large, figure, .figure-bloc')) continue;
      var bloc = k.closest('.colle') || k;
      var col = bloc.parentElement;
      while (col && getComputedStyle(col).display.indexOf('inline') === 0) col = col.parentElement;
      if (!col) continue;
      var cr = col.getBoundingClientRect();
      if (!cr.width) continue;
      var bases = k.querySelectorAll('.katex-html > .base'), deborde = false;
      for (var j = 0; j < bases.length && !deborde; j++) {
        var br = bases[j].getBoundingClientRect();
        if (br.width && (br.right > cr.right + 1 || br.width > cr.width)) deborde = true;
      }
      if (deborde) bloc.classList.add('trop-large');
    }
  }
  function lancer() { verifier(document); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', lancer); else lancer();
  window.addEventListener('load', lancer);
  var t = null;
  window.addEventListener('resize', function () {
    clearTimeout(t);
    t = setTimeout(function () {
      var tl = document.querySelectorAll('.trop-large');
      for (var i = 0; i < tl.length; i++) tl[i].classList.remove('trop-large');
      lancer();
    }, 200);
  });
  document.addEventListener('toggle', function (e) { if (e.target && e.target.open) verifier(e.target); }, true);
})();
