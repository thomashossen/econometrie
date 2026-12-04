"""Aligne le chapitre 6 rédigé en français (ts/ts1.tex…) et sa version anglaise (ts/en/ts1.tex…), de même
structure, et écrit les traductions des unités de texte dans i18n/en/eco-6.txt.
Usage : python3 ts/aligner.py [1 2 3 4] (depuis outils/construction)."""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
sys.path.insert(0, os.path.join(os.path.dirname(ICI), 'i18n'))
import texparse as T  # noqa: E402
import decoupe as D  # noqa: E402


def pages(src):
    tree = T.split_structure(src)
    out = [(tree['title'], None, tree['body'])]
    for sec in tree['sections']:
        out.append((sec['title'], sec['short'], sec['body']))
        for sub in sec['subs']:
            out.append((sub['title'], sub['short'], sub['body']))
    return out


def unites(body):
    return [u for g, u in D.unites(body) if g == 'texte' and D.masquer(u)[0] is not None]


def renumeroter(m_en, j_fr, j_en):
    """Jetons de l'anglais renumérotés selon l'ordre français (mêmes contenus, ordre éventuellement différent)."""
    if j_fr == j_en:
        return m_en
    if sorted(j_fr) != sorted(j_en):
        return None
    libres = list(range(len(j_fr)))
    corr = {}
    for i, j in enumerate(j_en):
        k = next(k for k in libres if j_fr[k] == j)
        libres.remove(k)
        corr[i + 1] = k + 1
    return re.sub(r'⟨(\d+)⟩', lambda m: '⟨%d⟩' % corr[int(m.group(1))], m_en)


def main(fichiers):
    lignes, pb = [], 0
    for k in fichiers:
        fr = T.strip_comments(open(os.path.join(ICI, 'ts%d.tex' % k), encoding='utf-8').read())
        en = T.strip_comments(open(os.path.join(ICI, 'en', 'ts%d.tex' % k), encoding='utf-8').read())
        # le découpage en pages exige le titre de chapitre : on l'ajoute aux fichiers suivants
        if k > 1:
            fr, en = '\\chapter{X}\n' + fr, '\\chapter{X}\n' + en
        pf, pe = pages(fr), pages(en)
        assert len(pf) == len(pe), (k, len(pf), len(pe))
        for (tf, sf, bf), (te, se, be) in zip(pf, pe):
            if tf != 'X':
                lignes.append('### page %s' % tf[:60])
                lignes.append('@@ T%s\n%s' % (D.cle(tf), te))
                if sf:
                    lignes.append('@@ T%s\n%s' % (D.cle(sf), se))
            uf, ue = unites(bf), unites(be)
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
                m = renumeroter(me, jf, je)
                if m is None:
                    print('JETONS DIFFÉRENTS', tf[:30], '|', a[:60].replace('\n', ' '))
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
                for k in cles:
                    lignes.append('@@ %s\n%s' % (k, m.strip('\n')))
    return lignes, pb


if __name__ == '__main__':
    ks = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4]
    lignes, pb = main(ks)
    sortie = os.path.join(os.path.dirname(ICI), 'i18n', 'en', 'eco-6.txt')
    open(sortie, 'w', encoding='utf-8').write('### Chapitre 6 (séries temporelles), généré par ts/aligner.py à partir de ts/en/\n' + '\n'.join(lignes) + '\n')
    print('unités', sum(1 for l in lignes if l.startswith('@@')), 'problèmes', pb)
