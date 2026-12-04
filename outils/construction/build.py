"""Construit tout le site : python3 build.py (après convert.py, mathcollect, katex, lhcheck, images, latex_imgs)."""
import render  # noqa: F401  (écrit les pages du cours)
import pages_common  # noqa: F401  (pages communes, données)
import typo_final  # noqa: F401  (dernière passe typographique)
import subprocess, sys  # noqa: E401
from config import REPO, LANG
if LANG == 'fr':
    # empreintes des CSS et JS dans toutes les pages (versions française et anglaise)
    subprocess.run([sys.executable, __import__('os').path.join(__import__('os').path.dirname(__file__) or '.', 'versionner_assets.py'), REPO], check=True)
