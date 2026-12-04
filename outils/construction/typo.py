"""Typographie française dans les nœuds texte (module partagé par render.py et typo_final.py)."""
import re

from config import LANG

from bs4 import NavigableString

NBSP, NNBSP = ' ', ' '


def typo_text(s, debut_apres_element=False):
    if LANG == 'en':
        # anglais : aucune espace avant la ponctuation ; apostrophe typographique
        s = re.sub(r'[ \u00a0\u202f]+(?=[;:!?](?:\s|$))', '', s)
        return s.replace("'", '’')
    return _typo_fr(s, debut_apres_element)


def _typo_fr(s, debut_apres_element=False):
    """Typographie française : espace insécable avant : ; ! ? (l'espace fine, trop étroite dans un
    texte justifié, donnait l'impression d'une espace manquante).
    debut_apres_element : le texte suit immédiatement un élément (formule, mot du glossaire,
    italique…), si bien qu'une ponctuation en tête de texte doit aussi recevoir son espace."""
    s = re.sub(r'[ \u00a0\u202f]([;!?])', NBSP + r'\1', s)
    s = re.sub(r'(?<=[^\s\u00a0\u202f(\[!?;])([;!?]+)(?=[\s)»\u00a0\u202f]|$)', NBSP + r'\1', s)
    s = re.sub(r'[ \u202f]:(?=[\s\u00a0]|$)', NBSP + ':', s)
    s = re.sub(r'(?<=[^\s\u00a0\u202f/:])(:)(?=[\s\u00a0]|$)', NBSP + ':', s)
    if debut_apres_element:
        s = re.sub(r'^([;!?]+)(?=[\s)»\u00a0]|$)', NBSP + r'\1', s)
        s = re.sub(r'^(:)(?=[\s\u00a0]|$)', NBSP + ':', s)
    s = s.replace("'", '’')
    # orthographe retenue dans tout le cours : « clef », « clefs »
    s = re.sub(r'\b([Cc])lé(s?)\b', r'\1lef\2', s)
    return s


def typo_soup(root):
    for t in list(root.find_all(string=True)):
        par = t.parent
        if par is None:
            continue
        if par.find_parent(['code', 'pre', 'script', 'style']) or par.name in ('code', 'pre', 'script', 'style'):
            continue
        if par.find_parent(class_='katex') or (par.get('class') and 'katex' in ' '.join(par.get('class'))):
            continue
        prev = t.previous_sibling
        apres = prev is not None and not isinstance(prev, NavigableString) and getattr(prev, 'name', None) not in ('br',)
        if prev is None and par.name in ('em', 'strong', 'a', 'span', 'b', 'i') and par.previous_sibling is not None:
            apres = False
        new = typo_text(str(t), apres)
        if new != str(t):
            t.replace_with(NavigableString(new))
