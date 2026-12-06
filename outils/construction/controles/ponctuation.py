"""Ponctuation : après une formule en ligne, une virgule, un point, un point-virgule, deux-points, une parenthèse
fermante… ne commence jamais une ligne ; une parenthèse ouvrante ne reste jamais seule en fin de ligne avant
une formule. Les corrigés et démonstrations repliés sont ouverts avant la mesure.
Usage : python3 ponctuation.py [--fr] [--largeurs=390,1300] [page.html …]
Sans page, toutes les pages des cours (français et anglais) sont contrôlées."""
import sys

from commun import OK, PROBLEMES, pages_cours, playwright, serveur

JS = r"""
() => {
  const out = [];
  const prose = document.querySelector('article') || document.body;
  const w = document.createTreeWalker(prose, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    const t = n.nodeValue;
    const m = t.match(/^[  ⁠]*[,.;:!?)\]»%]/);
    if (!m) continue;
    if (n.parentElement.closest('.katex, pre, code, script, style, .katex-display')) continue;
    // élément précédent dans l'ordre du document
    let prev = n.previousSibling, par = n.parentElement;
    while (!prev && par && par !== prose) { prev = par.previousSibling; par = par.parentElement; }
    if (!prev || prev.nodeType !== 1) continue;
    const kx = prev.matches('.katex, .colle, .math-tasse') ? prev : prev.querySelector && prev.querySelector('.katex:last-of-type');
    if (!kx) continue;
    const r = document.createRange();
    const i = m[0].length - 1;
    r.setStart(n, i); r.setEnd(n, i + 1);
    const pr = r.getBoundingClientRect();
    if (!pr.width && !pr.height) continue;
    const rects = Array.from(prev.getClientRects());
    if (!rects.length) continue;
    const last = rects[rects.length - 1];
    if (pr.left < last.right - 2 && pr.top > last.top + 4) {
      const ctx = (prev.textContent || '').slice(-30) + '|' + t.slice(0, 20);
      out.push(ctx.replace(/\s+/g, ' '));
    }
  }
  const w2 = document.createTreeWalker(prose, NodeFilter.SHOW_TEXT);
  while ((n = w2.nextNode())) {
    const t = n.nodeValue;
    if (!/[(\[]$/.test(t)) continue;
    if (n.parentElement.closest('.katex, pre, code, script, style')) continue;
    let nx = n.nextSibling;
    if (!nx || nx.nodeType !== 1 || !nx.matches('.katex, .colle, .math-tasse')) continue;
    const r = document.createRange(); r.setStart(n, t.length - 1); r.setEnd(n, t.length);
    const pr = r.getBoundingClientRect();
    const fr = nx.getClientRects()[0];
    if (fr && fr.top > pr.bottom - 2) out.push('OUVRANT ' + t.slice(-25).replace(/\s+/g, ' ') + '|' + (nx.textContent || '').slice(0, 20));
  }
  return out;
}
"""
largeurs = [390]
pages = []
for a in sys.argv[1:]:
    if a.startswith('--largeurs='):
        largeurs = [int(x) for x in a.split('=', 1)[1].split(',')]
    elif not a.startswith('--'):
        pages.append(a)
if not pages:
    pages = pages_cours(anglais='--fr' not in sys.argv)
total = 0
with serveur() as base, playwright()() as p:
    b = p.chromium.launch()
    for w in largeurs:
        pg = b.new_page(viewport={'width': w, 'height': 900})
        for u in pages:
            pg.goto(base + u)
            pg.wait_for_timeout(300)
            pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
            pg.wait_for_timeout(200)
            r = pg.evaluate(JS)
            if r:
                total += len(r)
                print('  %s (%d px) : %d cas' % (u, w, len(r)), flush=True)
                for x in r[:4]:
                    print('      ', x)
        pg.close()
    b.close()
print(len(pages), 'pages,', len(largeurs), 'largeur(s) :', total, 'cas')
sys.exit(PROBLEMES if total else OK)
