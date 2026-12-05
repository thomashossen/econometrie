"""Écrit i18n/en/donnees-ea.txt : traductions anglaises des données du chapitre 3 d’économétrie appliquée rédigé pour
le site (ea/ea_donnees.py), en parcourant en parallèle les structures FR et EN.
Usage : python3 ea/gen_trad.py (depuis outils/construction)."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
from i18n.donnees import cle  # noqa: E402
from ts.gen_trad import paires  # noqa: E402
from ea import ea_donnees as M  # noqa: E402


def main():
    out = []
    for fr, en in ((M.P, M.P_EN), (M.FIN, M.FIN_EN), (M.TITRES, M.TITRES_EN), (M.GL, M.GL_EN)):
        paires(fr, en, out)
    vus, lignes = {}, ['### Économétrie appliquée, chapitre 3 : données (généré par ea/gen_trad.py)']
    for fr, en in out:
        k = cle(fr)
        if k in vus:
            if vus[k] != en:
                print('traductions différentes pour', repr(fr[:60]), repr(vus[k][:40]), repr(en[:40]))
            continue
        vus[k] = en
        lignes.append('@@ %s\n%s' % (k, en))
    open(os.path.join(os.path.dirname(ICI), 'i18n', 'en', 'donnees-ea.txt'), 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
    print('chaînes', len(vus))


if __name__ == '__main__':
    main()
