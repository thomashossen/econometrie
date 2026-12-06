"""Version anglaise : repère les textes restés en français (au moins trois mots outils français dans un même
texte de plus de 25 caractères), hors formules, codes et passages marqués comme français.
Usage : python3 francais_restant.py
Exceptions admises : liste ADMIS ci-dessous (titres d'ouvrages en français cités tels quels)."""
import glob
import os
import re
import sys

from commun import SITE, OK, PROBLEMES, impossible

try:
    from bs4 import BeautifulSoup
except ImportError:
    impossible('module bs4 absent (pip install beautifulsoup4)')

MOTS = re.compile(r"\b(les|des|une|est|pour|dans|avec|sont|qui|cette|donc|alors|lorsque|peut|leur|selon|nous|vous|à|où|"
                  r"également|ainsi|toutes|toujours|été|être)\b")
# référence bibliographique en français, citée sous son titre d'origine
ADMIS = ('Reconnaissance automatique des dimensions affectives',)

res = []
for f in sorted(glob.glob(os.path.join(SITE, 'en', '**', '*.html'), recursive=True)):
    s = BeautifulSoup(open(f, encoding='utf-8').read(), 'html.parser')
    for k in s.select('script, style, pre, code, .katex, .glossaire-fr, [lang=fr], .bascule-langue'):
        k.decompose()
    for node in s.find_all(string=True):
        t = str(node).strip()
        if len(t) >= 25 and len(MOTS.findall(t)) >= 3 and not any(a in t for a in ADMIS):
            res.append((os.path.relpath(f, SITE), t[:140]))

print(len(res), 'textes en français dans la version anglaise')
for r in res[:40]:
    print('  ', r[0], '|', r[1])
sys.exit(PROBLEMES if res else OK)
