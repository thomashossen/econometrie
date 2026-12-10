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
  /* impression : les navigateurs fondés sur Chromium (version 131 et suivantes) écrivent la mention de droits dans la
     marge de chaque page (@page, site.css) ; les autres l'impriment une fois, à la fin */
  (function () { var m = /Chrom(?:e|ium)\/(\d+)/.exec(navigator.userAgent); if (m && Number(m[1]) >= 131) document.documentElement.classList.add('marges-page'); })();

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

  /* ---------- Progression enregistrée dans le navigateur ----------
     Rien ne quitte le navigateur : la progression est gardée dans localStorage, sous la clef eco-progression,
     commune aux versions française et anglaise (même adresse relative des pages) :
     pages {page: date de lecture}, qcm {page#rang: 1 si la dernière réponse était juste, 0 sinon},
     derniere {u: page, y: position de lecture entre 0 et 1, t: date}. La page Révisions garde ses cases dans eco-rev. */
  var PROG = 'eco-progression', REV = 'eco-rev';
  function progLire() {
    try { var p = JSON.parse(localStorage.getItem(PROG) || '{}'); p.pages = p.pages || {}; p.qcm = p.qcm || {}; return p; }
    catch (e) { return { pages: {}, qcm: {} }; }
  }
  function progEcrire(p) { try { localStorage.setItem(PROG, JSON.stringify(p)); return true; } catch (e) { return false; } }
  function revLire() { try { return JSON.parse(localStorage.getItem(REV) || '{}'); } catch (e) { return {}; } }
  function cleDe(url) {
    var segs = String(url).split('#')[0].split('?')[0].split('/').filter(Boolean);
    return segs.length >= 2 ? decodeURIComponent(segs.slice(-2).join('/')) : '';
  }
  var COURS_RE = /^(econometrie|data-mining|econometrie-appliquee|intelligence-artificielle)\//;
  var CLE = cleDe(location.pathname);
  function cleQ(q, i) { return q.getAttribute('data-src') || CLE + '#' + i; }
  /* sauvegarde dans un fichier, reprise d'un fichier (fusion), remise à zéro */
  function progExporter() {
    var d = new Date(), j = d.toISOString().slice(0, 10);
    var blob = new Blob([JSON.stringify({ site: 'analyse-de-donnees', version: 1, exporte: d.toISOString(), progression: progLire(), revisions: revLire() }, null, 1)], { type: 'application/json' });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = 'progression-analyse-de-donnees-' + j + '.json';
    document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  }
  function progImporter(texte) {
    var o = JSON.parse(texte);
    var im = o && o.progression;
    if (!im || typeof im !== 'object' || (im.pages && typeof im.pages !== 'object') || (im.qcm && typeof im.qcm !== 'object')) throw new Error('format');
    var p = progLire();
    Object.keys(im.pages || {}).forEach(function (k) { if (COURS_RE.test(k)) p.pages[k] = Math.max(p.pages[k] || 0, Number(im.pages[k]) || 1); });
    Object.keys(im.qcm || {}).forEach(function (k) { if (COURS_RE.test(k)) { var v = im.qcm[k] === 1 ? 1 : 0; p.qcm[k] = (p.qcm[k] === 1 || v === 1) ? 1 : 0; } });
    if (im.derniere && im.derniere.u && (!p.derniere || (im.derniere.t || 0) > (p.derniere.t || 0))) p.derniere = im.derniere;
    progEcrire(p);
    if (o.revisions && typeof o.revisions === 'object') {
      var r = revLire();
      Object.keys(o.revisions).forEach(function (e) {
        var x = o.revisions[e]; if (!x || typeof x !== 'object') return;
        r[e] = r[e] || {}; Object.keys(x).forEach(function (s) { if (x[s]) r[e][s] = true; });
      });
      try { localStorage.setItem(REV, JSON.stringify(r)); } catch (e) { /* stockage indisponible */ }
    }
    return p;
  }
  function progEffacer() { try { localStorage.removeItem(PROG); localStorage.removeItem(REV); } catch (e) { /* stockage indisponible */ } }
  function progBilan(p) {
    var ok = 0, revoir = 0;
    Object.keys(p.qcm).forEach(function (k) { if (p.qcm[k] === 1) ok++; else revoir++; });
    return { lues: Object.keys(p.pages).length, ok: ok, revoir: revoir };
  }
  ECO.prog = { lire: progLire, ecrire: progEcrire, cle: cleDe, exporter: progExporter, importer: progImporter, effacer: progEffacer, bilan: progBilan };
  /* pages renommées par une restructuration du cours (renommages, donnees.js) : la progression enregistrée sous
     une ancienne adresse passe à la nouvelle ; chaque restructuration est appliquée une fois, dans l'ordre */
  (function () {
    var D = window.ECO_DONNEES || {}, V = D.renommages_versions || [];
    if (!V.length) return;
    var p = progLire(), rv = p.rv || '';
    /* tables postérieures à la dernière migration : chacune va de l'adresse qu'avait une page à son adresse
       actuelle ; une adresse est convertie une seule fois, par la première table qui la connaît (une adresse
       actuelle, comme chapitre-6.html, peut être l'ancienne adresse d'une autre page dans une table suivante) */
    var T = V.filter(function (x) { return !(rv && x[0] <= rv); });
    if (!T.length) return;
    var neuf = function (k) {
      for (var i = 0; i < T.length; i++) { var R = T[i][1] || {}; if (R[k]) return R[k]; }
      return k;
    };
    var pages = {}, qcm = {};
    Object.keys(p.pages).forEach(function (k) { pages[neuf(k)] = Math.max(pages[neuf(k)] || 0, p.pages[k]); });
    Object.keys(p.qcm).forEach(function (k) { var i = k.indexOf('#'); qcm[neuf(k.slice(0, i)) + k.slice(i)] = p.qcm[k]; });
    p.pages = pages; p.qcm = qcm;
    if (p.derniere && p.derniere.u) p.derniere.u = neuf(p.derniere.u);
    p.rv = T[T.length - 1][0];
    progEcrire(p);
  })();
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
    /* dernière page ouverte et position de lecture, pour « Reprendre la lecture » (page d'accueil) */
    function position() { var h = document.documentElement.scrollHeight - innerHeight; return h > 0 ? Math.min(1, Math.max(0, scrollY / h)) : 0; }
    function noter() { var p = progLire(); p.derniere = { u: CLE, y: Math.round(position() * 1000) / 1000, t: Date.now() }; progEcrire(p); }
    noter();
    var attente = null;
    addEventListener('scroll', function () { clearTimeout(attente); attente = setTimeout(noter, 800); }, { passive: true });
    addEventListener('pagehide', noter);
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') noter(); });
    /* arrivée par « Reprendre la lecture » : retour à la position notée */
    if (/[?&]reprendre=([\d.]+)/.test(location.search)) {
      var y = Number(/[?&]reprendre=([\d.]+)/.exec(location.search)[1]);
      var aller = function () { var h = document.documentElement.scrollHeight - innerHeight; if (h > 0) scrollTo(0, y * h); };
      if (document.readyState === 'complete') setTimeout(aller, 50); else addEventListener('load', function () { setTimeout(aller, 50); });
    }
  })();
  /* plan du cours : une coche devant les pages lues */
  (function () {
    var pl = $('#plan'); if (!pl) return;
    var lues = progLire().pages;
    $$('a[href]', pl).forEach(function (a) { if (lues[cleDe(a.href)]) a.classList.add('lu'); });
  })();
  /* interrogation de chapitre : dix questions tirées au hasard, ou les questions à revoir (?revoir=1) */
  (function () {
    if (!document.body.classList.contains('page-interro')) return;
    var sec = $('#comprehension'); if (!sec) return;
    var qs = $$('.qcm', sec), revoir = /[?&]revoir=1/.test(location.search), P = progLire().qcm;
    var garder;
    if (revoir) garder = qs.filter(function (q) { return P[q.getAttribute('data-src')] === 0; });
    else {
      var melange = qs.slice();
      for (var i = melange.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = melange[i]; melange[i] = melange[j]; melange[j] = t; }
      garder = melange.slice(0, 10);
    }
    qs.forEach(function (q) { if (garder.indexOf(q) < 0) q.remove(); });
    garder = $$('.qcm', sec);
    garder.forEach(function (q, i) { var n = $('.qn', q); if (n) n.textContent = i + 1; });
    var total = qs.length, k = garder.length, meta = $('#interro-meta');
    if (meta) meta.textContent = revoir
      ? (k ? L(k + (k > 1 ? ' questions à revoir : ' : ' question à revoir : ') + (k > 1 ? 'celles' : 'celle') + ' dont la dernière réponse était fausse.', k + (k > 1 ? ' questions to review: those' : ' question to review: the one') + ' whose last answer was wrong.')
        : L('Aucune question à revoir dans ce chapitre : toutes les dernières réponses sont justes.', 'No question to review in this chapter: all the last answers are correct.'))
      : (k < total ? L(k + ' questions tirées au hasard parmi les ' + total + ' du chapitre.', k + ' questions drawn at random from the ' + total + ' in the chapter.')
        : L('Les ' + total + ' questions du chapitre.', 'The ' + total + ' questions of the chapter.'));
    $$('[data-action="revoir"]').forEach(function (a) { a.hidden = revoir; });
    $$('[data-action="nouveau-tirage"]').forEach(function (b) {
      if (revoir) b.textContent = L('Dix questions au hasard', 'Ten random questions');
      b.addEventListener('click', function () { location.href = location.pathname; });
    });
    var fin = $('.interro-fin'); if (fin && !k) fin.hidden = true;
    var res = $('#interro-resultat'), sc = $('.qcm-score', sec);
    sec.addEventListener('click', function () {
      setTimeout(function () {
        var rep = $$('.qcm.repondu', sec).length, ok = $$('.qcm.juste', sec).length;
        if (res) res.textContent = rep < k ? (sc ? sc.textContent : '') : L('Résultat : ' + ok + ' sur ' + k + '.', 'Score: ' + ok + ' out of ' + k + '.');
        if (res) res.classList.toggle('complet', rep === k);
      }, 30);
    });
  })();
  /* questions déjà réussies lors d'une visite précédente : rappel sous le titre de la section */
  (function () {
    if (!COURS_RE.test(CLE)) return;
    var q = progLire().qcm;
    $$('.comprehension').forEach(function (sec) {
      var l = $$('.qcm', sec), ok = 0, score = $('.qcm-score', sec);
      l.forEach(function (x, i) { if (q[cleQ(x, i)] === 1) ok++; });
      if (ok && score && !score.textContent) score.textContent = L('Déjà réussies dans ce navigateur : ' + ok + ' sur ' + l.length + '.', 'Already answered correctly in this browser: ' + ok + ' out of ' + l.length + '.');
    });
  })();
  /* dernière réponse donnée à chaque question : 1 si juste, 0 si fausse (questions à revoir) */
  function progQcm(qs) {
    if (!COURS_RE.test(CLE)) return;
    var p = progLire(), change = false;
    qs.forEach(function (q, i) {
      if (q.classList.contains('repondu') && !q.hasAttribute('data-note')) {
        q.setAttribute('data-note', '1');
        p.qcm[cleQ(q, i)] = q.classList.contains('juste') ? 1 : 0; change = true;
      }
    });
    if (change) progEcrire(p);
  }
  /* page d'accueil : reprendre la lecture, bilan, sauvegarde et remise à zéro de la progression */
  (function () {
    var rep = $('#accueil-reprendre'), box = $('#accueil-progression');
    if (!rep && !box) return;
    var D = window.ECO_DONNEES || {}, pages = D.pages || [], info = {};
    pages.forEach(function (x, i) { info[x.u] = x; x.i = i; });
    function titreDe(x) { return esc(String(x.t).replace(/\$([^$]*)\$/g, '$1')); }
    function suivante(x, lues) {
      for (var i = x.i + 1; i < pages.length; i++) if (pages[i].c === x.c && !lues[pages[i].u]) return pages[i];
      return null;
    }
    function draw() {
      var p = progLire(), b = progBilan(p);
      /* reprendre : la dernière page ouverte, à la position notée ; si elle est lue, la page suivante non lue du cours */
      if (rep) {
        var d = p.derniere, x = d && info[d.u], cible = null, href = '';
        if (!x) {
          var der = Object.keys(p.pages).filter(function (u) { return info[u]; }).sort(function (a, c) { return p.pages[c] - p.pages[a]; })[0];
          if (der) { x = info[der]; d = { u: der, y: 1 }; }
        }
        if (x) {
          if (p.pages[x.u] && (d.y || 0) > 0.85) { cible = suivante(x, p.pages); href = cible ? cible.u : ''; }
          else { cible = x; href = x.u + (d.y > 0.02 ? '?reprendre=' + d.y : ''); }
        }
        if (cible) {
          rep.innerHTML = '<a class="ah-reprendre" href="' + ROOT + href + '"><span class="ar-lib">' + L('Reprendre la lecture', 'Continue reading') + '</span>' +
            '<span class="ar-titre">' + esc(cible.n) + ' · ' + titreDe(cible) + '</span><span class="ar-cours">' + esc((D.cours || {})[cible.c] || '') + '</span></a>';
          rep.hidden = false;
        } else rep.hidden = true;
      }
      if (!box) return;
      var vide = !b.lues && !b.ok && !b.revoir;
      box.innerHTML = (vide
        ? '<p class="ap-vide">' + L('Aucune progression enregistrée dans ce navigateur pour l’instant : elle commence avec la lecture d’une première page. Une sauvegarde faite sur un autre appareil peut être importée ici.', 'No progress saved in this browser yet: it starts when you read a first page. A backup made on another device can be imported here.') + '</p>'
        : '<div class="ap-chiffres">' +
          '<a href="' + ROOT + 'progression.html"><strong>' + b.lues + '</strong><span>' + L(b.lues > 1 ? 'pages lues' : 'page lue', b.lues > 1 ? 'pages read' : 'page read') + '</span></a>' +
          '<a href="' + ROOT + 'progression.html"><strong>' + b.ok + '</strong><span>' + L(b.ok > 1 ? 'questions réussies' : 'question réussie', b.ok > 1 ? 'questions answered correctly' : 'question answered correctly') + '</span></a>' +
          '<a href="' + ROOT + 'progression.html#a-revoir"><strong>' + b.revoir + '</strong><span>' + L(b.revoir > 1 ? 'questions à revoir' : 'question à revoir', b.revoir > 1 ? 'questions to review' : 'question to review') + '</span></a></div>') +
        '<div class="ap-actions">' +
        (vide ? '' : '<a class="bouton" href="' + ROOT + 'progression.html">' + L('Voir le détail', 'See the details') + '</a>') +
        (vide ? '' : '<button type="button" class="ap-bouton" data-ap="exporter">' + L('Exporter', 'Export') + '</button>') +
        '<button type="button" class="ap-bouton" data-ap="importer">' + L('Importer', 'Import') + '</button>' +
        (vide ? '' : '<button type="button" class="ap-bouton ap-danger" data-ap="effacer">' + L('Réinitialiser', 'Reset') + '</button>') +
        '<input type="file" accept=".json,application/json" hidden></div>' +
        '<p class="ap-message" aria-live="polite"></p>' +
        '<p class="ap-note">' + L('La progression reste dans ce navigateur. Pour la retrouver sur un autre appareil, exportez-la dans un fichier, puis importez ce fichier sur l’autre appareil.', 'Your progress stays in this browser. To use it on another device, export it to a file, then import that file on the other device.') + '</p>';
    }
    function message(t) { var m = $('.ap-message', box); if (m) m.textContent = t; }
    draw();
    if (!box) return;
    var arme = false;
    box.addEventListener('click', function (e) {
      var a = e.target.closest('[data-ap]'); if (!a) return;
      var k = a.getAttribute('data-ap');
      if (k === 'exporter') { progExporter(); message(L('Fichier de sauvegarde enregistré.', 'Backup file saved.')); }
      else if (k === 'importer') { $('input[type=file]', box).click(); }
      else if (k === 'effacer') {
        if (!arme) { arme = true; a.textContent = L('Confirmer : tout effacer', 'Confirm: erase everything'); message(L('La réinitialisation efface les pages lues, les réponses aux questions et les cases cochées de la page Révisions.', 'Resetting erases the pages read, the answers to the questions and the boxes ticked on the Revision page.')); return; }
        progEffacer(); arme = false; draw(); message(L('Progression réinitialisée.', 'Progress reset.'));
      }
    });
    box.addEventListener('change', function (e) {
      var f = e.target.files && e.target.files[0]; if (!f) return;
      var r = new FileReader();
      r.onload = function () {
        try { progImporter(String(r.result)); draw(); var b = progBilan(progLire()); message(L('Progression importée : ' + b.lues + (b.lues > 1 ? ' pages lues, ' : ' page lue, ') + b.ok + (b.ok > 1 ? ' questions réussies.' : ' question réussie.'), 'Progress imported: ' + b.lues + (b.lues > 1 ? ' pages read, ' : ' page read, ') + b.ok + (b.ok > 1 ? ' questions answered correctly.' : ' question answered correctly.'))); }
        catch (err) { message(L('Ce fichier n’est pas une sauvegarde de progression de ce site.', 'This file is not a progress backup from this site.')); }
      };
      r.readAsText(f);
    });
  })();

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

/* ---------- Glossaire : barre des lettres ----------
   La barre (nav.glossaire-lettres, pages_common.py) reste sous l'en-tête pendant le défilement (site.css) :
   on mesure l'en-tête et la barre pour placer la barre et les ancres, on met en évidence la lettre de la
   partie affichée et, quand on filtre, on masque les lettres sans terme. */
(function () {
  'use strict';
  function init() {
    var nav = document.querySelector('.glossaire-lettres');
    if (!nav) return;
    var racine = document.documentElement, barre = document.querySelector('.barre');
    racine.classList.add('page-glossaire');
    var liens = {}, as = nav.querySelectorAll('a'), i;
    for (i = 0; i < as.length; i++) liens[as[i].getAttribute('href').slice(1)] = as[i];
    var titres = [].slice.call(document.querySelectorAll('.glossaire h2[id^="lettre-"]'));
    function hauteurBarre() { return barre ? barre.getBoundingClientRect().height : 0; }
    function mesurer() {
      racine.style.setProperty('--barre-h', hauteurBarre() + 'px');
      racine.style.setProperty('--lettres-h', nav.getBoundingClientRect().height + 'px');
    }
    function courante() {
      var limite = hauteurBarre() + nav.getBoundingClientRect().height + 16, actif = null;
      for (var j = 0; j < titres.length; j++) {
        if (titres[j].style.display === 'none') continue;
        if (titres[j].getBoundingClientRect().top <= limite) actif = titres[j].id; else break;
      }
      for (var k in liens) liens[k].classList.toggle('actif', k === actif);
    }
    var prevu = false;
    function planifier() {
      if (prevu) return;
      prevu = true;
      requestAnimationFrame(function () { prevu = false; courante(); });
    }
    mesurer();
    courante();
    window.addEventListener('resize', function () { mesurer(); planifier(); });
    window.addEventListener('load', function () { mesurer(); courante(); });
    window.addEventListener('scroll', planifier, { passive: true });
    var champ = document.getElementById('filtre-glossaire');
    if (champ) champ.addEventListener('input', function () {
      titres.forEach(function (h) {
        var el = h.nextElementSibling, visible = false;
        while (el && el.tagName !== 'H2') {
          if (el.classList.contains('gterme') && el.style.display !== 'none') { visible = true; break; }
          el = el.nextElementSibling;
        }
        h.style.display = visible ? '' : 'none';
        if (liens[h.id]) liens[h.id].classList.toggle('vide', !visible);
      });
      planifier();
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* ---------- Codes longs dans le texte ----------
   Une adresse ou un identifiant long en police de code (sans espace, 20 caractères ou plus) peut se couper
   n'importe où (code.long, site.css) : sinon, le navigateur le renvoie entier à la ligne suivante et étire
   les espaces de la ligne justifiée qu'il quitte, ce qui se voit surtout sur téléphone. */
(function () {
  'use strict';
  function marquer() {
    var els = document.querySelectorAll('.prose p code, .prose li code');
    for (var i = 0; i < els.length; i++) {
      var t = els[i].textContent;
      if (t.length >= 20 && !/\s/.test(t)) els[i].classList.add('long');
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', marquer); else marquer();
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
