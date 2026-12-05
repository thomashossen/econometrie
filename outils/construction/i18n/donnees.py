"""Traduction des modules de données (questions, glossaire, exercices, programme...).

Chaque chaîne française des structures de données est remplacée par sa traduction, cherchée dans
i18n/en/*.txt sous la clé 'D' + sha1(chaîne)[:10]. Les identifiants (numéros de page, codes,
adresses, noms de fichiers) ne sont pas traduits.
"""
import hashlib
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))
MODULES = ['comprehension', 'complements', 'glossaire', 'glossaire_plus', 'en_pratique', 'exercices_fin',
           'exercices_cours', 'exercices_titres', 'curriculum', 'python_r']
IDENT = re.compile(r'^[\w.\-/#?=&:+*]*$')


def cle(s):
    return 'D' + hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]


def a_traduire(s):
    if not isinstance(s, str) or not s.strip():
        return False
    if re.match(r'^https?://', s):
        return False
    if IDENT.match(s) and not re.search(r'[A-Za-zÀ-ÿ]{2,}', s.replace('-', '')):
        return False
    if re.fullmatch(r'[a-z0-9_]+(?:-[a-z0-9_]+)*', s):
        return False      # identifiant : 'econometrie', 'coupe-transversale', 'mco-moments'...
    if re.fullmatch(r'(econ|dm)\d+|[A-D]?\.?[\d.]+|[A-Z]\.\d[\d.]*|EA\.\d[\d.]*', s):
        return False
    return bool(re.search(r'[A-Za-zÀ-ÿœ]', s))


def chaines(obj, out, cles=False):
    """Toutes les chaînes à traduire d'une structure (dans l'ordre)."""
    if isinstance(obj, str):
        if a_traduire(obj):
            out.append(obj)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            chaines(v, out)
    elif isinstance(obj, (list, tuple, set)):
        for v in obj:
            chaines(v, out)
    return out


def traduire(obj, TR, manquants):
    if isinstance(obj, str):
        if not a_traduire(obj):
            return obj
        t = TR.get(cle(obj))
        if t is None:
            manquants.add(obj)
            return obj
        return t
    if isinstance(obj, dict):
        return {k: traduire(v, TR, manquants) for k, v in obj.items()}
    if isinstance(obj, list):
        return [traduire(v, TR, manquants) for v in obj]
    if isinstance(obj, tuple):
        return tuple(traduire(v, TR, manquants) for v in obj)
    return obj


def charger():
    from .traduire import TR
    return TR


def localiser():
    """Remplace, dans les modules de données déjà importés ou importables, chaque chaîne française
    par sa traduction anglaise (une seule fois). Renvoie l'ensemble des chaînes sans traduction."""
    import importlib
    import sys
    if getattr(sys.modules[__name__], '_fait', False):
        return set()
    TR = charger()
    manquants = set()
    import curriculum as C
    for nom in ('COURSES', 'GENERATEURS', 'EPREUVES', 'INTROS'):
        setattr(C, nom, traduire(getattr(C, nom), TR, manquants))
    import comprehension as CP
    CP.P = traduire(CP.P, TR, manquants)
    import en_pratique as EPR
    EPR.EP = traduire(EPR.EP, TR, manquants)
    import exercices_fin as EF
    EF.FIN = traduire(EF.FIN, TR, manquants)
    import exercices_cours as EC
    EC.RAPPELS = traduire(EC.RAPPELS, TR, manquants)
    EC.FIN = EF.FIN
    import exercices_titres as ET
    ET.TITRES = traduire(ET.TITRES, TR, manquants)
    import glossaire as GL
    GL.FR = {g[0]: g[1] for g in GL.G}

    def force(x):
        t = TR.get(cle(x))
        if t is None:
            manquants.add(x)
            return x
        return t
    GL.G = [(g[0], g[1], g[2], [force(f) for f in g[3]], g[4], force(g[5])) for g in GL.G]
    GL.EXEMPLES = {k: force(v) for k, v in GL.EXEMPLES.items()}
    sys.modules[__name__]._fait = True
    return manquants
