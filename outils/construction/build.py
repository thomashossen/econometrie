"""Construit tout le site : python3 build.py (après convert.py, mathcollect, katex, lhcheck, images, latex_imgs)."""
import render  # noqa: F401  (écrit les pages du cours)
import pages_common  # noqa: F401  (pages communes, données)
import typo_final  # noqa: F401  (dernière passe typographique)
