"""Conventions des données anglaises ajoutées lors de l'audit de décembre 2026 (retenir_pages, exos_pages,
corriges_detailles) : point décimal dans les formules et notations anglaises des sommes de carrés, comme dans
les autres traductions des données (RSS, TSS, ESS, IV, OLS, IQR)."""
import re

_NOTATIONS = [
    (r'\text{SCR}_{\text{c}}', r'\text{RSS}_{\text{r}}'),
    (r'\text{SCR}_{\text{intra}}', r'\text{SS}_{\text{within}}'),
    (r'\text{SCE}_{\text{inter}}', r'\text{SS}_{\text{between}}'),
    (r'\text{SCR}', r'\text{RSS}'), (r'\text{SCT}', r'\text{TSS}'), (r'\text{SCE}', r'\text{ESS}'),
    (r'\text{VI}', r'\text{IV}'), (r'\text{MCO}', r'\text{OLS}'), (r'\text{EI}', r'\text{IQR}'),
    (r'\text{Sud}', r'\text{South}'), (r'\text{Est}', r'\text{East}'), (r'\text{Nord}', r'\text{North}'),
    (r'\text{avant}', r'\text{before}'), (r'\text{après}', r'\text{after}'),
    (r'\text{avec}', r'\text{with}'), (r'\text{et}', r'\text{and}'), (r'\text{pair}', r'\text{even}'),
    (r'\text{MCG}', r'\text{GLS}'), (r"\text{d'où}", r'\text{hence}'), (r'\text{soit}', r'\text{that is}'),
    (r'\text{si}', r'\text{if}'), (r'\text{donc}', r'\text{so}'), (r'\text{MV}', r'\text{ML}'),
    (r'\text{âge}', r'\text{age}'), (r'\text{SC}_{\text{inter}}', r'\text{SS}_{\text{between}}'),
    (r'\text{SC}_{\text{intra}}', r'\text{SS}_{\text{within}}'), (r'\text{CM}_{\text{intra}}', r'\text{MS}_{\text{within}}'),
]


def en(s):
    s = re.sub(r'(\d)\{,\}(\d)', r'\1.\2', s)
    for a, b in _NOTATIONS:
        s = s.replace(a, b)
    return s
