"""Place la version anglaise (construite dans WORK/site avec ECO_LANG=en) dans le dossier en/ du site.

Les pages gardent leurs chemins ; les ressources communes aux deux langues (feuilles de style,
polices, KaTeX, images du cours, scripts communs, générateurs) sont celles de la version
française : leurs adresses sont réécrites. Les données propres à la langue (donnees.js,
glossaire-donnees.js, recherche-index.js) vont dans en/assets/js, et les images LaTeX traduites
dans assets/img/latex-en.
"""
import glob
import os
import re
import shutil

from config import WORK, REPO

SRC = os.path.join(WORK, 'site')
DST = os.path.join(REPO, 'en')
PROPRES = ('donnees.js', 'glossaire-donnees.js', 'recherche-index.js', 'flash.js', 'figures.js')

if os.path.isdir(DST):
    shutil.rmtree(DST)
os.makedirs(os.path.join(DST, 'assets', 'js'))
for f in PROPRES:
    shutil.copy(os.path.join(SRC, 'assets', 'js', f), os.path.join(DST, 'assets', 'js', f))
lat = os.path.join(REPO, 'assets', 'img', 'latex-en')
if os.path.isdir(lat):
    shutil.rmtree(lat)
shutil.copytree(os.path.join(SRC, 'assets', 'img', 'latex'), lat)


def reecrire(html, prefixe):
    def rep(m):
        attr, chemin = m.group(1), m.group(2)
        reste = chemin[len(prefixe):]
        if reste.startswith('assets/js/') and reste.split('/')[-1] in PROPRES:
            return m.group(0)
        if reste.startswith('assets/img/latex/'):
            reste = reste.replace('assets/img/latex/', 'assets/img/latex-en/', 1)
        return '%s="%s../%s"' % (attr, prefixe, reste)
    motif = r'(href|src)="(%s(?:assets/|generateurs/)[^"]*)"' % re.escape(prefixe)
    return re.sub(motif, rep, html)


n = 0
for f in glob.glob(os.path.join(SRC, '*.html')) + glob.glob(os.path.join(SRC, '*', '*.html')):
    rel = os.path.relpath(f, SRC)
    if rel.startswith(('generateurs', 'outils')):
        continue
    prefixe = '../' * rel.count('/')
    html = reecrire(open(f, encoding='utf-8').read(), prefixe)
    cible = os.path.join(DST, rel)
    os.makedirs(os.path.dirname(cible), exist_ok=True)
    open(cible, 'w', encoding='utf-8').write(html)
    n += 1
print('version anglaise :', n, 'pages placées dans', DST)
import subprocess, sys  # noqa: E401,E402
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'versionner_assets.py'), REPO], check=True)
