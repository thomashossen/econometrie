"""Aligne le chapitre 5 d'intelligence artificielle (déployer un site via GitHub et Render), rédigé en
français (ia5/ch5.tex) et en anglais (ia5/en/ch5.tex), de même structure, et écrit les traductions des
titres et des unités de texte dans i18n/en/ia-5.txt. Usage : python3 ia5/aligner.py (depuis outils/construction)."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, 'ts'))
sys.path.insert(0, os.path.join(RACINE, 'i18n'))
import texparse as T  # noqa: E402
import decoupe as D  # noqa: E402
from ts import aligner as A  # noqa: E402


def main():
    fr = T.strip_comments(open(os.path.join(ICI, 'ch5.tex'), encoding='utf-8').read())
    en = T.strip_comments(open(os.path.join(ICI, 'en', 'ch5.tex'), encoding='utf-8').read())
    pf, pe = A.pages(fr), A.pages(en)
    assert len(pf) == len(pe), (len(pf), len(pe))
    lignes, pb, n = [], 0, 0
    for (tf, sf, bf), (te, se, be) in zip(pf, pe):
        lignes.append('### page %s' % tf[:60])
        lignes.append('@@ T%s\n%s' % (D.cle(tf), te))
        uf, ue = A.unites(bf), A.unites(be)
        if len(uf) != len(ue):
            print('PAGE %s : %d unités en français, %d en anglais' % (tf[:40], len(uf), len(ue)))
            for a, b in zip(uf, ue):
                print('   FR', a[:70].replace('\n', ' '))
                print('   EN', b[:70].replace('\n', ' '))
            pb += 1
            continue
        for a, b in zip(uf, ue):
            mf, jf = D.masquer(a)
            me, je = D.masquer(b)
            m = A.renumeroter(me, jf, je)
            if m is None:
                print('JETONS DIFFÉRENTS', tf[:30], '|', a[:60].replace('\n', ' '))
                for x, y in zip(jf, je):
                    if x != y:
                        print('     FR', x[:80])
                        print('     EN', y[:80])
                        break
                pb += 1
                continue
            cles = []
            for v in (a, a.rstrip('\n'), a.rstrip('\n') + '\n', a.strip(), a.rstrip()):
                if D.cle(v) not in cles:
                    cles.append(D.cle(v))
            for k in cles:
                lignes.append('@@ %s\n%s' % (k, m.strip('\n')))
            n += 1
    open(os.path.join(RACINE, 'i18n', 'en', 'ia-5.txt'), 'w', encoding='utf-8').write(
        '### Intelligence artificielle, chapitre 5, généré par ia5/aligner.py à partir de ia5/en/\n' + '\n'.join(lignes) + '\n')
    print('pages', len(pf), 'unités', n, 'problèmes', pb)


if __name__ == '__main__':
    main()
