"""Calcule les coupures des paragraphes trop longs du cours d'IA (ia_parties.json) et leurs traductions,
ainsi que celles des titres des parties (i18n/en/ia-parties.txt), à partir des pages françaises de
work/pages.json et des traductions existantes. Une coupure n'est retenue que si le paragraphe anglais
a le même nombre de phrases et que chaque moitié garde ses formules et ses commandes.
Usage : python3 ia_parties_trad.py, après une construction française qui précède l'ajout des parties
(les pages de work/pages.json ne doivent pas déjà être coupées)."""
import json
import math
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, 'i18n'))
import decoupe as D  # noqa: E402
import extraire as X  # noqa: E402
import ia_parties as P  # noqa: E402

SEUIL, CIBLE = 1700, 1100
FIN_EN = re.compile(r'(?<=[.!?])(?:[”’"])?\s+(?=[A-Z“‘⟨])')


def phrases_en(m):
    out, pos = [], 0
    for x in FIN_EN.finditer(m):
        avant = m[:x.start()]
        if avant.count('{') != avant.count('}'):
            continue
        if re.search(r'(?:\b(?:e\.g|i\.e|etc|cf|vs|Mr|Dr|al|Vol|ed|Eds|p|pp|Fig)\.|\b[A-Z]\.)$', avant):
            continue
        out.append(m[pos:x.end()])
        pos = x.end()
    out.append(m[pos:])
    return out


def variantes(u):
    out = []
    for v in (u, u.rstrip('\n'), u.rstrip('\n') + '\n', u.strip(), u.rstrip()):
        if D.cle(v) not in out:
            out.append(D.cle(v))
    return out


def renumeroter(e, j_tout, j_local):
    libres = list(range(len(j_local)))
    corr = {}
    for n in sorted(set(int(x) for x in re.findall(r'⟨(\d+)⟩', e))):
        c = j_tout[n - 1]
        k = next((k for k in libres if j_local[k] == c), None)
        if k is None:
            return None
        libres.remove(k)
        corr[n] = k + 1
    if libres:
        return None
    return re.sub(r'⟨(\d+)⟩', lambda m: '⟨%d⟩' % corr[int(m.group(1))], e)


def main():
    pages = json.load(open(os.path.join(ICI, 'work', 'pages.json'), encoding='utf-8'))['pages']
    T = X.toutes_traductions()
    coupes, lignes, n_ok, n_ko = {}, [], 0, 0
    for p in pages:
        if p['course'] != 'intelligence-artificielle' or p.get('apropos'):
            continue
        num = p['num']
        lignes.append('### page %s' % num)
        for t in P.TITRES.get(num, []):
            for k in variantes('\\subsubsection{%s}' % t[1]):
                lignes.append('@@ %s\n\\subsubsection{%s}' % (k, t[2]))
        for genre, u in D.unites(p['corps']):
            if genre != 'texte' or len(u) < SEUIL:
                continue
            if re.search(r'\\begin\{(itemize|enumerate|description|tabular|table|figure|lstlisting|center|codeia)\}|\\item\b', u):
                continue
            m, j = D.masquer_brut(u)
            ph = P.phrases(m)
            if len(ph) < 3:
                continue
            tr = next((T[k] for k in variantes(u) if k in T), None)
            if tr is None:
                n_ko += 1
                continue
            pe = phrases_en(tr)
            # coupures : morceaux d'environ CIBLE caractères, aux fins de phrase les plus proches
            nb = max(2, math.ceil(len(m) / CIBLE))
            cum, s = [], 0
            for x in ph:
                s += len(x)
                cum.append(s)
            indices = []
            for r in range(1, nb):
                cible = len(m) * r / nb
                i = min(range(1, len(ph)), key=lambda i: abs(cum[i - 1] - cible))
                if i not in indices:
                    indices.append(i)
            indices.sort()
            # morceaux français et anglais
            def morceaux(liste):
                out, cur = [], ''
                for i, x in enumerate(liste):
                    if i in indices and cur:
                        out.append(cur)
                        cur = ''
                    cur += x
                out.append(cur)
                return out
            mf = morceaux(ph)
            if len(pe) == len(ph):
                me = morceaux(pe)
            else:
                # nombres de phrases différents : coupures anglaises aux mêmes proportions du texte
                ce, s2 = [], 0
                for x in pe:
                    s2 += len(x)
                    ce.append(s2)
                ie = []
                for i in indices:
                    r = cum[i - 1] / len(m)
                    k = min(range(1, len(pe)), key=lambda k: abs(ce[k - 1] / len(tr) - r))
                    if k not in ie:
                        ie.append(k)
                if len(ie) != len(indices):
                    n_ko += 1
                    continue
                me, cur = [], ''
                for i, x in enumerate(pe):
                    if i in ie and cur:
                        me.append(cur)
                        cur = ''
                    cur += x
                me.append(cur)
            nouveau = P.couper(u, indices)
            unites = [x for g, x in D.unites(nouveau) if g == 'texte']
            if len(unites) != len(mf):
                n_ko += 1
                continue
            sortie, ok = [], True
            for brut, e in zip(unites, me):
                _m, jl = D.masquer_brut(brut)
                e2 = renumeroter(e.strip(), j, jl)
                if e2 is None:
                    ok = False
                    break
                sortie.append((brut, e2))
            if not ok:
                n_ko += 1
                print('JETONS', num, normaliser_court(u))
                continue
            coupes[D.cle(u)] = indices
            n_ok += 1
            for brut, e2 in sortie:
                for k in variantes(brut):
                    lignes.append('@@ %s\n%s' % (k, e2))
    json.dump(coupes, open(os.path.join(ICI, 'ia_parties.json'), 'w', encoding='utf-8'), indent=0, sort_keys=True)
    open(os.path.join(ICI, 'i18n', 'en', 'ia-parties.txt'), 'w', encoding='utf-8').write(
        '### Cours d\'IA : titres des parties et paragraphes coupés, généré par ia_parties_trad.py\n' + '\n'.join(lignes) + '\n')
    print('paragraphes coupés', n_ok, 'non coupés', n_ko)


def normaliser_court(u):
    return P.normaliser(u)[:60]


if __name__ == '__main__':
    main()
