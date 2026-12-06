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


_APPLI_EN_TETE = re.compile(r'(<(h[23]) id="[^"]*"><span class="hn">[^<]*</span>(?:(?!</h[23]>).)*</\2>\s*)'
                            r'<div class="bloc appli"><p class="etiquette">[^<]*</p>\s*', re.S)
_DIV = re.compile(r'<(/?)div\b')


def sans_etiquette(src):
    """Un exemple qui forme à lui seul une partie numérotée (titre « 2.2.2.2 Un calcul pas à pas » suivi
    immédiatement d'un environnement appli) n'a pas besoin de l'étiquette « Exemple d'application » : le titre
    de la partie l'annonce déjà. On retire l'étiquette et l'on dégage le contenu de son bloc."""
    while True:
        m = _APPLI_EN_TETE.search(src)
        if not m:
            return src
        prof, j = 1, m.end()
        for d in _DIV.finditer(src, m.end()):
            prof += -1 if d.group(1) else 1
            if prof == 0:
                j = d.start()
                break
        else:
            return src
        fin = src.index('>', j) + 1
        src = src[:m.start()] + m.group(1) + src[m.end():j] + src[fin:]


def passe(f):
    src = open(f, encoding='utf-8').read()
    neuf = corrige(sans_etiquette(src))
    if neuf == src:
        return False
    open(f, 'w', encoding='utf-8').write(neuf)
    return True


fichiers = [f for f in glob.glob(ROOT + '/*.html') + glob.glob(ROOT + '/*/*.html')
            if '/outils/' not in f and '/vendor/' not in f and not os.path.relpath(f, ROOT).startswith('en' + os.sep)
            and os.path.basename(f) != '404.html']   # page 404 : texte et script écrits à la main (page_404.py)
n = sum(passe(f) for f in fichiers)
print('typographie finale :', n, 'pages retouchées sur', len(fichiers))
