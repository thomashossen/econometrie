"""Écrit i18n/en/donnees-fiches.txt : traductions anglaises des questions des fiches de révision
(fiches/fiches_qcm.py), en parcourant en parallèle les structures FR et EN.
Usage : python3 fiches/gen_trad.py (depuis outils/construction)."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
from i18n.donnees import cle  # noqa: E402
from ts.gen_trad import paires  # noqa: E402
from fiches import fiches_qcm as M  # noqa: E402


def main():
    out = []
    paires(M.Q, M.Q_EN, out)
    vus, lignes = {}, ['### Fiches de révision : questions (généré par fiches/gen_trad.py)']
    for fr, en in out:
        k = cle(fr)
        if k in vus:
            if vus[k] != en:
                print('traductions différentes pour', repr(fr[:60]), repr(vus[k][:40]), repr(en[:40]))
            continue
        vus[k] = en
        lignes.append('@@ %s\n%s' % (k, en))
    open(os.path.join(os.path.dirname(ICI), 'i18n', 'en', 'donnees-fiches.txt'), 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
    print('chaînes', len(vus))


if __name__ == '__main__':
    main()
