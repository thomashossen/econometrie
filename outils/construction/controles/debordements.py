"""Téléphone : aucune page des cours ne doit déborder horizontalement à 390 pixels de large (un élément qui
dépasse est admis s'il est dans un bloc qui défile lui-même, comme une formule large ou un code).
Usage : python3 debordements.py [--fr] [largeur]"""
import sys

from commun import OK, PROBLEMES, pages_cours, playwright, serveur

JS = '''() => {
  const W = document.documentElement.clientWidth, out = [];
  document.querySelectorAll('article *').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.right > W + 2 && r.width > 0) {
      let a = e.parentElement, ok = false;
      while (a && a.tagName !== 'ARTICLE') {
        const s = getComputedStyle(a);
        if (['auto', 'scroll', 'hidden'].includes(s.overflowX) && a.getBoundingClientRect().right <= W + 2) { ok = true; break; }
        a = a.parentElement;
      }
      if (!ok) out.push(e.tagName + '.' + (typeof e.className === 'string' ? e.className : '') + ' ' + Math.round(r.right));
    }
  });
  return {sw: document.documentElement.scrollWidth, W: W, out: out.slice(0, 3), n: out.length};
}'''
args = [a for a in sys.argv[1:] if not a.startswith('--')]
largeur = int(args[0]) if args else 390
pages = pages_cours(anglais='--fr' not in sys.argv)
res = []
with serveur() as base, playwright()() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': largeur, 'height': 800})
    for u in pages:
        pg.goto(base + u)
        pg.wait_for_timeout(150)
        r = pg.evaluate(JS)
        if r['n'] or r['sw'] > r['W'] + 2:
            res.append((u, r['sw'], r['n'], r['out']))
    b.close()
print(len(pages), 'pages testées à', largeur, 'px ;', len(res), 'avec débordement')
for x in res[:40]:
    print('  ', x)
sys.exit(PROBLEMES if res else OK)
