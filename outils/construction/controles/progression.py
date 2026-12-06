"""Adresses changées par une restructuration du cours (renommages/urls-*.json) :
- la progression enregistrée dans un navigateur (localStorage, clef eco-progression) sous d'anciennes
  adresses est reportée sur les adresses actuelles des mêmes pages (site.js) ;
- une ancienne adresse ouverte directement aboutit, par la page 404 (comme sur GitHub Pages), à l'adresse
  actuelle de la page.
Les adresses contrôlées sont, dans chaque table, celles que DATA.renommages (assets/js/donnees.js) relie à une
page actuelle.
Usage : python3 progression.py"""
import glob
import json
import os
import sys
from urllib.parse import urlparse

from commun import CONSTRUCTION, SITE, OK, PROBLEMES, impossible, playwright, serveur

tables = sorted(glob.glob(os.path.join(CONSTRUCTION, 'renommages', 'urls-*.json')))
if not tables:
    impossible('aucune table renommages/urls-*.json')
versions = [os.path.basename(t)[5:-5] for t in tables]


def existe(adresse):
    return os.path.isfile(os.path.join(SITE, adresse.split('#')[0]))


def renommages():
    """Table DATA.renommages de assets/js/donnees.js : ancienne adresse -> adresse actuelle (pages renommées
    seulement ; une adresse d'une table qui n'a jamais été une page n'y figure pas)."""
    s = open(os.path.join(SITE, 'assets', 'js', 'donnees.js'), encoding='utf-8').read()
    i = s.index('{', s.index('"renommages":'))
    n = 0
    for k in range(i, len(s)):
        n += {'{': 1, '}': -1}.get(s[k], 0)
        if n == 0:
            return json.loads(s[i:k + 1])
    return {}


ACTUELLES = renommages()


problemes = []
anciennes_toutes = []
with serveur() as base, playwright()() as p:
    b = p.chromium.launch()
    for i, t in enumerate(tables):
        anciennes = sorted({a.split('#')[0] for a in json.load(open(t, encoding='utf-8')).values()
                            if a.split('#')[0] in ACTUELLES and not existe(a)})
        if not anciennes:
            continue
        echantillon = anciennes[:: max(1, len(anciennes) // 12)][:12]
        anciennes_toutes += echantillon[:3]
        rv = versions[i - 1] if i else ''
        pg = b.new_context().new_page()
        pg.goto(base + 'index.html')
        pg.wait_for_timeout(300)
        etat = {'pages': {a: 1 for a in echantillon}, 'qcm': {}}
        if rv:
            etat['rv'] = rv
        pg.evaluate("o => localStorage.setItem('eco-progression', JSON.stringify(o))", etat)
        pg.goto(base + 'index.html')
        pg.wait_for_timeout(500)
        r = json.loads(pg.evaluate("localStorage.getItem('eco-progression')"))
        apres = set(r.get('pages', {}))
        attendues = {ACTUELLES[a] for a in echantillon}
        fausses = sorted(apres ^ attendues)
        print('table %s : %d ancienne(s) adresse(s) → %d page(s), %d écart(s), marque %s'
              % (versions[i], len(echantillon), len(apres), len(fausses), r.get('rv')))
        problemes += ['progression %s : %s' % (versions[i], a) for a in fausses]
        if r.get('rv') != versions[-1]:
            problemes.append('progression %s : marque %s au lieu de %s' % (versions[i], r.get('rv'), versions[-1]))
        pg.context.close()
    b.close()

with serveur(github=True) as base, playwright()() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    for a in dict.fromkeys(anciennes_toutes):
        pg.goto(base + a)
        pg.wait_for_timeout(1500)
        chemin = urlparse(pg.url).path
        arrivee = chemin[len('/econometrie/'):] if chemin.startswith('/econometrie/') else chemin.lstrip('/')
        ok = arrivee == ACTUELLES[a]
        print('404 %s → %s %s' % (a, arrivee, 'OK' if ok else 'ÉCHEC'))
        if not ok:
            problemes.append('404 : %s → %s' % (a, arrivee))
    b.close()

for x in problemes[:30]:
    print('  ', x)
sys.exit(PROBLEMES if problemes else OK)
