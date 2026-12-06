"""Lance entrainements.js sur le site (voir ce fichier). Usage : python3 entrainements.py [graines]"""
import os
import shutil
import subprocess
import sys

from commun import ICI, SITE, impossible

if not shutil.which('node'):
    impossible('node absent')
r = subprocess.run(['node', os.path.join(ICI, 'entrainements.js'), SITE] + sys.argv[1:2])
sys.exit(r.returncode)
