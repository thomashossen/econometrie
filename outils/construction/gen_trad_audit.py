"""Traductions anglaises des corrigés détaillés (corriges_detailles.py) : i18n/en/donnees-audit.txt.
Les points à retenir (retenir_pages.RETENIR_EN) et les exercices ajoutés (exos_pages.FIN_EN) sont lus
directement par render.py."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n.donnees import cle  # noqa: E402
from audit_en import en  # noqa: E402
import corriges_detailles as CD  # noqa: E402

out = ['### Audit de décembre 2026 : corrigés détaillés (généré par gen_trad_audit.py)']
for d in CD.D:
    out.append('@@ %s\n%s' % (cle(d['fr']), en(d['en'])))
open(os.path.join(ICI, 'i18n', 'en', 'donnees-audit.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(CD.D), 'corrigés')
