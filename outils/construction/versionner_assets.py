"""Ajoute à chaque feuille de style et à chaque script local une empreinte de son contenu
(« site.css?v=1a2b3c4d ») dans toutes les pages HTML du site : après une mise à jour, le navigateur
recharge les fichiers modifiés au lieu de garder l'ancienne version en cache.
Usage : python3 versionner_assets.py [dossier du site]"""
import hashlib
import os
import re
import sys

from config import OUT

RACINE = sys.argv[1] if len(sys.argv) > 1 else OUT
RX = re.compile(r'((?:href|src)=")([^":?#]+\.(?:css|js))(?:\?v=[0-9a-f]+)?(")')
EMPREINTES = {}


def empreinte(chemin):
    if chemin not in EMPREINTES:
        try:
            EMPREINTES[chemin] = hashlib.sha1(open(chemin, 'rb').read()).hexdigest()[:8]
        except OSError:
            EMPREINTES[chemin] = None
    return EMPREINTES[chemin]


n = 0
for dossier, _sous, fichiers in os.walk(RACINE):
    if '/outils/' in dossier + '/' or '/.git' in dossier:
        continue
    for f in fichiers:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dossier, f)
        s = open(p, encoding='utf-8').read()

        def remp(m):
            cible = os.path.normpath(os.path.join(dossier, m.group(2)))
            h = empreinte(cible)
            return m.group(1) + m.group(2) + ('?v=' + h if h else '') + m.group(3)
        t = RX.sub(remp, s)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            n += 1
print('empreintes des fichiers CSS et JS : %d pages mises à jour' % n)
