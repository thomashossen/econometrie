"""Textes de l'interface (titres de sections, boutons, plan...) : _('texte français').

En français, _() renvoie le texte tel quel ; en anglais, sa traduction lue dans i18n/en/ui.dico
(une entrée par ligne : « français ⟶ anglais »). Les textes sans traduction sont notés dans
WORK/ui_manquants.txt.
"""
import atexit
import os

from config import LANG, WORK
from .traduire import lire_dico

UI = lire_dico('ui.dico') if LANG == 'en' else {}
MANQUE = set()


def _(s):
    if LANG != 'en':
        return s
    t = UI.get(s)
    if t is None:
        MANQUE.add(s)
        return s
    return t


@atexit.register
def _noter():
    if LANG == 'en':
        with open(os.path.join(WORK, 'ui_manquants.txt'), 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(sorted(MANQUE)))
