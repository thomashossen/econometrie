"""Écrit i18n/en/donnees-ia5.txt : traductions anglaises des données du chapitre 5 d'intelligence
artificielle (questions, mises en pratique, glossaire), en parcourant en parallèle les structures FR et EN.
Usage : python3 ia5/gen_trad.py (depuis outils/construction)."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
from i18n.donnees import cle  # noqa: E402
from ts.gen_trad import paires  # noqa: E402
from ia5 import ia5_qcm, ia5_misc, ia_retenir, ia_qcm_plus, ia_exos_plus, ia_exos_plus2  # noqa: E402


def main():
    out = []
    paires(ia5_qcm.FR, ia5_qcm.EN, out)
    paires(ia_qcm_plus.FR, ia_qcm_plus.EN, out)
    paires(ia_exos_plus.FIN, ia_exos_plus.FIN_EN, out)
    paires(ia_exos_plus.TITRES, ia_exos_plus.TITRES_EN, out)
    paires(ia_exos_plus2.FIN, ia_exos_plus2.FIN_EN, out)
    paires(ia_exos_plus2.TITRES, ia_exos_plus2.TITRES_EN, out)
    paires(ia5_misc.FIN, ia5_misc.FIN_EN, out)
    paires(ia5_misc.TITRES, ia5_misc.TITRES_EN, out)
    paires(ia5_misc.GL_FR, ia5_misc.GL_EN, out)
    paires(ia_retenir.FR, ia_retenir.EN, out)
    vus, lignes = {}, ['### Intelligence artificielle, chapitre 5 : données traduites (généré par ia5/gen_trad.py)']
    for fr, en in out:
        k = cle(fr)
        if k in vus:
            if vus[k] != en:
                print('traductions différentes pour', repr(fr[:60]), repr(vus[k][:40]), repr(en[:40]))
            continue
        vus[k] = en
        lignes.append('@@ %s\n%s' % (k, en))
    open(os.path.join(os.path.dirname(ICI), 'i18n', 'en', 'donnees-ia5.txt'), 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
    print('chaînes', len(vus))


if __name__ == '__main__':
    main()
