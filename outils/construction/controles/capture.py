"""Capture d'écran d'une page du site, ou d'un de ses éléments, servie localement.
Usage : python3 capture.py <page.html> [sélecteur CSS] [--largeur=1300] [--sortie=capture.png]
Exemple : python3 capture.py data-mining/4-4-1-les-donnees-du-decathlon-et-le-choix-du-nombre-dax.html \\
          '.figure-int[data-figure="acp-eboulis"]' --sortie=eboulis.png"""
import sys

from commun import playwright, serveur

args = [a for a in sys.argv[1:] if not a.startswith('--')]
opts = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--') and '=' in a)
if not args:
    print(__doc__)
    sys.exit(2)
page, selecteur = args[0], (args[1] if len(args) > 1 else None)
largeur, sortie = int(opts.get('largeur', 1300)), opts.get('sortie', 'capture.png')
erreurs = []
with serveur() as base, playwright()() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': largeur, 'height': 1000})
    pg.on('pageerror', lambda e: erreurs.append(str(e)))
    pg.goto(base + page)
    pg.wait_for_timeout(1500)
    if selecteur:
        el = pg.locator(selecteur).first
        el.scroll_into_view_if_needed()
        pg.wait_for_timeout(300)
        el.screenshot(path=sortie)
    else:
        pg.screenshot(path=sortie, full_page=True)
    b.close()
print('capture écrite :', sortie)
if erreurs:
    print('erreurs JavaScript :', erreurs)
