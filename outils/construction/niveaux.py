"""Niveau de difficulté des exercices corrigés (décembre 2026), affiché sur chaque exercice et sur la page Exercices.

Quatre niveaux : 1 (facile, application directe), 2 (intermédiaire), 3 (approfondi : démonstrations, raisonnements
en plusieurs étapes) et « S » (synthèse, sujets d'examen courts des fiches de conclusion). Les exercices ajoutés en
décembre 2026 (exos_denses_*.py, exos_fiches.py) donnent leur niveau ; pour les autres, une règle simple l'estime
d'après la longueur du corrigé et la présence de démonstrations. La construction française calcule les niveaux et les
note dans work/niveaux.json ; la construction anglaise les relit, pour que les deux versions coïncident."""
import json
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))
FICHIER = os.path.join(ICI, 'work', 'niveaux.json')

LIBELLES = {1: 'Facile', 2: 'Intermédiaire', 3: 'Approfondi', 'S': 'Synthèse'}
POINTS = {1: '●○○', 2: '●●○', 3: '●●●', 'S': '●●●'}

_DEMO = re.compile(r'\b(Montrer|Démontrer|Établir|Prouver|En déduire que|Justifier que|Vérifier que .{0,40} est un estimateur)', re.I)


def _explicites():
    """Niveaux donnés par les exercices ajoutés en décembre 2026 : (page, titre) -> niveau, en français et en anglais."""
    import exos_denses as D
    out = {}
    for e in D.E:
        if e.get('niveau') is not None:
            out[(e['page'], e['titre'])] = e['niveau']
            out[(e['page'], e['titre_en'])] = e['niveau']
    return out


EXPLICITES = _explicites()

# niveaux fixés par l'auteur (6 décembre 2026) quand l'estimation se trompe : (page, titre en minuscules) -> niveau
FORCES = {
    ('1.1.3', 'coupe transversale, série temporelle ou panel'): 1,
    ('1.2.1', 'somme de matrices et multiplication par un scalaire'): 1,
    ('1.2.1', "matrice identité et puissances d'une matrice"): 2,
    ('1.3.2', 'convexité de la fonction carré et du logarithme'): 1,
}


def _mots(html):
    t = re.sub(r'<[^>]+>', ' ', html or '')
    t = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]|\$[^$]*\$', ' x ', t, flags=re.S)
    t = re.sub(r'\\[a-zA-Z]+', ' ', t)
    return len(re.findall(r"[A-Za-zÀ-ÿ]{2,}", t))


def estimer(enonce, corrige):
    """Règle d'estimation : longueur du corrigé, nombre de questions et présence d'une démonstration."""
    n = _mots(corrige)
    niveau = 1 if n < 110 else (2 if n < 260 else 3)
    questions = len(re.findall(r'(?m)^\(([a-h])\)', enonce or ''))
    if questions >= 4 and niveau < 3:
        niveau += 1
    if _DEMO.search(re.sub(r'<[^>]+>', ' ', enonce or '')) and niveau < 3:
        niveau += 1
    return niveau


_NOTES = None


def _lire():
    global _NOTES
    if _NOTES is None:
        try:
            _NOTES = json.load(open(FICHIER, encoding='utf-8'))
        except (OSError, ValueError):
            _NOTES = {}
    return _NOTES


def niveau(num, rang, titre, enonce, corrige):
    """Niveau de l'exercice de rang `rang` sur la page `num`. En anglais, relit le niveau calculé en français."""
    from config import LANG
    cle = '%s#%d' % (num, rang)
    if LANG != 'fr':
        n = _lire().get(cle)
        if n is not None:
            return n
    n = EXPLICITES.get((num, titre))
    if n is None:
        n = FORCES.get((num, (titre or '').strip().lower().replace('’', "'")))
    if n is None:
        n = estimer(enonce, corrige)
    if LANG == 'fr':
        _lire()[cle] = n
    return n


def enregistrer():
    from config import LANG
    if LANG == 'fr' and _NOTES is not None:
        json.dump(_NOTES, open(FICHIER, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


def badge(n, _):
    """Pastille HTML du niveau ; `_` traduit les libellés de l'interface."""
    lib = _(LIBELLES[n])
    return ('<span class="niveau niveau-%s" title="%s : %s"><span class="niveau-pts" aria-hidden="true">%s</span>%s</span>'
            % (n, _('Niveau'), lib, POINTS[n], lib))
