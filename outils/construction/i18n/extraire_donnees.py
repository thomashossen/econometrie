"""Extrait les chaînes des modules de données à traduire : i18n/source/donnees-<module>.txt."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
sys.path.insert(0, ICI)
import donnees as DN  # noqa: E402
from extraire import toutes_traductions  # noqa: E402

deja = toutes_traductions()
import curriculum as C  # noqa: E402
import comprehension as CP  # noqa: E402
import en_pratique as EPR  # noqa: E402
import exercices_fin as EF  # noqa: E402
import exercices_cours as EC  # noqa: E402
import exercices_titres as ET  # noqa: E402
import glossaire as GL  # noqa: E402

lots = {
    'curriculum': DN.chaines([C.COURSES, C.GENERATEURS, C.EPREUVES, C.INTROS], []),
    'comprehension': DN.chaines(CP.P, []),
    'en-pratique': DN.chaines(EPR.EP, []),
    'exercices-fin': DN.chaines(EF.FIN, []),
    'exercices-cours': DN.chaines(EC.RAPPELS, []),
    'exercices-titres': DN.chaines(ET.TITRES, []),
    'glossaire': [x for g in GL.G for x in list(g[3]) + [g[5]]] + list(GL.EXEMPLES.values()),
}
vus = set()
tot = 0
for nom, L in lots.items():
    out = []
    for s in L:
        k = DN.cle(s)
        if k in vus or k in deja:
            continue
        vus.add(k)
        out.append('@@ %s\n%s' % (k, s))
        tot += len(s.split())
    open(os.path.join(ICI, 'source', 'donnees-%s.txt' % nom), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(nom, len(out))
print('mots', tot)
