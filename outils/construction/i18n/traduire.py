"""Traduction anglaise du LaTeX des pages (utilisée par convert.py quand ECO_LANG=en).

Voir decoupe.py pour le découpage. Les traductions sont lues dans i18n/en/*.txt (format « @@ clé »
puis le texte) ; les dictionnaires maths.txt, code.txt et dessins.txt ont une entrée par ligne :
« français ⟶ anglais ».
"""
import glob
import os
import re

from . import decoupe as D

ICI = os.path.dirname(os.path.abspath(__file__))
FLECHE = ' ⟶ '


def lire(fichier):
    out = {}
    if not os.path.exists(fichier):
        return out
    cle, buf = None, []
    for ligne in open(fichier, encoding='utf-8').read().split('\n'):
        m = re.match(r'^@@ (\w+)\s*$', ligne)
        if m or ligne.startswith('### '):
            if cle:
                out[cle] = '\n'.join(buf).strip('\n')
            cle, buf = (m.group(1) if m else None), []
        elif cle is not None:
            buf.append(ligne)
    if cle:
        out[cle] = '\n'.join(buf).strip('\n')
    return out


def lire_dico(nom):
    out = {}
    f = os.path.join(ICI, 'en', nom)
    if os.path.exists(f):
        for ligne in open(f, encoding='utf-8').read().split('\n'):
            if FLECHE in ligne and not ligne.startswith('##'):
                a, b = ligne.split(FLECHE, 1)
                out[a] = b
    return out


TR = {}
for _f in sorted(glob.glob(os.path.join(ICI, 'en', '*.txt'))):
    TR.update(lire(_f))
MATHS = lire_dico('maths.dico')
CODE = lire_dico('code.dico')
DESSINS = lire_dico('dessins.dico')
MANQUANTS = []


def nombres(s):
    """Écriture anglaise des nombres d'un texte (hors formules) : 0,5 -> 0.5 ; 10~000 -> 10,000."""
    s = re.sub(r'(?<=\d),(?=\d)', '.', s)
    s = re.sub(r'(?<=\d)(?:~|\\,|\u00a0|\u202f)(?=\d{3}(?!\d))', ',', s)
    s = re.sub(r'(?<=\d)(?:~|\\,|\u00a0|\u202f| )(?=\\%)', '', s)      # 10~\% -> 10\%
    return s


_B = r'(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*'      # contenu à deux niveaux d'accolades
TEXTE_MATHS = re.compile(r'\\(text|textrm|mbox|mathrm|operatorname|textit|textsc)\{(' + _B + r')\}')
BRUTS = {a[1:]: b for a, b in MATHS.items() if a.startswith('§')}
PAGE = ['']


def _texte_maths(m):
    t = m.group(1 + 1)
    for k in (PAGE[0] + '|' + t, t, PAGE[0] + '|' + t.strip(), t.strip()):
        if k in MATHS:
            tr = MATHS[k] if k.endswith(t) else t.replace(t.strip(), MATHS[k])
            return '\\%s{%s}' % (m.group(1), TEXTE_MATHS.sub(_texte_maths, tr))
    return m.group(0)


def maths(s):
    """Formule : virgule décimale -> point ; textes (\\text{...}) traduits par le dictionnaire."""
    s = s.replace('{,}', '.')
    for a in sorted(BRUTS, key=len, reverse=True):
        s = s.replace(a, BRUTS[a])
    return TEXTE_MATHS.sub(_texte_maths, s)


def code(s):
    for a in sorted(CODE, key=len, reverse=True):
        s = s.replace(a, CODE[a])
    return s


def dessin(s):
    for a in sorted(DESSINS, key=len, reverse=True):
        s = s.replace(a, DESSINS[a])
    return maths(s)


def jeton(j):
    if j.startswith('$') or j.startswith('\\('):
        return maths(j)
    return j


def corps(texte, page=''):
    PAGE[0] = page
    out = []
    for genre, t in D.unites(texte):
        if genre == 'texte':
            m, jetons = D.masquer(t)
            if m is None:
                brut, jetons = D.masquer_brut(t)
                out.append(D.demasquer(nombres(brut), [jeton(j) for j in jetons]))
                continue
            k = next((x for x in D.variantes(t) if x in TR), D.cle(t))
            if k not in TR:
                MANQUANTS.append((page, k))
                out.append(t)
                continue
            tete = re.match(r'\s*', t).group(0)
            queue = re.search(r'\s*$', t).group(0)
            out.append(tete + D.demasquer(nombres(TR[k].strip('\n')), [jeton(j) for j in jetons]) + queue)
        elif genre == 'math':
            out.append(maths(t))
        elif genre == 'code':
            out.append(code(t))
        elif genre == 'dessin':
            out.append(dessin(t))
        else:
            out.append(t)
    return ''.join(out)


def titre(t, page=''):
    k = 'T' + D.cle(t)
    if k in TR:
        return nombres(TR[k].strip())
    MANQUANTS.append((page, k))
    return t


def traduire_pages(pages):
    for p in pages:
        if p.get('body') is not None:
            p['body'] = corps(p['body'], p['num'])
        if p.get('title'):
            p['title'] = titre(p['title'], p['num'])
        if p.get('short'):
            p['short'] = titre(p['short'], p['num'])
    return pages
