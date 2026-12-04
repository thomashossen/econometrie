"""Écrit i18n/en/donnees-ts.txt : traductions anglaises des données du chapitre 6 (questions, exercices,
encarts, glossaire, introduction, générateurs), en parcourant en parallèle les structures FR et EN.
Usage : python3 ts/gen_trad.py (depuis outils/construction)."""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
from i18n.donnees import cle, a_traduire  # noqa: E402
from ts import ts_qcm, ts_exos, ts_misc  # noqa: E402
import curriculum as C  # noqa: E402


def en_nombres(s):
    """Écriture anglaise des nombres d'une chaîne rédigée avec des décimales à la française."""
    s = s.replace('{,}', '.').replace('\\,;', ', ')
    if re.fullmatch(r'\d+,\d+', s):
        s = s.replace(',', '.')
    s = re.sub(r'(?<![\d(])(\d+),(\d\d)(?=[:.\s]|$)', r'\1.\2', s)
    return s


def paires(fr, en, out, nombres=False):
    if isinstance(fr, str):
        assert isinstance(en, str), (fr, en)
        if a_traduire(fr):
            out.append((fr, en_nombres(en) if nombres else en))
    elif isinstance(fr, dict):
        assert set(fr) == set(en), (set(fr) ^ set(en))
        for k in fr:
            paires(fr[k], en[k], out, nombres)
    elif isinstance(fr, (list, tuple)):
        assert isinstance(en, (list, tuple)) and len(fr) == len(en), (fr, en)
        for a, b in zip(fr, en):
            paires(a, b, out, nombres)


def main():
    out = []
    paires(ts_qcm.FR, ts_qcm.EN, out, nombres=True)
    paires(ts_exos.FR, ts_exos.EN, out)
    paires(ts_exos.TFR, ts_exos.TEN, out)
    paires(ts_misc.EP_FR, ts_misc.EP_EN, out)
    paires(ts_misc.GL_FR, ts_misc.GL_EN, out, nombres=True)
    paires(C.INTROS['6'], ts_misc.INTRO_EN, out)
    for nom in ('GEN_FR', 'FLASH_FR', 'FIG_FR'):
        if hasattr(ts_misc, nom):
            paires(getattr(ts_misc, nom), getattr(ts_misc, nom.replace('_FR', '_EN')), out)
    vus, lignes = {}, ['### Chapitre 6 (séries temporelles) : données traduites (généré par ts/gen_trad.py)']
    for fr, en in out:
        k = cle(fr)
        if k in vus:
            if vus[k] != en:
                print('traductions différentes pour', repr(fr[:60]), repr(vus[k][:40]), repr(en[:40]))
            continue
        vus[k] = en
        lignes.append('@@ %s\n%s' % (k, en))
    open(os.path.join(os.path.dirname(ICI), 'i18n', 'en', 'donnees-ts.txt'), 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')
    print('chaînes', len(vus))


if __name__ == '__main__':
    main()
