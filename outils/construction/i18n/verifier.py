"""Vérifie les traductions : mêmes jetons ⟨n⟩, mêmes commandes LaTeX, accolades équilibrées.
Usage : python3 i18n/verifier.py [lot]   (sans argument : tous les lots)."""
import collections
import glob
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from extraire import lire  # noqa: E402

LIBRES = {'og', 'fg', 'emph', 'textit', 'ldots', 'dots', 'up', 'textsuperscript', 'textbf', 'textsc', 'xspace', 'S', 'texttt', 'oe'}


def cmds(s):
    return collections.Counter(c for c in re.findall(r'\\([A-Za-z]+)', s) if c not in LIBRES)


def accolades(s):
    s = re.sub(r'\\[{}]', '', s)
    n = 0
    for c in s:
        n += (c == '{') - (c == '}')
        if n < 0:
            return False
    return n == 0


src = {}
for f in glob.glob(os.path.join(ICI, 'source', '*.txt')):
    src.update(lire(f))
lots = sys.argv[1:] or [os.path.basename(f)[:-4] for f in glob.glob(os.path.join(ICI, 'en', '*.txt'))]
err = 0
for lot in lots:
    for f in glob.glob(os.path.join(ICI, 'en', lot + '*.txt')):
        tr = lire(f)
        for k, t in tr.items():
            s = src.get(k)
            if s is None:
                continue
            j1 = sorted(re.findall(r'⟨\d+⟩', s))
            j2 = sorted(re.findall(r'⟨\d+⟩', t))
            pb = []
            if j1 != j2:
                pb.append('jetons %s / %s' % (j1, j2))
            c1, c2 = cmds(s), cmds(t)
            if c1 != c2:
                pb.append('commandes %s' % dict((c1 - c2) + (c2 - c1)))
            if accolades(s) and not accolades(t):
                pb.append('accolades')
            if re.search(r'(?<=\d),(?=\d{3}\b)', t) and not re.search(r'(?<=\d),(?=\d{3}\b)', s):
                pb.append('séparateur de milliers « , » ?')
            if pb:
                err += 1
                print(os.path.basename(f), k, ' ; '.join(pb))
print('anomalies', err)
