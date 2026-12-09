"""Liens internes : chaque lien d'une page du site (hors générateurs et outils) mène à un fichier existant,
et chaque ancre (#…) à un identifiant de la page visée.
Usage : python3 liens.py"""
import glob
import os
import re
import sys
from urllib.parse import unquote, urlparse

from commun import SITE, OK, PROBLEMES

pages = [f for f in glob.glob(os.path.join(SITE, '**', '*.html'), recursive=True)
         if os.sep + 'generateurs' + os.sep not in f and os.sep + 'outils' + os.sep not in f]
_ids = {}


def ids(f):
    if f not in _ids:
        _ids[f] = set(re.findall(r'id="([^"]+)"', open(f, encoding='utf-8').read()))
    return _ids[f]


casses = []
for f in pages:
    # Seuls les attributs des vraies balises comptent : un exemple de code (&lt;a href="..."&gt;) n'est pas un lien
    for h in re.findall(r'<[^<>]*\shref="([^"]+)"', open(f, encoding='utf-8').read()):
        if h.startswith(('http', 'mailto:', 'javascript:', 'data:')):
            continue
        if h.startswith('#'):
            if len(h) > 1 and h[1:] not in ids(f):
                casses.append((f, h))
            continue
        u = urlparse(h)
        cible = os.path.normpath(os.path.join(os.path.dirname(f), unquote(u.path)))
        if os.path.isdir(cible):
            cible = os.path.join(cible, 'index.html')
        if not os.path.exists(cible):
            casses.append((f, h))
        elif u.fragment and cible.endswith('.html') and u.fragment not in ids(cible):
            casses.append((f, h))

print(len(pages), 'pages,', len(casses), 'liens cassés')
for f, h in casses[:40]:
    print('  ', os.path.relpath(f, SITE), '→', h)
sys.exit(PROBLEMES if casses else OK)
