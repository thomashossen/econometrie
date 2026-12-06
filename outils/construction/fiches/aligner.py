"""Aligne les fiches de révision des chapitres 2 à 6 (fiches/ficheK.tex ; fiche3a.tex : chapitre 3, fiche3.tex : chapitre 4, depuis la scission du chapitre 3) et leur version anglaise
(fiches/en/ficheK.tex), de même structure, et écrit les traductions dans i18n/en/fiches.txt.
La fiche du chapitre 5 est une page à part entière (pages_site.AJOUTS), qui commence par son titre.
Usage : python3 fiches/aligner.py (depuis outils/construction)."""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
sys.path.insert(0, os.path.join(os.path.dirname(ICI), 'i18n'))
sys.path.insert(0, os.path.join(os.path.dirname(ICI), 'ts'))
import texparse as T  # noqa: E402
import decoupe as D  # noqa: E402
from aligner import unites, renumeroter  # noqa: E402


def main():
    lignes, pb = [], 0
    for k in ('2', '3', '3a', '4', '5'):
        # même corps de page que convert.py
        fr = '\n\n' + T.strip_comments(open(os.path.join(ICI, 'fiche%s.tex' % k), encoding='utf-8').read()) + '\n'
        en = '\n\n' + T.strip_comments(open(os.path.join(ICI, 'en', 'fiche%s.tex' % k), encoding='utf-8').read()) + '\n'
        lignes.append('### fiche %s' % k)
        if k == '5':
            # page insérée par convert.inserer_pages_site : titre, puis corps lu après le titre
            tf, i = T.read_group(fr, fr.index('\\section{') + len('\\section'))
            te, j = T.read_group(en, en.index('\\section{') + len('\\section'))
            lignes.append('@@ T%s\n%s' % (D.cle(tf), te))
            fr, en = fr[i:], en[j:]
        uf, ue = unites(fr), unites(en)
        if len(uf) != len(ue):
            print('FICHE %s : %d unités en français, %d en anglais' % (k, len(uf), len(ue)))
            for a, b in zip(uf, ue):
                print('   FR', a[:70].replace('\n', ' '))
                print('   EN', b[:70].replace('\n', ' '))
            pb += 1
            continue
        for a, b in zip(uf, ue):
            mf, jf = D.masquer(a)
            me, je = D.masquer(b)
            m = renumeroter(me, jf, je)
            if m is None:
                print('JETONS DIFFÉRENTS', k, '|', a[:60].replace('\n', ' '))
                for x, y in zip(jf, je):
                    if x != y:
                        print('     FR', x[:80]); print('     EN', y[:80]); break
                if len(jf) != len(je):
                    print('     nombres de jetons', len(jf), len(je))
                pb += 1
                continue
            cles = []
            for v in (a, a.rstrip('\n'), a.rstrip('\n') + '\n', a.strip(), a.rstrip()):
                if D.cle(v) not in cles:
                    cles.append(D.cle(v))
            for c in cles:
                lignes.append('@@ %s\n%s' % (c, m.strip('\n')))
    return lignes, pb


if __name__ == '__main__':
    lignes, pb = main()
    sortie = os.path.join(os.path.dirname(ICI), 'i18n', 'en', 'fiches.txt')
    open(sortie, 'w', encoding='utf-8').write('### Fiches de révision des chapitres 2 à 5, généré par fiches/aligner.py à partir de fiches/en/\n' + '\n'.join(lignes) + '\n')
    print('unités', sum(1 for l in lignes if l.startswith('@@')), 'problèmes', pb)
