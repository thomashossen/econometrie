"""Chemins et langue de la construction. Modifiables par variables d'environnement.

ECO_LANG=en construit la version anglaise : elle est produite dans work_en/site, puis
assembler_en.py la place dans le dossier en/ du site, à côté de la version française.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
# dossier du cours LaTeX (celui qui contient 05_chapitres/, 00_images/, 02_r/...)
SRC = os.environ.get('ECO_LATEX', os.path.join(REPO, '..', 'econometrie-latex'))
# dossier du site d'exercices (econ1.html, dm1.html, kit/...)
GEN = os.environ.get('ECO_GENERATEURS', os.path.join(REPO, '..', 'Site_internet'))
LANG = os.environ.get('ECO_LANG', 'fr')
WORK = os.path.join(HERE, 'work' if LANG == 'fr' else 'work_en')
OUT = REPO if LANG == 'fr' else os.path.join(WORK, 'site')
os.makedirs(WORK, exist_ok=True)
