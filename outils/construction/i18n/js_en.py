"""Version anglaise des scripts flash.js et figures.js : chaque littéral de chaîne français est
remplacé par sa traduction (dictionnaire i18n/en/js.dico, une entrée « français ⟶ anglais » par
littéral, sans les guillemets). Usage : python3 i18n/js_en.py fichier.js [...] (réécrit sur place),
ou python3 i18n/js_en.py --manquants fichier.js [...] (liste les littéraux français non traduits).
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
FLECHE = ' ⟶ '
LIT = re.compile(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"")
COMMENT = re.compile(r'/\*.*?\*/|(?<![:\\])//[^\n]*', re.S)


def dico():
    out = {}
    f = os.path.join(ICI, 'en', 'js.dico')
    if os.path.exists(f):
        for ligne in open(f, encoding='utf-8').read().split('\n'):
            if FLECHE in ligne and not ligne.startswith('##'):
                a, b = ligne.split(FLECHE, 1)
                out[a] = b
    return out


def francais(s):
    t = re.sub(r'\\\\\(.*?\\\\\)|\\\\\[.*?\\\\\]|\\\\[A-Za-z]+|<[^>]*>', ' ', s)
    return bool(re.search(r"[àâéèêëîïôûùçœÀÉÈ]|\b(le|la|les|des|du|de|et|est|une?|on|par|pour|sur|avec|dans|sont|vaut|si|ou|que|qui|au|aux|en|soit|donc|puis|axe|nuage)\b", t, re.I))


def litteraux(src):
    """(début, fin, contenu, guillemet) des littéraux hors commentaires."""
    masque = COMMENT.sub(lambda m: re.sub(r'[^\n]', ' ', m.group(0)), src)
    for m in LIT.finditer(masque):
        q = "'" if m.group(1) is not None else '"'
        yield m.start(), m.end(), src[m.start() + 1:m.end() - 1], q


def traduire(src, D, manquants):
    for a in sorted((k for k in D if k.startswith('§')), key=len, reverse=True):
        src = src.replace(a[1:], D[a])
    out, pos = [], 0
    for a, b, s, q in litteraux(src):
        out.append(src[pos:a])
        if s in D:
            out.append(q + D[s] + q)
        else:
            if francais(s):
                manquants.append(s)
            out.append(src[a:b])
        pos = b
    out.append(src[pos:])
    res = ''.join(out)
    for a in sorted((k for k in D if k.startswith('¤')), key=len, reverse=True):
        res = res.replace(a[1:], D[a])
    return res


if __name__ == '__main__':
    args = sys.argv[1:]
    seul = args and args[0] == '--manquants'
    if seul:
        args = args[1:]
    D = dico()
    for f in args:
        manq = []
        res = traduire(open(f, encoding='utf-8').read(), D, manq)
        if seul:
            vus = []
            for s in manq:
                if s not in vus:
                    vus.append(s)
            print('\n'.join(vus))
        else:
            open(f, 'w', encoding='utf-8').write(res)
            print(os.path.basename(f), 'littéraux français restants :', len(manq))
