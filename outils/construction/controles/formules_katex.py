"""Formules des données rédigées pour le site : chacune doit se compiler avec KaTeX (celui du site,
assets/vendor/katex, avec les macros de katex_batch.js). Usage : python3 formules_katex.py"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from commun import ICI, SITE, OK, PROBLEMES, impossible
from textes_donnees import textes

if not shutil.which('node'):
    impossible('node absent')
items, sources = [], []
for lab, langue, t, _ in textes():
    for m in re.finditer(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', t, re.S):
        items.append([m.group(1) if m.group(1) is not None else m.group(2), m.group(2) is not None])
        sources.append((lab, langue))
with tempfile.TemporaryDirectory() as d:
    e, s = os.path.join(d, 'in.json'), os.path.join(d, 'out.json')
    json.dump(items, open(e, 'w', encoding='utf-8'))
    subprocess.run(['node', os.path.join(ICI, 'katex_lot.js'), e, s,
                    os.path.join(SITE, 'assets', 'vendor', 'katex', 'katex.min.js')], check=True)
    res = json.load(open(s, encoding='utf-8'))
erreurs = [(src, it[0], r['error']) for r, it, src in zip(res, items, sources) if 'error' in r]
print(len(items), 'formules,', len(erreurs), 'erreurs')
for (lab, langue), f, err in erreurs[:40]:
    print('  ', lab, langue, '|', f[:80], '|', err[:100])
sys.exit(PROBLEMES if erreurs else OK)
