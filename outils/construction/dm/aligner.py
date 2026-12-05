"""Aligne les pages du cours de data mining rédigées pour le site, en français (dm/*.tex) et en anglais
(dm/en/*.tex), de même structure, et écrit les traductions de leurs titres et de leurs unités de texte
dans i18n/en/dm-site.txt. Usage : python3 dm/aligner.py (depuis outils/construction)."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
sys.path.insert(0, os.path.join(RACINE, 'i18n'))
import texparse as T  # noqa: E402
import decoupe as D  # noqa: E402
from ts import aligner as A  # noqa: E402

FICHIERS = ['kmeans.tex', 'evaluation.tex', 'fiche1.tex', 'fiche2.tex', 'fiche3.tex', 'fiche4.tex', 'fiche5.tex', 'fiche6.tex', 'silhouette.tex', 'preparation.tex', 'boosting.tex', 'knn.tex', 'fiche0.tex', 'modeles.tex', 'regularisation.tex', 'discriminante.tex', 'dbscan.tex', 'interpretabilite.tex']


def lire(chemin):
    s = T.strip_comments(open(chemin, encoding='utf-8').read())
    # une page de niveau sous-section : on lui donne un chapitre et une section fictifs
    if s.lstrip().startswith('\\subsubsection{'):
        # texte ajouté à la fin d'une page existante (pages_site.FINS) : une page sans titre
        return [('', None, s)]
    if s.lstrip().startswith('\\subsection{'):
        s = '\\chapter{X}\n\\section{X}\n' + s
    elif s.lstrip().startswith('\\section{'):
        s = '\\chapter{X}\n' + s
    return [p for p in A.pages(s) if p[0] != 'X']


def main():
    lignes, pb, n = [], 0, 0
    for f in FICHIERS:
        pf, pe = lire(os.path.join(ICI, f)), lire(os.path.join(ICI, 'en', f))
        assert len(pf) == len(pe), (f, len(pf), len(pe))
        for (tf, sf, bf), (te, se, be) in zip(pf, pe):
            lignes.append('### %s : %s' % (f, tf[:60]))
            if tf:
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
                    print('JETONS DIFFÉRENTS', f, '|', a[:60].replace('\n', ' '))
                    pb += 1
                    continue
                cles = []
                for v in (a, a.rstrip('\n'), a.rstrip('\n') + '\n', a.strip(), a.rstrip()):
                    if D.cle(v) not in cles:
                        cles.append(D.cle(v))
                for k in cles:
                    lignes.append('@@ %s\n%s' % (k, m.strip('\n')))
                n += 1
    open(os.path.join(RACINE, 'i18n', 'en', 'dm-site.txt'), 'w', encoding='utf-8').write(
        '### Data mining : pages rédigées pour le site, généré par dm/aligner.py à partir de dm/en/\n' + '\n'.join(lignes) + '\n')
    print('unités', n, 'problèmes', pb)


if __name__ == '__main__':
    main()
