"""Aligne la page « Quelques mots sur les k-means » du cours de data mining, rédigée en français
(dm/kmeans.tex) et en anglais (dm/en/kmeans.tex), et écrit les traductions de ses unités de texte dans
i18n/en/dm-kmeans.txt. Usage : python3 dm/aligner.py (depuis outils/construction)."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
sys.path.insert(0, os.path.join(os.path.dirname(ICI), 'ts'))
import texparse as T  # noqa: E402
import aligner as A  # noqa: E402  (ts/aligner.py)
import decoupe as D  # noqa: E402

ENTETE = '\\chapter{X}\n\\section{X}\n'


def main():
    lignes, pb = [], 0
    fr = ENTETE + T.strip_comments(open(os.path.join(ICI, 'kmeans.tex'), encoding='utf-8').read())
    en = ENTETE + T.strip_comments(open(os.path.join(ICI, 'en', 'kmeans.tex'), encoding='utf-8').read())
    pf, pe = A.pages(fr), A.pages(en)
    assert len(pf) == len(pe) == 3, (len(pf), len(pe))
    (tf, sf, bf), (te, se, be) = pf[2], pe[2]
    lignes.append('### page %s' % tf)
    lignes.append('@@ T%s\n%s' % (D.cle(tf), te))
    uf, ue = A.unites(bf), A.unites(be)
    assert len(uf) == len(ue), (len(uf), len(ue))
    for a, b in zip(uf, ue):
        mf, jf = D.masquer(a)
        me, je = D.masquer(b)
        m = A.renumeroter(me, jf, je)
        if m is None:
            print('JETONS DIFFÉRENTS', a[:70].replace('\n', ' '))
            pb += 1
            continue
        cles = []
        for v in (a, a.rstrip('\n'), a.rstrip('\n') + '\n', a.strip(), a.rstrip()):
            if D.cle(v) not in cles:
                cles.append(D.cle(v))
        for k in cles:
            lignes.append('@@ %s\n%s' % (k, m.strip('\n')))
    open(os.path.join(os.path.dirname(ICI), 'i18n', 'en', 'dm-kmeans.txt'), 'w', encoding='utf-8').write(
        '### Data mining, page « Quelques mots sur les k-means », généré par dm/aligner.py à partir de dm/en/\n' + '\n'.join(lignes) + '\n')
    print('unités', len(uf), 'problèmes', pb)


if __name__ == '__main__':
    main()
