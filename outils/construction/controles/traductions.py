"""Version anglaise : traductions manquantes.
- textes des figures et des entraînements (assets/js/figures.js et flash.js) sans entrée dans i18n/en/js.dico
  (i18n/js_en.py --manquants, sur des copies) : seuls « en » et « r2-nuage » (identifiants) sont admis ;
- après une construction française (dossier work/) : unités du cours et données sans traduction
  (i18n/extraire.py, i18n/extraire_donnees.py, i18n/verifier.py) ;
- après une construction anglaise (dossier work_en/) : unités non traduites des pages affichées.
Usage : python3 traductions.py"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from commun import CONSTRUCTION, SITE, WORK, OK, PROBLEMES

ADMIS_JS = {'en', 'r2-nuage'}
problemes = []


def lancer(*args):
    r = subprocess.run([sys.executable] + list(args), cwd=CONSTRUCTION, capture_output=True, text=True)
    if r.returncode:
        problemes.append('%s : échec (%s)' % (' '.join(args), (r.stderr.strip().splitlines() or ['?'])[-1]))
    return r.stdout


with tempfile.TemporaryDirectory() as d:
    for f in ('flash.js', 'figures.js'):
        shutil.copy(os.path.join(SITE, 'assets', 'js', f), os.path.join(d, f))
        sortie = lancer(os.path.join('i18n', 'js_en.py'), '--manquants', os.path.join(d, f))
        reste = [l for l in sortie.splitlines() if l.strip() and l.strip() not in ADMIS_JS]
        print('%s : %d texte(s) sans traduction' % (f, len(reste)))
        problemes += ['%s : « %s »' % (f, l[:80]) for l in reste]

if os.path.isdir(WORK) and os.path.exists(os.path.join(WORK, 'pages.json')):
    s = lancer(os.path.join('i18n', 'extraire.py'))
    m = re.search(r'unités à traduire (\d+)', s)
    print('cours : %s unité(s) à traduire' % (m.group(1) if m else '?'))
    if not m or m.group(1) != '0':
        problemes.append('unités du cours à traduire (voir i18n/source/)')
    s = lancer(os.path.join('i18n', 'extraire_donnees.py'))
    m = re.search(r'mots (\d+)', s)
    print('données : %s mot(s) à traduire' % (m.group(1) if m else '?'))
    if not m or m.group(1) != '0':
        problemes.append('données à traduire (voir i18n/source/donnees-*.txt)')
    s = lancer(os.path.join('i18n', 'verifier.py'))
    m = re.search(r'anomalies (\d+)', s)
    print('vérification des traductions : %s anomalie(s)' % (m.group(1) if m else '?'))
    if not m or m.group(1) != '0':
        problemes.append('anomalies de traduction (i18n/verifier.py)')
else:
    print('pas de construction française (work/pages.json) : contrôles du cours et des données non faits')

manq = os.path.join(CONSTRUCTION, 'work_en', 'traductions_manquantes.txt')
lite = os.path.join(WORK, 'pages_lite.json')
if os.path.exists(manq) and os.path.exists(lite):
    affichees = {k for k, q in json.load(open(lite, encoding='utf-8'))['pages'].items() if q.get('e')}
    lignes = [l.split() for l in open(manq, encoding='utf-8') if l.strip()]
    visibles = [l for l in lignes if l[0] in affichees]
    print('construction anglaise : %d unité(s) non traduite(s) dans les pages affichées' % len(visibles))
    problemes += ['page %s : unité %s non traduite' % (l[0], l[1]) for l in visibles]

for p in problemes[:40]:
    print('  ', p)
sys.exit(PROBLEMES if problemes else OK)
