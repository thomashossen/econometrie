"""Chemins de la construction. Modifiables par variables d'environnement."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
# dossier du cours LaTeX (celui qui contient 05_chapitres/, 00_images/, 02_r/...)
SRC = os.environ.get('ECO_LATEX', os.path.join(REPO, '..', 'econometrie-latex'))
# dossier du site d'exercices (econ1.html, dm1.html, kit/...)
GEN = os.environ.get('ECO_GENERATEURS', os.path.join(REPO, '..', 'Site_internet'))
WORK = os.path.join(HERE, 'work')
OUT = REPO
os.makedirs(WORK, exist_ok=True)
