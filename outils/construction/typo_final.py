"""Dernière passe typographique sur toutes les pages écrites (sommaires, encadrés annexes, glossaire,
pages communes) : espace insécable avant « : », espace fine insécable avant « ; ! ? ».
Le HTML n'est pas réécrit par un analyseur : seuls les nœuds texte sont touchés, hors code,
scripts, styles et formules KaTeX."""
import glob
import os
import html as H
import re

from typo import typo_text

from config import OUT as ROOT
VIDES = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
BRUTS = ('script', 'style', 'textarea')
SAUTE = {'pre', 'code', 'svg', 'math', 'title'}
TAG = re.compile(r'<(/?)([a-zA-Z][\w:-]*)([^>]*)>')


def corrige(src):
    out = []
    pile = []          # (nom, à sauter)
    i = 0
    apres = False
    body = False
    while i < len(src):
        m = TAG.search(src, i)
        texte = src[i:m.start()] if m else src[i:]
        if texte:
            if body and not (pile and pile[-1][1]) and texte.strip():
                brut = H.unescape(texte)
                neuf = typo_text(brut, apres)
                if neuf != brut:
                    texte = H.escape(neuf, quote=False)
            out.append(texte)
        if not m:
            break
        ferme, nom, attrs = m.group(1), m.group(2).lower(), m.group(3)
        out.append(m.group(0))
        i = m.end()
        if nom == 'body' and not ferme:
            body = True
        if ferme:
            while pile:
                n, _ = pile.pop()
                if n == nom:
                    break
            apres = nom != 'br'
            continue
        if nom in BRUTS:
            j = src.lower().find('</%s' % nom, i)
            j = len(src) if j < 0 else j
            out.append(src[i:j])
            i = j
            apres = True
            continue
        if nom in VIDES or attrs.rstrip().endswith('/'):
            apres = nom != 'br'
            continue
        parent = pile[-1][1] if pile else False
        cl = re.search(r'class\s*=\s*"([^"]*)"', attrs)
        katex = bool(cl and re.search(r'\bkatex\b', cl.group(1)))
        pile.append((nom, parent or nom in SAUTE or katex))
        apres = False
    return ''.join(out)


def passe(f):
    src = open(f, encoding='utf-8').read()
    neuf = corrige(src)
    if neuf == src:
        return False
    open(f, 'w', encoding='utf-8').write(neuf)
    return True


fichiers = [f for f in glob.glob(ROOT + '/*.html') + glob.glob(ROOT + '/*/*.html')
            if '/outils/' not in f and '/vendor/' not in f and not os.path.relpath(f, ROOT).startswith('en' + os.sep)]
n = sum(passe(f) for f in fichiers)
print('typographie finale :', n, 'pages retouchées sur', len(fichiers))
